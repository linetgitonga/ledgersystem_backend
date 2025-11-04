from django.db import models
from users.models import User
from households.models import Household

class Expense(models.Model):
    CATEGORY_CHOICES = (
        ('food', 'Food'),
        ('cleaning', 'Cleaning'),
        ('utilities', 'Utilities'),
        ('transport', 'Transport'),
        ('other', 'Other'),
    )
    date = models.DateField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    item_details = models.TextField()
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    sub_costs = models.JSONField(default=list, null=True)  # e.g., [{'item': 'vegetables', 'cost': 100}, ...]
    media_attachment = models.FileField(upload_to='expenses/', blank=True, null=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    household = models.ForeignKey(Household, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)