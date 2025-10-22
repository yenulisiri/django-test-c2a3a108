from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculator
from .serializers import CalculatorSerializer

class CalculatorAPIView(APIView):
    """
    API endpoints for basic calculator operations.
    """

    def get(self, request):
        """
        Retrieve the current calculator state.
        """
        calculator = Calculator.objects.first()  # Assuming only one calculator instance
        if not calculator:
            calculator = Calculator.objects.create()
        serializer = CalculatorSerializer(calculator)
        return Response(serializer.data)

    def post(self, request):
        """
        Perform a calculation.
        """
        operation = request.data.get('operation')
        a = request.data.get('a')
        b = request.data.get('b')

        if not all([operation, a, b]):
            return Response({"error": "Missing parameters."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            a = float(a)
            b = float(b)
        except ValueError:
            return Response({"error": "Invalid number format."}, status=status.HTTP_400_BAD_REQUEST)

        calculator = Calculator.objects.first()
        if not calculator:
            calculator = Calculator.objects.create()

        try:
            if operation == 'add':
                result = calculator.add(a, b)
            elif operation == 'subtract':
                result = calculator.subtract(a, b)
            elif operation == 'multiply':
                result = calculator.multiply(a, b)
            elif operation == 'divide':
                result = calculator.divide(a, b)
            else:
                return Response({"error": "Invalid operation."}, status=status.HTTP_400_BAD_REQUEST)

            calculator.result = result
            calculator.save()
            serializer = CalculatorSerializer(calculator)
            return Response(serializer.data, status=status.HTTP_200_OK)

        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request):
        """
        Clear the calculator.
        """
        calculator = Calculator.objects.first()
        if calculator:
            calculator.clear()
            calculator.save()
            serializer = CalculatorSerializer(calculator)
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response({"message": "Calculator not found."}, status=status.HTTP_404_NOT_FOUND)