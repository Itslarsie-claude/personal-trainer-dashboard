from django.contrib import admin
from .models import WorkoutPlan, WorkoutDay, Exercise


class ExerciseInline(admin.TabularInline):
    model = Exercise
    extra = 1


class WorkoutDayInline(admin.StackedInline):
    model = WorkoutDay
    extra = 1


@admin.register(WorkoutPlan)
class WorkoutPlanAdmin(admin.ModelAdmin):
    list_display = ['name', 'trainer', 'client', 'is_active', 'created_at']
    list_filter = ['is_active', 'trainer']
    inlines = [WorkoutDayInline]


@admin.register(WorkoutDay)
class WorkoutDayAdmin(admin.ModelAdmin):
    list_display = ['name', 'plan', 'order']
    inlines = [ExerciseInline]
