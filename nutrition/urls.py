from django.urls import path
from .views import (
    NutritionPlanListCreateView, NutritionPlanDetailView,
    MealListCreateView, MealDetailView,
    FoodItemListCreateView, FoodItemDetailView,
)

urlpatterns = [
    path('', NutritionPlanListCreateView.as_view(), name='nutrition-plan-list-create'),
    path('<int:pk>/', NutritionPlanDetailView.as_view(), name='nutrition-plan-detail'),
    path('<int:plan_pk>/meals/', MealListCreateView.as_view(), name='meal-list-create'),
    path('<int:plan_pk>/meals/<int:pk>/', MealDetailView.as_view(), name='meal-detail'),
    path('<int:plan_pk>/meals/<int:meal_pk>/food/', FoodItemListCreateView.as_view(), name='food-list-create'),
    path('<int:plan_pk>/meals/<int:meal_pk>/food/<int:pk>/', FoodItemDetailView.as_view(), name='food-detail'),
]
