from rest_framework import permissions


def is_admin(user):
    return bool(
        user
        and user.is_authenticated
        and (
            user.is_staff
            or user.is_superuser
            or user.groups.filter(name="Администратор").exists()
        )
    )


def is_caretaker(user):
    return bool(
        user
        and user.is_authenticated
        and user.groups.filter(name="Смотритель").exists()
    )


class EmployeePermission(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return is_admin(request.user)


class WorkplaceMovePermission(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return is_admin(request.user) or is_caretaker(request.user)
