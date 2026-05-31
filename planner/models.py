from django.db import models
import uuid

class DateInvitation(models.Model):

    token = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False
    )

    accepted = models.BooleanField(
        null=True,
        blank=True
    )

    date_choice = models.DateField(
        null=True,
        blank=True
    )

    FOOD_CHOICES = [
        ('pizza', 'Pizza'),
        ('burger', 'Burger'),
        ('sushi', 'Sushi'),
        ('pasta', 'Pasta'),
    ]

    food_choice = models.CharField(
        max_length=50,
        choices=FOOD_CHOICES,
        blank=True
    )

    RESTAURANT_CHOICES = [
        ('italian', 'Italian Restaurant'),
        ('sushi', 'Sushi Restaurant'),
        ('cafe', 'Romantic Cafe'),
        ('burger', 'Burger House'),
    ]

    restaurant = models.CharField(
        max_length=50,
        choices=RESTAURANT_CHOICES,
        blank=True
    )

    message = models.TextField(
        blank=True
    )

    def __str__(self):
        return f"Invitation {self.id}"