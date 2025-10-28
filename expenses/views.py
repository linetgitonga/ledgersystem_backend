from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Expense
from .serializers import ExpenseSerializer
from users.permissions import IsHelperOrHigher

class ExpenseViewSet(viewsets.ModelViewSet):
    queryset = Expense.objects.all()
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated, IsHelperOrHigher]

    def get_queryset(self):
        return self.queryset.filter(household__members=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)