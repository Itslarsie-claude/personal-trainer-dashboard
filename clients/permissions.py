from rest_framework import permissions
from .models import ClientProfile


class IsTrainerOfClient(permissions.BasePermission):
    """
    Staat toe:
    - Trainers die eigenaar zijn van de client
    - Clients die hun eigen data bekijken
    """

    def has_permission(self, request, view):
        return request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        user = request.user
        if user.is_trainer:
            if isinstance(obj, ClientProfile):
                return obj.trainer == user
            return obj.client.trainer == user
        if user.is_client:
            profile = ClientProfile.objects.filter(user=user).first()
            if isinstance(obj, ClientProfile):
                return obj == profile
            return obj.client == profile
        return False
