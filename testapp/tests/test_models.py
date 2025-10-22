from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculator

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_model_creation(self):
        calculator = Calculator.objects.create()
        self.assertIsInstance(calculator, Calculator)
        self.assertEqual(calculator.result, 0.0)

    def test_model_methods(self):
        calculator = Calculator.objects.create()

        result = calculator.add(5.0, 3.0)
        self.assertEqual(result, 8.0)

        result = calculator.subtract(10.0, 4.0)
        self.assertEqual(result, 6.0)

        result = calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)

        result = calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)

        with self.assertRaises(ValueError):
            calculator.divide(10.0, 0.0)

        self.assertEqual(calculator.get_result(), 0.0)

        calculator.result = 15.0
        calculator.clear()
        self.assertEqual(calculator.result, 0.0)