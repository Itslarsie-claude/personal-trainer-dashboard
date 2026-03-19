from django.db import models
from django.conf import settings


class Plan(models.Model):
    name = models.CharField(max_length=100)  # bijv. "Starter", "Pro", "Business"
    max_clients = models.PositiveIntegerField()
    price_monthly = models.DecimalField(max_digits=8, decimal_places=2)
    stripe_price_id = models.CharField(max_length=100, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.name} (€{self.price_monthly}/mnd)'


class Subscription(models.Model):
    class Status(models.TextChoices):
        ACTIVE = 'active', 'Actief'
        CANCELLED = 'cancelled', 'Geannuleerd'
        PAST_DUE = 'past_due', 'Betaling achterstallig'
        TRIALING = 'trialing', 'Proefperiode'

    trainer = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='subscription'
    )
    plan = models.ForeignKey(Plan, on_delete=models.PROTECT)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.TRIALING)
    stripe_subscription_id = models.CharField(max_length=100, blank=True)
    stripe_customer_id = models.CharField(max_length=100, blank=True)
    current_period_end = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.trainer.full_name} - {self.plan.name} ({self.status})'
