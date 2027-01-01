from rest_framework import serializers

from .models import Employee, Task


class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = ["id", "full_name", "position"]


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = [
            "id",
            "title",
            "parent_task",
            "assignee",
            "deadline",
            "status",
            "priority",
        ]

    def validate(self, data):
        if data.get("parent_task") and data.get("parent_task") == data.get("assignee"):
            raise serializers.ValidationError("Нельзя назначить задачу на себя.")
        return data
