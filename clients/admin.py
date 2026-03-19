from django.contrib import admin
from .models import ClientProfile, WeightLog


class WeightLogInline(admin.TabularInline):
    model = WeightLog
    extra = 0


@admin.register(ClientProfile)
class ClientProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'trainer', 'created_at']
    list_filter = ['trainer']
    search_fields = ['user__email', 'user__first_name', 'user__last_name']
    inlines = [WeightLogInline]


@admin.register(WeightLog)
class WeightLogAdmin(admin.ModelAdmin):
    list_display = ['client', 'weight_kg', 'logged_at']
    list_filter = ['client']
