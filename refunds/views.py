from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Refund
from .serializers import RefundSerializer
from users.permissions import IsHelperOrHigher, IsHomeownerOrAdmin

class RefundViewSet(viewsets.ModelViewSet):
    queryset = Refund.objects.all()
    serializer_class = RefundSerializer
    permission_classes = [IsAuthenticated]

    def get_permissions(self):
        if self.action in ['create', 'list', 'retrieve']:
            return [IsHelperOrHigher()]
        elif self.action in ['update', 'approve', 'reject']:
            return [IsHomeownerOrAdmin()]
        return super().get_permissions()

    def get_queryset(self):
        if self.request.user.role == 'admin':
            return self.queryset
        return self.queryset.filter(requester=self.request.user) | self.queryset.filter(expenses__household__owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(requester=self.request.user)

    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        refund = self.get_object()
        refund.status = 'approved'
        refund.approver = request.user
        refund.save()
        # Trigger notification here
        return Response({'status': 'approved'})

    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        refund = self.get_object()
        refund.status = 'rejected'
        refund.approver = request.user
        refund.save()
        # Trigger notification here
        return Response({'status': 'rejected'})