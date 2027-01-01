from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Employee, Task
from .serializers import EmployeeSerializer, TaskSerializer


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [IsAuthenticated]


class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=["get"])
    def busy_employees(self, request):
        """Занятые сотрудники (сортировка по количеству активных задач)."""
        employees = Employee.objects.all()
        result = []
        for emp in employees:
            active_tasks = emp.tasks.filter(status__in=["new", "in_progress"]).count()
            result.append(
                {
                    "employee": emp.full_name,
                    "position": emp.position,
                    "active_tasks": active_tasks,
                }
            )
        result.sort(key=lambda x: x["active_tasks"], reverse=True)
        return Response(result)

    @action(detail=False, methods=["get"])
    def important_tasks(self, request):
        """Важные задачи: не взятые в работу, но от которых зависят другие."""
        important = []
        for task in Task.objects.filter(status="new"):
            if task.subtasks.filter(status="in_progress").exists():
                important.append(
                    {
                        "task": task.title,
                        "deadline": task.deadline,
                        "assignee": task.assignee.full_name if task.assignee else None,
                    }
                )
        return Response(important)
