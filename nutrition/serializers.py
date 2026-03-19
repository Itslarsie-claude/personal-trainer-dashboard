from rest_framework import serializers
from .models import NutritionPlan, Meal, FoodItem


class FoodItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = FoodItem
        fields = ['id', 'name', 'amount_grams', 'calories', 'protein_g', 'carbs_g', 'fat_g', 'order']
        read_only_fields = ['id']


class MealSerializer(serializers.ModelSerializer):
    food_items = FoodItemSerializer(many=True, read_only=True)

    class Meta:
        model = Meal
        fields = ['id', 'name', 'order', 'food_items']
        read_only_fields = ['id']


class NutritionPlanSerializer(serializers.ModelSerializer):
    meals = MealSerializer(many=True, read_only=True)

    class Meta:
        model = NutritionPlan
        fields = ['id', 'name', 'description', 'client', 'daily_calories', 'is_active', 'created_at', 'updated_at', 'meals']
        read_only_fields = ['id', 'created_at', 'updated_at']


class NutritionPlanListSerializer(serializers.ModelSerializer):
    client_name = serializers.CharField(source='client.user.full_name', read_only=True, allow_null=True)

    class Meta:
        model = NutritionPlan
        fields = ['id', 'name', 'description', 'client', 'client_name', 'daily_calories', 'is_active', 'created_at']
        read_only_fields = ['id', 'created_at']
