from rest_framework.permissions import BasePermission

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'admin'

class IsHomeownerOrAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role in ('homeowner', 'admin')

class IsHelperOrHigher(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role in ('helper', 'homeowner', 'admin')

class IsViewerOrHigher(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated  # All roles can view, but restrict objects