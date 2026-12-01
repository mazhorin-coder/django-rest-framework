from rest_framework import viewsets

from .filters import EmployeeFilter
from .models import Employee
from .permissions import EmployeePermission
from .serializers import EmployeeDetailSerializer, EmployeeListSerializer


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = (
        Employee.objects.select_related("workplace")
        .prefetch_related("skills", "employeeskill_set__skill", "images")
        .order_by("id")
    )
    permission_classes = [EmployeePermission]
    filterset_class = EmployeeFilter

    def get_serializer_class(self):
        if self.action == "list":
            return EmployeeListSerializer
        return EmployeeDetailSerializer
