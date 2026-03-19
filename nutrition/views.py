from rest_framework import generics, permissions
from .models import NutritionPlan, Meal, FoodItem
from .serializers import NutritionPlanSerializer, NutritionPlanListSerializer, MealSerializer, FoodItemSerializer


class IsTrainer(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.is_trainer


class IsTrainerOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if hasattr(obj, 'trainer'):
            return obj.trainer == request.user
        if hasattr(obj, 'plan'):
            return obj.plan.trainer == request.user
        if hasattr(obj, 'meal'):
            return obj.meal.plan.trainer == request.user
        return False


# --- Nutrition Plans ---

class NutritionPlanListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsTrainer]

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return NutritionPlanListSerializer
        return NutritionPlanSerializer

    def get_queryset(self):
        return NutritionPlan.objects.filter(trainer=self.request.user).select_related('client__user')

    def perform_create(self, serializer):
        serializer.save(trainer=self.request.user)


class NutritionPlanDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = NutritionPlanSerializer
    permission_classes = [IsTrainer, IsTrainerOwner]

    def get_queryset(self):
        return NutritionPlan.objects.filter(trainer=self.request.user).prefetch_related('meals__food_items')


# --- Meals ---

class MealListCreateView(generics.ListCreateAPIView):
    serializer_class = MealSerializer
    permission_classes = [IsTrainer]

    def get_queryset(self):
        return Meal.objects.filter(plan__trainer=self.request.user, plan__pk=self.kwargs['plan_pk'])

    def perform_create(self, serializer):
        plan = generics.get_object_or_404(NutritionPlan, pk=self.kwargs['plan_pk'], trainer=self.request.user)
        serializer.save(plan=plan)


class MealDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = MealSerializer
    permission_classes = [IsTrainer, IsTrainerOwner]

    def get_queryset(self):
        return Meal.objects.filter(plan__trainer=self.request.user, plan__pk=self.kwargs['plan_pk'])


# --- Food Items ---

class FoodItemListCreateView(generics.ListCreateAPIView):
    serializer_class = FoodItemSerializer
    permission_classes = [IsTrainer]

    def get_queryset(self):
        return FoodItem.objects.filter(
            meal__plan__trainer=self.request.user,
            meal__pk=self.kwargs['meal_pk']
        )

    def perform_create(self, serializer):
        meal = generics.get_object_or_404(
            Meal,
            pk=self.kwargs['meal_pk'],
            plan__trainer=self.request.user
        )
        serializer.save(meal=meal)


class FoodItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = FoodItemSerializer
    permission_classes = [IsTrainer, IsTrainerOwner]

    def get_queryset(self):
        return FoodItem.objects.filter(
            meal__plan__trainer=self.request.user,
            meal__pk=self.kwargs['meal_pk']
        )
