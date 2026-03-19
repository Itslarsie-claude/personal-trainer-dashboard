from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['title', 'client', 'trainer', 'start_datetime', 'status']
    list_filter = ['status', 'trainer']
    search_fields = ['client__user__email', 'title']
