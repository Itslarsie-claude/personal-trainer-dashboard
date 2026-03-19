from django.contrib import admin
from .models import NutritionPlan, Meal, FoodItem


class FoodItemInline(admin.TabularInline):
    model = FoodItem
    extra = 1


class MealInline(admin.StackedInline):
    model = Meal
    extra = 1


@admin.register(NutritionPlan)
class NutritionPlanAdmin(admin.ModelAdmin):
    list_display = ['name', 'trainer', 'client', 'daily_calories', 'is_active']
    list_filter = ['is_active', 'trainer']
    inlines = [MealInline]


@admin.register(Meal)
class MealAdmin(admin.ModelAdmin):
    list_display = ['name', 'plan', 'order']
    inlines = [FoodItemInline]
