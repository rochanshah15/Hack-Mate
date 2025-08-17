
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from users.models import User
from hackathons.models import HackathonApplication, Hackathon
from .serializers import ParticipantSerializer

class AllParticipantsView(APIView):
	permission_classes = [IsAuthenticated]

	def get(self, request):
		# Get hackathons the current user is participating in
		my_applications = HackathonApplication.objects.filter(
			user=request.user,
			payment_status__in=['completed', 'not_required'],
			status='team_pending',
		)
		my_hackathon_ids = set(my_applications.values_list('hackathon_id', flat=True))

		# Find all other users who are participating in the same hackathons with team_pending status
		applications = HackathonApplication.objects.filter(
			hackathon_id__in=my_hackathon_ids,
			payment_status__in=['completed', 'not_required'],
			status='team_pending',
		).exclude(user=request.user)
		user_ids = applications.values_list('user_id', flat=True).distinct()
		users = User.objects.filter(id__in=user_ids)

		# For each user, find mutual hackathon teammates
		mutual_teammates_map = {}
		for user in users:
			user_hackathon_ids = set(HackathonApplication.objects.filter(
				user=user,
				payment_status__in=['completed', 'not_required'],
				status='team_pending',
			).values_list('hackathon_id', flat=True))
			mutual_ids = user_hackathon_ids & my_hackathon_ids
			teammates = []
			if mutual_ids:
				teammate_apps = HackathonApplication.objects.filter(
					hackathon_id__in=mutual_ids,
					payment_status__in=['completed', 'not_required'],
					status='team_pending',
				).exclude(user__in=[request.user, user])
				teammates = [ta.user for ta in teammate_apps]
			def get_profile_picture_url(teammate):
				pic = getattr(teammate, 'profile_picture', None)
				if pic and hasattr(pic, 'url'):
					return pic.url
				return None
			mutual_teammates_map[user.id] = [
				{
					'id': teammate.id,
					'name': teammate.name,
					'skills': teammate.skills,
					'profile_picture': get_profile_picture_url(teammate),
				}
				for teammate in teammates
			]

		serializer = ParticipantSerializer(users, many=True, context={'mutual_teammates': mutual_teammates_map})
		data = serializer.data
		for user in data:
			user['mutual_teammates'] = mutual_teammates_map.get(user['id'], [])
		return Response(data)

class BestMatchesView(APIView):
	permission_classes = [IsAuthenticated]

	def get(self, request):
		# Get current user profile
		my_profile = request.user
		my_skills = set(my_profile.skills or [])
		my_experience = getattr(my_profile, 'experience_level', 'beginner')
		my_location = (my_profile.location or '').lower()

		# Get all hackathons the current user is participating in
		my_applications = HackathonApplication.objects.filter(
			user=request.user,
			payment_status='completed',
		)
		my_hackathon_ids = set(my_applications.values_list('hackathon_id', flat=True))

		# Find all other users who are looking for a team with team_pending status
		applications = HackathonApplication.objects.filter(
			looking_for_team=True,
			payment_status__in=['completed', 'not_required'],
			status='team_pending',
		).exclude(user=request.user)
		user_ids = applications.values_list('user_id', flat=True).distinct()
		users = User.objects.filter(id__in=user_ids)

		# For each user, find mutual hackathons and calculate ML-style score
		mutual_hackathons_map = {}
		match_scores = {}
		for user in users:
			user_skills = set(user.skills or [])
			user_experience = getattr(user, 'experience_level', 'beginner')
			user_location = (user.location or '').lower()

			# Skill overlap
			skill_overlap = len(my_skills & user_skills)
			skill_total = max(len(my_skills | user_skills), 1)
			skill_score = (skill_overlap / skill_total) * 40  # up to 40 points

			# Experience match
			experience_score = 15 if my_experience == user_experience else 0

			# Location match
			location_score = 10 if my_location and my_location == user_location else 0

			# Profile score (GitHub, portfolio, leetcode, hackathon stats, rating)
			profile_score = 0
			if user.github_url:
				profile_score += 8
			if user.portfolio_url:
				profile_score += 5
			if user.leetcode_url:
				profile_score += 5
			if user.total_hackathons_participated >= 3:
				profile_score += 8
			if user.hackathons_won >= 1:
				profile_score += 8
			if float(user.average_rating) >= 4.0:
				profile_score += 6

			# Total score
			score = int(skill_score + experience_score + location_score + profile_score)
			match_scores[user.id] = score

			# Find mutual hackathons
			user_hackathon_ids = set(HackathonApplication.objects.filter(
				user=user,
				payment_status__in=['completed', 'not_required'],
				status='team_pending',
			).values_list('hackathon_id', flat=True))
			mutual_ids = my_hackathon_ids & user_hackathon_ids
			if mutual_ids:
				mutual_hackathons = Hackathon.objects.filter(id__in=mutual_ids)
				mutual_hackathons_map[user.id] = [h.title for h in mutual_hackathons]
			else:
				mutual_hackathons_map[user.id] = []

		# Return all users sorted by compatibility score (highest first)
		serializer = ParticipantSerializer(users, many=True, context={'mutual_hackathons': mutual_hackathons_map})
		data = serializer.data
		# Attach ML score to each user
		for user in data:
			user['compatibility'] = match_scores.get(user['id'], 0)
		
		# Sort by compatibility score in descending order
		data.sort(key=lambda x: x['compatibility'], reverse=True)
		return Response(data)
