from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculator

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_url = reverse('calculator')  # Use reverse to get the URL

    def test_get_endpoint(self):
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.assertIn('id', response.data)
        self.assertIn('result', response.data)

    def test_post_endpoint_add_positive(self):
        data = {'operation': 'add', 'a': 12.34, 'b': 56.78}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertAlmostEqual(response.data['result'], 69.12, places=2)
        calculator = Calculator.objects.first()
        self.assertAlmostEqual(calculator.result, 69.12, places=2)

    def test_post_endpoint_add_negative(self):
        data = {'operation': 'add', 'a': 10.5, 'b': -5.25}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertAlmostEqual(response.data['result'], 5.25, places=2)
        calculator = Calculator.objects.first()
        self.assertAlmostEqual(calculator.result, 5.25, places=2)

    def test_post_endpoint_add_invalid_input(self):
        data = {'operation': 'add', 'a': 'abc', 'b': 12.34}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculator.objects.count(), 0) # Check if no new record was created

    def test_post_endpoint_add_overflow(self):
        data = {'operation': 'add', 'a': 1.7976931348623157E308, 'b': 1.7976931348623157E308}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST) # Or Internal Server Error depending on implementation
        self.assertIn('error', response.data)
        self.assertIn("float division by zero", str(response.data['error'])) # Check if overflow error is present
        self.assertEqual(Calculator.objects.count(), 0) # Check if no new record was created

    def test_post_endpoint_subtract_positive(self):
         data = {'operation': 'subtract', 'a': 10.5, 'b': 5.2}
         response = self.client.post(self.calculator_url, data, format='json')
         self.assertEqual(response.status_code, status.HTTP_200_OK)
         self.assertAlmostEqual(response.data['result'], 5.3, places=2)
         calculator = Calculator.objects.first()
         self.assertAlmostEqual(calculator.result, 5.3, places=2)

    def test_post_endpoint_subtract_negative(self):
        data = {'operation': 'subtract', 'a': 7.0, 'b': -3.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertAlmostEqual(response.data['result'], 10.0, places=2)
        calculator = Calculator.objects.first()
        self.assertAlmostEqual(calculator.result, 10.0, places=2)

    def test_post_endpoint_subtract_invalid_input(self):
        data = {'operation': 'subtract', 'a': 'abc', 'b': 5.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculator.objects.count(), 0)

    def test_post_endpoint_subtract_exceeding_precision(self):
        data = {'operation': 'subtract', 'a': 10.123456789, 'b': 5.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        calculator = Calculator.objects.first()
        self.assertAlmostEqual(calculator.result, 5.123456789, places=9)

    def test_post_endpoint_multiply_positive(self):
        data = {'operation': 'multiply', 'a': 2.5, 'b': 4.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertAlmostEqual(response.data['result'], 10.0, places=2)
        calculator = Calculator.objects.first()
        self.assertAlmostEqual(calculator.result, 10.0, places=2)

    def test_post_endpoint_multiply_negative(self):
        data = {'operation': 'multiply', 'a': -2.5, 'b': -4.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertAlmostEqual(response.data['result'], 10.0, places=2)
        calculator = Calculator.objects.first()
        self.assertAlmostEqual(calculator.result, 10.0, places=2)

    def test_post_endpoint_multiply_nan(self):
        data = {'operation': 'multiply', 'a': 'NaN', 'b': 4.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculator.objects.count(), 0)

    def test_post_endpoint_multiply_overflow(self):
        data = {'operation': 'multiply', 'a': 1.0e308, 'b': 2.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertIn("float division by zero", str(response.data['error']))
        self.assertEqual(Calculator.objects.count(), 0)

    def test_post_endpoint_divide_positive(self):
        data = {'operation': 'divide', 'a': 10.0, 'b': 2.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertAlmostEqual(response.data['result'], 5.0, places=2)
        calculator = Calculator.objects.first()
        self.assertAlmostEqual(calculator.result, 5.0, places=2)

    def test_post_endpoint_divide_negative(self):
        data = {'operation': 'divide', 'a': -10.0, 'b': 2.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertAlmostEqual(response.data['result'], -5.0, places=2)
        calculator = Calculator.objects.first()
        self.assertAlmostEqual(calculator.result, -5.0, places=2)

    def test_post_endpoint_divide_by_zero(self):
        data = {'operation': 'divide', 'a': 10.0, 'b': 0.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculator.objects.count(), 0)

    def test_post_endpoint_divide_invalid_input(self):
        data = {'operation': 'divide', 'a': 'abc', 'b': 2.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculator.objects.count(), 0)

    def test_delete_endpoint(self):
        Calculator.objects.create(result=5.0)
        response = self.client.delete(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertAlmostEqual(response.data['result'], 0.0, places=2)
        calculator = Calculator.objects.first()
        self.assertAlmostEqual(calculator.result, 0.0, places=2)

    def test_get_endpoint_persist_and_retrieve(self):
        Calculator.objects.create(result=25.5)
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertAlmostEqual(response.data['result'], 25.5, places=2)