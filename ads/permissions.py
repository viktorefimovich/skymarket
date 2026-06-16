from rest_framework.permissions import BasePermission


class IsOwnerOrAdmin(BasePermission):
    """Редактировать/удалять объект может только его автор или администратор."""

    def has_object_permission(self, request, view, obj) -> bool:
        return request.user.is_admin or obj.author == request.user
