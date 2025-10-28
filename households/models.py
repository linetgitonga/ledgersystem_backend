from django.db import models
from users.models import User

class Household(models.Model):
    name = models.CharField(max_length=255)
    owner = models.ForeignKey(User, related_name='owned_households', on_delete=models.CASCADE)
    members = models.ManyToManyField(User, related_name='households')
    budget_settings = models.JSONField(default=dict)  # e.g., {'food': 1000, 'transport': 500}
    language = models.CharField(max_length=10, default='en')
    currency = models.CharField(max_length=3, default='KES')
    created_at = models.DateTimeField(auto_now_add=True)