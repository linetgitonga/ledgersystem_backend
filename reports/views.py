from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from expenses.models import Expense
from django.db.models import Sum
from django.db.models.functions import TruncDay, TruncMonth
from users.permissions import IsViewerOrHigher

class DailyReportView(APIView):
    permission_classes = [IsAuthenticated, IsViewerOrHigher]

    def get(self, request):
        household_id = request.query_params.get('household_id')
        expenses = Expense.objects.filter(household_id=household_id).annotate(day=TruncDay('date')).values('day').annotate(total=Sum('cost'))
        return Response(expenses)

class MonthlyReportView(APIView):
    permission_classes = [IsAuthenticated, IsViewerOrHigher]

    def get(self, request):
        household_id = request.query_params.get('household_id')
        expenses = Expense.objects.filter(household_id=household_id).annotate(month=TruncMonth('date')).values('month', 'category').annotate(total=Sum('cost'))
        return Response(expenses)

# Add more report views as needed (weekly, budget comparison)