from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile, GameSession, Friendship, Challenge  # Добавьте Challenge сюда

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'password', 'email')

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            email=validated_data.get('email', '')
        )
        UserProfile.objects.get_or_create(user=user)  # Автоматически создаём профиль
        return user

class ProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username')
    email = serializers.EmailField(source='user.email')

    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'avatar', 'bio', 'date_of_birth')

class GameSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = GameSession
        fields = '__all__'
        read_only_fields = ('user',)

class FriendSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='to_user.username')

    class Meta:
        model = Friendship
        fields = ('id', 'username', 'created_at')

class ChallengeSerializer(serializers.ModelSerializer):
    from_username = serializers.CharField(source='from_user.username', read_only=True)
    to_username = serializers.CharField(write_only=True)

    class Meta:
        model = Challenge
        fields = ['id', 'from_username', 'to_username', 'difficulty', 'target_score', 'message', 'is_accepted', 'created_at']
        read_only_fields = ['id', 'from_username', 'is_accepted', 'created_at']

    def create(self, validated_data):
        to_username = validated_data.pop('to_username')
        try:
            to_user = User.objects.get(username=to_username)
        except User.DoesNotExist:
            raise serializers.ValidationError("Пользователь не найден")
        return Challenge.objects.create(from_user=self.context['request'].user, to_user=to_user, **validated_data)