from django.db import models
from users.models import User
from expenses.models import Expense

class Refund(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('paid', 'Paid'),
    )
    expenses = models.ManyToManyField(Expense)
    requester = models.ForeignKey(User, related_name='requested_refunds', on_delete=models.CASCADE)
    approver = models.ForeignKey(User, related_name='approved_refunds', on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)