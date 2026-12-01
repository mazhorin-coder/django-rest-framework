from rest_framework import serializers

from .models import Employee, EmployeeImage, EmployeeSkill, Skill


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ("id", "name")


class EmployeeSkillSerializer(serializers.ModelSerializer):
    skill_name = serializers.ReadOnlyField(source="skill.name")

    class Meta:
        model = EmployeeSkill
        fields = ("id", "skill", "skill_name", "level")


class EmployeeImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeImage
        fields = ("id", "image", "order")


class EmployeeListSerializer(serializers.ModelSerializer):
    skills = SkillSerializer(many=True, read_only=True)
    experience_days = serializers.ReadOnlyField()

    class Meta:
        model = Employee
        fields = (
            "id",
            "first_name",
            "last_name",
            "middle_name",
            "gender",
            "date_of_employment",
            "experience_days",
            "skills",
        )


class EmployeeDetailSerializer(serializers.ModelSerializer):
    skills_detail = EmployeeSkillSerializer(
        source="employeeskill_set", many=True, read_only=True
    )
    images = EmployeeImageSerializer(many=True, read_only=True)
    experience_days = serializers.ReadOnlyField()
    table_number = serializers.ReadOnlyField(source="workplace.table_number")

    class Meta:
        model = Employee
        fields = (
            "id",
            "user",
            "gender",
            "first_name",
            "last_name",
            "middle_name",
            "description",
            "date_of_employment",
            "experience_days",
            "table_number",
            "skills_detail",
            "images",
        )
