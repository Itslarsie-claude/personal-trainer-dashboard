from django.db import models
from django.conf import settings


class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'In afwachting'
        CONFIRMED = 'confirmed', 'Bevestigd'
        CANCELLED = 'cancelled', 'Geannuleerd'
        COMPLETED = 'completed', 'Voltooid'

    trainer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='trainer_appointments'
    )
    client = models.ForeignKey(
        'clients.ClientProfile',
        on_delete=models.CASCADE,
        related_name='appointments'
    )
    title = models.CharField(max_length=200, default='Training')
    start_datetime = models.DateTimeField()
    end_datetime = models.DateTimeField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='created_appointments'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['start_datetime']

    def __str__(self):
        return f'{self.title} - {self.client.user.full_name} op {self.start_datetime:%d-%m-%Y %H:%M}'
