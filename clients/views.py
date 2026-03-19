from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import ClientProfile, WeightLog
from .serializers import CreateClientSerializer, ClientProfileSerializer, WeightLogSerializer
from .permissions import IsTrainerOfClient


class IsTrainer(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.is_trainer


class ClientListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsTrainer]

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return CreateClientSerializer
        return ClientProfileSerializer

    def get_queryset(self):
        return ClientProfile.objects.filter(trainer=self.request.user).select_related('user')

    def create(self, request, *args, **kwargs):
        serializer = CreateClientSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        profile = serializer.save()
        return Response(ClientProfileSerializer(profile).data, status=status.HTTP_201_CREATED)


class ClientDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ClientProfileSerializer
    permission_classes = [IsTrainerOfClient]

    def get_queryset(self):
        return ClientProfile.objects.filter(trainer=self.request.user).select_related('user')


class WeightLogListCreateView(generics.ListCreateAPIView):
    serializer_class = WeightLogSerializer
    permission_classes = [IsTrainerOfClient]

    def get_client(self):
        return generics.get_object_or_404(
            ClientProfile, pk=self.kwargs['client_pk'], trainer=self.request.user
        )

    def get_queryset(self):
        return WeightLog.objects.filter(client__pk=self.kwargs['client_pk'])

    def perform_create(self, serializer):
        serializer.save(client=self.get_client())


class WeightLogDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = WeightLogSerializer
    permission_classes = [IsTrainerOfClient]

    def get_queryset(self):
        return WeightLog.objects.filter(client__pk=self.kwargs['client_pk'])
