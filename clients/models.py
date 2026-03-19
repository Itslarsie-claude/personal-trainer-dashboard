from django.db import models
from django.conf import settings


class ClientProfile(models.Model):
    # De gebruikersaccount van de client (User met role=client)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='client_profile'
    )
    # De trainer die deze client beheert
    trainer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='clients'
    )
    date_of_birth = models.DateField(null=True, blank=True)
    phone_number = models.CharField(max_length=20, blank=True)
    goal = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user.full_name} (client van {self.trainer.full_name})'


class WeightLog(models.Model):
    client = models.ForeignKey(
        ClientProfile,
        on_delete=models.CASCADE,
        related_name='weight_logs'
    )
    weight_kg = models.DecimalField(max_digits=5, decimal_places=2)
    logged_at = models.DateField()
    note = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering = ['-logged_at']

    def __str__(self):
        return f'{self.client.user.full_name}: {self.weight_kg}kg op {self.logged_at}'
