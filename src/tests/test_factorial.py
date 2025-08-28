"""
Testes para o cálculo de fatorial
"""

import pytest
from src.algorithms.factorial import FactorialCalculator


class TestFactorial:
    """Testes para o cálculo de fatorial."""
    
    def test_factorial_zero(self):
        """Testa fatorial de zero."""
        calculator = FactorialCalculator()
        assert calculator.factorial(0) == 1
    
    def test_factorial_one(self):
        """Testa fatorial de um."""
        calculator = FactorialCalculator()
        assert calculator.factorial(1) == 1
    
    def test_factorial_small_numbers(self):
        """Testa fatorial de números pequenos."""
        calculator = FactorialCalculator()
        assert calculator.factorial(2) == 2
        assert calculator.factorial(3) == 6
        assert calculator.factorial(4) == 24
        assert calculator.factorial(5) == 120
    
    def test_factorial_larger_numbers(self):
        """Testa fatorial de números maiores."""
        calculator = FactorialCalculator()
        assert calculator.factorial(6) == 720
        assert calculator.factorial(7) == 5040
        assert calculator.factorial(8) == 40320
    
    def test_factorial_function(self):
        """Testa função fatorial direta."""
        calculator = FactorialCalculator()
        assert calculator.factorial(5) == 120
        assert calculator.factorial(10) == 3628800
    
    def test_negative_number_raises_error(self):
        """Testa se número negativo gera erro."""
        calculator = FactorialCalculator()
        with pytest.raises(ValueError, match="Fatorial não é definido para números negativos"):
            calculator.factorial(-1)
