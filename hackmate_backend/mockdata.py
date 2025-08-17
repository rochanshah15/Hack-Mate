import os
import django
import random
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hackmate_backend.settings')
django.setup()

from django.contrib.auth import get_user_model
from hackathons.models import Hackathon, HackathonApplication
from users.models import User

# --- Create 5 random hackathons ---
hackathon_titles = [
    'AI Innovators', 'Web Wizards', 'Mobile Masters', 'Data Detectives', 'Cloud Crusaders'
]
tech_stacks = [
    ['Python', 'TensorFlow'], ['React', 'Node.js'], ['Swift', 'Firebase'], ['R', 'SQL'], ['AWS', 'Docker']
]
themes = [
    ['Healthcare'], ['Education'], ['Finance'], ['Environment'], ['Gaming']
]
organizers = User.objects.filter(role__in=['organizer', 'admin'])
if not organizers:
    organizers = User.objects.all()[:1]

hackathons = []
for i in range(5):
    h = Hackathon.objects.create(
        title=hackathon_titles[i],
        short_description=f"{hackathon_titles[i]} hackathon for {themes[i][0]}",
        organizer=organizers[i % len(organizers)],
        categories=[themes[i][0]],
        tech_stack=tech_stacks[i],
        themes=themes[i],
        start_date=datetime.now() + timedelta(days=10 + i),
        end_date=datetime.now() + timedelta(days=12 + i),
        registration_start=datetime.now() - timedelta(days=2),
        registration_end=datetime.now() + timedelta(days=8 + i),
        registration_type='both',
        max_participants=50,
        min_team_size=2,
        max_team_size=5,
        mode='online',
        difficulty_level=random.choice(['beginner', 'intermediate', 'advanced']),
        prizes={'first': 5000, 'second': 3000},
        total_prize_pool=8000,
        status='registration_open',
        is_featured=bool(i % 2),
        is_free=True,
        registration_fee=0,
        winners_declared=False,
        total_views=random.randint(100, 1000),
        total_registrations=random.randint(10, 50),
        completion_rate=random.uniform(0.5, 1.0),
    )
    hackathons.append(h)
    print(f"Created hackathon: {h.title}")

# --- Create 10 random users (if not already created) ---
User = get_user_model()
user_emails = [f"user{i}@example.com" for i in range(1, 11)]
user_names = [
    "Alice", "Bob", "Charlie", "Diana", "Ethan", "Fiona", "George", "Hannah", "Ivan", "Julia"
]
user_skills = [
    ["Python", "Django"], ["React", "Node.js"], ["Swift", "iOS"], ["R", "SQL"], ["AWS", "Docker"],
    ["Figma", "UI/UX"], ["Java", "Spring"], ["C++", "Algorithms"], ["Go", "Kubernetes"], ["HTML", "CSS"]
]
user_githubs = [f"https://github.com/{name.lower()}" for name in user_names]
user_portfolios = [f"https://{name.lower()}portfolio.com" for name in user_names]
user_leetcodes = [f"https://leetcode.com/{name.lower()}" for name in user_names]

for i in range(10):
    if not User.objects.filter(email=user_emails[i]).exists():
        user = User.objects.create_user(
            username=user_names[i].lower(),
            email=user_emails[i],
            password='password123',
            name=user_names[i],
            skills=user_skills[i],
            github_url=user_githubs[i],
            portfolio_url=user_portfolios[i],
            leetcode_url=user_leetcodes[i],
            experience_level=random.choice(['beginner', 'intermediate', 'advanced']),
            total_hackathons_participated=random.randint(0, 15),
            hackathons_won=random.randint(0, 5),
            average_rating=round(random.uniform(3.5, 5.0), 2),
            availability_status=bool(i % 2),
        )
        print(f"Created user: {user.name}")

# --- Create random HackathonApplications for users ---
for user in User.objects.filter(email__in=user_emails):
    for h in hackathons:
        if not HackathonApplication.objects.filter(user=user, hackathon=h).exists():
            HackathonApplication.objects.create(
                user=user,
                hackathon=h,
                application_type=random.choice(['individual', 'team_leader']),
                status=random.choice(['applied', 'team_pending', 'confirmed']),
                skills_bringing=random.sample(user.skills, k=min(2, len(user.skills))),
                looking_for_team=bool(random.getrandbits(1)),
                preferred_team_size=random.randint(h.min_team_size, h.max_team_size),
                preferred_roles=random.sample(user.skills, k=1),
                open_to_remote_collaboration=bool(random.getrandbits(1)),
                project_ideas=f"Project for {h.title}",
                payment_status=random.choice(['not_required', 'completed']),
                amount_paid=0,
            )
            print(f"Application created for {user.name} in {h.title}")
