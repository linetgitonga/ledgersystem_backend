from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Household
from .serializers import HouseholdSerializer
from users.permissions import IsHomeownerOrAdmin

class HouseholdViewSet(viewsets.ModelViewSet):
    queryset = Household.objects.all()
    serializer_class = HouseholdSerializer
    permission_classes = [IsAuthenticated, IsHomeownerOrAdmin]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def get_queryset(self):
        if self.request.user.role == 'admin':
            return self.queryset
        return self.queryset.filter(members=self.request.user)