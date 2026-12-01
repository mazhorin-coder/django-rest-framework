from rest_framework import serializers

from .models import Workplace


class WorkplaceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Workplace
        fields = ("id", "table_number", "description", "employee")

    def validate(self, attrs):
        instance = Workplace(**attrs)
        if self.instance:
            instance.pk = self.instance.pk
            instance.table_number = attrs.get(
                "table_number", self.instance.table_number
            )
            instance.employee = attrs.get("employee", self.instance.employee)
        instance.clean()
        return attrs
