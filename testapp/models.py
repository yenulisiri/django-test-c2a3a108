from django.db import models
from django.contrib.auth.models import User

class Calculator(models.Model):
    result = models.FloatField(default=0.0)

    def add(self, a: float, b: float) -> float:
        return a + b

    def subtract(self, a: float, b: float) -> float:
        return a - b

    def multiply(self, a: float, b: float) -> float:
        return a * b

    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b

    def get_result(self) -> float:
        return self.result

    def clear(self) -> None:
        self.result = 0.0