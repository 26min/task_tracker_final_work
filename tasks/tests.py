from datetime import date

from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient

from .models import Employee, Task

User = get_user_model()


class EmployeeModelTest(TestCase):
    def test_employee_creation(self):
        emp = Employee.objects.create(full_name="Иван Иванов", position="Разработчик")
        self.assertEqual(emp.full_name, "Иван Иванов")
        self.assertEqual(str(emp), "Иван Иванов")


class TaskModelTest(TestCase):
    def setUp(self):
        self.employee = Employee.objects.create(
            full_name="Иван", position="Разработчик"
        )
        self.task = Task.objects.create(
            title="Задача 1",
            assignee=self.employee,
            deadline=date.today(),
            status="new",
            priority=1,
        )

    def test_task_creation(self):
        self.assertEqual(self.task.title, "Задача 1")
        self.assertEqual(self.task.assignee, self.employee)
        self.assertEqual(self.task.status, "new")


class TaskViewSetTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username="test", password="123")
        self.client.force_authenticate(user=self.user)
        self.employee = Employee.objects.create(
            full_name="Иван", position="Разработчик"
        )
        self.task = Task.objects.create(
            title="Задача 1",
            assignee=self.employee,
            deadline=date.today(),
            status="new",
            priority=1,
        )

    def test_list_tasks(self):
        response = self.client.get("/api/tasks/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_task(self):
        data = {
            "title": "Задача 2",
            "assignee": self.employee.id,
            "deadline": date.today().isoformat(),
            "status": "new",
            "priority": 2,
        }
        response = self.client.post("/api/tasks/", data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_busy_employees(self):
        response = self.client.get("/api/tasks/busy_employees/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_important_tasks(self):
        response = self.client.get("/api/tasks/important_tasks/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_unauthorized(self):
        self.client.force_authenticate(user=None)
        response = self.client.get("/api/tasks/")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
