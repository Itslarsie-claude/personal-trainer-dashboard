from django.urls import path
from .views import ClientListCreateView, ClientDetailView, WeightLogListCreateView, WeightLogDetailView

urlpatterns = [
    path('', ClientListCreateView.as_view(), name='client-list-create'),
    path('<int:pk>/', ClientDetailView.as_view(), name='client-detail'),
    path('<int:client_pk>/weight/', WeightLogListCreateView.as_view(), name='weight-list-create'),
    path('<int:client_pk>/weight/<int:pk>/', WeightLogDetailView.as_view(), name='weight-detail'),
]
