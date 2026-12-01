from rest_framework import viewsets

from employees.permissions import WorkplaceMovePermission

from .models import Workplace
from .serializers import WorkplaceSerializer


class WorkplaceViewSet(viewsets.ModelViewSet):
    queryset = Workplace.objects.select_related("employee").order_by("table_number")
    serializer_class = WorkplaceSerializer
    permission_classes = [WorkplaceMovePermission]
