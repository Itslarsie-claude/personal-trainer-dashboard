from rest_framework import serializers
from .models import WorkoutPlan, WorkoutDay, Exercise


class ExerciseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exercise
        fields = ['id', 'name', 'sets', 'reps', 'weight_kg', 'rest_seconds', 'notes', 'order']
        read_only_fields = ['id']


class WorkoutDaySerializer(serializers.ModelSerializer):
    exercises = ExerciseSerializer(many=True, read_only=True)

    class Meta:
        model = WorkoutDay
        fields = ['id', 'name', 'order', 'exercises']
        read_only_fields = ['id']


class WorkoutPlanSerializer(serializers.ModelSerializer):
    days = WorkoutDaySerializer(many=True, read_only=True)

    class Meta:
        model = WorkoutPlan
        fields = ['id', 'name', 'description', 'client', 'is_active', 'created_at', 'updated_at', 'days']
        read_only_fields = ['id', 'created_at', 'updated_at']


class WorkoutPlanListSerializer(serializers.ModelSerializer):
    """Lichtere versie voor de lijstweergave (zonder dagen)"""
    client_name = serializers.CharField(source='client.user.full_name', read_only=True, allow_null=True)

    class Meta:
        model = WorkoutPlan
        fields = ['id', 'name', 'description', 'client', 'client_name', 'is_active', 'created_at']
        read_only_fields = ['id', 'created_at']
