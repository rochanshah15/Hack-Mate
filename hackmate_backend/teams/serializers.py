from rest_framework import serializers
from users.models import User
from hackathons.models import Hackathon

class ParticipantSerializer(serializers.ModelSerializer):

    mutual_hackathons = serializers.SerializerMethodField()
    mutual_teammates = serializers.SerializerMethodField()

    profile_picture = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'name', 'skills', 'profile_picture', 'mutual_hackathons', 'mutual_teammates']

    def get_profile_picture(self, obj):
        pic = getattr(obj, 'profile_picture', None)
        if pic and hasattr(pic, 'url'):
            return pic.url
        return None

    def get_mutual_hackathons(self, obj):
        # This will be set in the view for best matches, otherwise empty
            context = self.context.get('mutual_hackathons', {})
            return context.get(obj.id, [])

    def get_mutual_teammates(self, obj):
        return self.context.get('mutual_teammates', {}).get(obj.id, [])
    
        def to_representation(self, instance):
            rep = super().to_representation(instance)
            # Add mutual teammates if context provided
            teammates_map = self.context.get('mutual_teammates', {})
            rep['mutual_teammates'] = teammates_map.get(instance.id, [])
            # Add compatibility score if present in input data
            if hasattr(instance, 'compatibility'):
                rep['compatibility'] = instance.compatibility
            return rep
