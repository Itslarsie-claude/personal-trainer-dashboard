from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.db import transaction
from .models import ClientProfile, WeightLog

User = get_user_model()


class CreateClientSerializer(serializers.Serializer):
    email = serializers.EmailField()
    first_name = serializers.CharField(max_length=100)
    last_name = serializers.CharField(max_length=100)
    password = serializers.CharField(write_only=True, min_length=8)
    date_of_birth = serializers.DateField(required=False, allow_null=True)
    phone_number = serializers.CharField(max_length=20, required=False, allow_blank=True)
    goal = serializers.CharField(required=False, allow_blank=True)
    notes = serializers.CharField(required=False, allow_blank=True)

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError('Dit e-mailadres is al in gebruik.')
        return value

    @transaction.atomic
    def create(self, validated_data):
        trainer = self.context['request'].user
        profile_data = {
            'date_of_birth': validated_data.pop('date_of_birth', None),
            'phone_number': validated_data.pop('phone_number', ''),
            'goal': validated_data.pop('goal', ''),
            'notes': validated_data.pop('notes', ''),
        }
        user = User.objects.create_user(role=User.Role.CLIENT, **validated_data)
        profile = ClientProfile.objects.create(user=user, trainer=trainer, **profile_data)
        return profile


class ClientUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'email', 'first_name', 'last_name', 'full_name']
        read_only_fields = ['id', 'full_name']


class ClientProfileSerializer(serializers.ModelSerializer):
    user = ClientUserSerializer()

    class Meta:
        model = ClientProfile
        fields = ['id', 'user', 'date_of_birth', 'phone_number', 'goal', 'notes', 'created_at']
        read_only_fields = ['id', 'created_at']

    def update(self, instance, validated_data):
        user_data = validated_data.pop('user', {})
        for attr, value in user_data.items():
            setattr(instance.user, attr, value)
        instance.user.save()
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance


class WeightLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = WeightLog
        fields = ['id', 'weight_kg', 'logged_at', 'note']
        read_only_fields = ['id']
