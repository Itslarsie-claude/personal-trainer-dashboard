from django.urls import path
from .views import (
    WorkoutPlanListCreateView, WorkoutPlanDetailView,
    WorkoutDayListCreateView, WorkoutDayDetailView,
    ExerciseListCreateView, ExerciseDetailView,
)

urlpatterns = [
    path('', WorkoutPlanListCreateView.as_view(), name='workout-plan-list-create'),
    path('<int:pk>/', WorkoutPlanDetailView.as_view(), name='workout-plan-detail'),
    path('<int:plan_pk>/days/', WorkoutDayListCreateView.as_view(), name='workout-day-list-create'),
    path('<int:plan_pk>/days/<int:pk>/', WorkoutDayDetailView.as_view(), name='workout-day-detail'),
    path('<int:plan_pk>/days/<int:day_pk>/exercises/', ExerciseListCreateView.as_view(), name='exercise-list-create'),
    path('<int:plan_pk>/days/<int:day_pk>/exercises/<int:pk>/', ExerciseDetailView.as_view(), name='exercise-detail'),
]
