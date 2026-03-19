from rest_framework import generics, permissions
from .models import WorkoutPlan, WorkoutDay, Exercise
from .serializers import WorkoutPlanSerializer, WorkoutPlanListSerializer, WorkoutDaySerializer, ExerciseSerializer


class IsTrainer(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.is_trainer


class IsTrainerOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if hasattr(obj, 'trainer'):
            return obj.trainer == request.user
        if hasattr(obj, 'plan'):
            return obj.plan.trainer == request.user
        if hasattr(obj, 'day'):
            return obj.day.plan.trainer == request.user
        return False


# --- Workout Plans ---

class WorkoutPlanListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsTrainer]

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return WorkoutPlanListSerializer
        return WorkoutPlanSerializer

    def get_queryset(self):
        return WorkoutPlan.objects.filter(trainer=self.request.user).select_related('client__user')

    def perform_create(self, serializer):
        serializer.save(trainer=self.request.user)


class WorkoutPlanDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = WorkoutPlanSerializer
    permission_classes = [IsTrainer, IsTrainerOwner]

    def get_queryset(self):
        return WorkoutPlan.objects.filter(trainer=self.request.user).prefetch_related('days__exercises')


# --- Workout Days ---

class WorkoutDayListCreateView(generics.ListCreateAPIView):
    serializer_class = WorkoutDaySerializer
    permission_classes = [IsTrainer]

    def get_queryset(self):
        return WorkoutDay.objects.filter(plan__trainer=self.request.user, plan__pk=self.kwargs['plan_pk'])

    def perform_create(self, serializer):
        plan = generics.get_object_or_404(WorkoutPlan, pk=self.kwargs['plan_pk'], trainer=self.request.user)
        serializer.save(plan=plan)


class WorkoutDayDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = WorkoutDaySerializer
    permission_classes = [IsTrainer, IsTrainerOwner]

    def get_queryset(self):
        return WorkoutDay.objects.filter(plan__trainer=self.request.user, plan__pk=self.kwargs['plan_pk'])


# --- Exercises ---

class ExerciseListCreateView(generics.ListCreateAPIView):
    serializer_class = ExerciseSerializer
    permission_classes = [IsTrainer]

    def get_queryset(self):
        return Exercise.objects.filter(
            day__plan__trainer=self.request.user,
            day__pk=self.kwargs['day_pk']
        )

    def perform_create(self, serializer):
        day = generics.get_object_or_404(
            WorkoutDay,
            pk=self.kwargs['day_pk'],
            plan__trainer=self.request.user
        )
        serializer.save(day=day)


class ExerciseDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ExerciseSerializer
    permission_classes = [IsTrainer, IsTrainerOwner]

    def get_queryset(self):
        return Exercise.objects.filter(
            day__plan__trainer=self.request.user,
            day__pk=self.kwargs['day_pk']
        )
