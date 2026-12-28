"""Reusable role checks. Other modules can import these.

Example:  permission_classes = [HasRole(Role.DOCTOR, Role.LAB_STAFF)]
"""
from rest_framework.permissions import BasePermission


def HasRole(*roles):
    class _HasRole(BasePermission):
        def has_permission(self, request, view):
            user = request.user
            return bool(user and user.is_authenticated and user.role in roles)

    return _HasRole
