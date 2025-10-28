import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ledger_system.settings')
django.setup()

from users.models import User
from households.models import Household
from expenses.models import Expense
from refunds.models import Refund
from notifications.models import Notification
from django.utils import timezone
import random
from decimal import Decimal

# Mock data functions
def create_mock_users():
    roles = ['admin', 'homeowner', 'helper', 'viewer']
    languages = ['en', 'sw', 'ki']
    users_data = [
        {'username': 'admin1', 'email': 'admin@example.com', 'role': 'admin', 'phone_number': '+254712345678'},
        {'username': 'homeowner1', 'email': 'homeowner@example.com', 'role': 'homeowner', 'phone_number': '+254712345679'},
        {'username': 'helper1', 'email': 'helper@example.com', 'role': 'helper', 'phone_number': '+254712345680'},
        {'username': 'viewer1', 'email': 'viewer@example.com', 'role': 'viewer', 'phone_number': '+254712345681'},
    ]
    for data in users_data:
        User.objects.update_or_create(
            username=data['username'],
            defaults={
                'email': data['email'],
                'role': data['role'],
                'phone_number': data['phone_number'],
                'preferred_language': random.choice(languages),
                'password': 'testpass123'
            }
        )
    return User.objects.all()

def create_mock_households(users):
    households_data = [
        {'name': 'Household A', 'owner': users[1], 'budget_settings': {'food': 1000, 'transport': 500}, 'language': 'en', 'currency': 'KES'},
        {'name': 'Household B', 'owner': users[2], 'budget_settings': {'food': 1200, 'cleaning': 300}, 'language': 'sw', 'currency': 'KES'},
    ]
    households = []
    for data in households_data:
        household = Household.objects.update_or_create(
            name=data['name'],
            defaults={
                'owner': data['owner'],
                'budget_settings': data['budget_settings'],
                'language': data['language'],
                'currency': data['currency']
            }
        )[0]
        household.members.add(users[0], users[2], users[3])  # Add admin, helper, viewer
        households.append(household)
    return households

def create_mock_expenses(users, households):
    categories = ['food', 'cleaning', 'utilities', 'transport', 'other']
    expenses_data = [
        {
            'date': timezone.now().date(),
            'category': random.choice(categories),
            'item_details': 'Market purchase',
            'cost': Decimal('150.50'),
            'sub_costs': [{'item': 'vegetables', 'cost': float(Decimal('70.25'))}, {'item': 'meat', 'cost': float(Decimal('80.25'))}],
            'user': users[2],  # Helper
            'household': households[0]
        },
        {
            'date': timezone.now().date() - timezone.timedelta(days=1),
            'category': random.choice(categories),
            'item_details': 'Cleaning supplies',
            'cost': Decimal('200.00'),
            'sub_costs': [{'item': 'detergent', 'cost': float(Decimal('100.00'))}],
            'user': users[2],
            'household': households[1]
        },
    ]
    for data in expenses_data:
        Expense.objects.update_or_create(
            date=data['date'],
            item_details=data['item_details'],
            defaults={
                'category': data['category'],
                'cost': data['cost'],
                'sub_costs': data['sub_costs'],  # Now contains floats
                'user': data['user'],
                'household': data['household']
            }
        )

def create_mock_refunds(users, expenses):
    expenses_list = list(Expense.objects.all())
    refunds_data = [
        {
            'expenses': [expenses_list[0].id],
            'requester': users[2],  # Helper
            'status': 'pending',
            'notes': 'Request for market purchase refund'
        },
        {
            'expenses': [expenses_list[1].id],
            'requester': users[2],
            'status': 'approved',
            'approver': users[1],  # Homeowner
            'notes': 'Approved cleaning supplies refund'
        },
    ]
    for data in refunds_data:
        refund = Refund.objects.update_or_create(
            requester=data['requester'],
            defaults={'status': data['status'], 'notes': data['notes']}
        )[0]
        if 'approver' in data:
            refund.approver = data['approver']
        refund.expenses.set(Expense.objects.filter(id__in=data['expenses']))
        refund.save()

def create_mock_notifications(users):
    notifications_data = [
        {'user': users[1], 'message': 'New refund request from helper'},
        {'user': users[2], 'message': 'Please record expenses for today'},
    ]
    for data in notifications_data:
        Notification.objects.update_or_create(
            user=data['user'],
            defaults={'message': data['message']}
        )

# Execute mock data creation
if __name__ == '__main__':
    print("Adding mock data to the database...")
    users = create_mock_users()
    households = create_mock_households(users)
    create_mock_expenses(users, households)
    create_mock_refunds(users, list(Expense.objects.all()))
    create_mock_notifications(users)
    print("Mock data added successfully!")