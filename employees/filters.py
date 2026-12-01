from datetime import timedelta

import django_filters
from django.utils import timezone

from .models import Employee


class EmployeeFilter(django_filters.FilterSet):
    skills = django_filters.CharFilter(
        field_name="skills__name", lookup_expr="icontains", label="Навык"
    )
    min_experience = django_filters.NumberFilter(
        method="filter_min_experience", label="Минимальный стаж (дней)"
    )
    max_experience = django_filters.NumberFilter(
        method="filter_max_experience", label="Максимальный стаж (дней)"
    )

    class Meta:
        model = Employee
        fields = ["skills", "min_experience", "max_experience"]

    def filter_min_experience(self, queryset, name, value):
        cutoff_date = timezone.now().date() - timedelta(days=int(value))
        return queryset.filter(date_of_employment__lte=cutoff_date)

    def filter_max_experience(self, queryset, name, value):
        cutoff_date = timezone.now().date() - timedelta(days=int(value))
        return queryset.filter(date_of_employment__gte=cutoff_date)
