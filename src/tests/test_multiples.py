"""
Testes para o cálculo de múltiplos
"""

import pytest
from src.algorithms.multiples import MultiplesCalculator


class TestMultiples:
    """Testes para o cálculo de múltiplos."""
    
    def test_sum_multiples_of_3_or_5_function(self):
        """Testa função básica de soma de múltiplos de 3 ou 5."""
        calculator = MultiplesCalculator()
        assert calculator.sum_multiples_of_3_or_5(10) == 23
    
    def test_empty_numbers_list(self):
        """Testa lista vazia de números."""
        calculator = MultiplesCalculator()
        assert calculator.sum_multiples_of_3_or_5(0) == 0
    
    def test_negative_limit(self):
        """Testa limite negativo."""
        calculator = MultiplesCalculator()
        assert calculator.sum_multiples_of_3_or_5(-5) == 0
    
    def test_large_numbers(self):
        """Testa com números grandes."""
        calculator = MultiplesCalculator()
        assert calculator.sum_multiples_of_3_or_5(100) == 2318
    
    def test_verification_consistency(self):
        """Testa consistência entre diferentes chamadas."""
        calculator = MultiplesCalculator()
        
        # Múltiplas chamadas devem retornar o mesmo resultado
        result1 = calculator.sum_multiples_of_3_or_5(10)
        result2 = calculator.sum_multiples_of_3_or_5(10)
        
        assert result1 == result2 == 23
    
    def test_different_number_sets(self):
        """Testa diferentes limites."""
        calculator = MultiplesCalculator()
        assert calculator.sum_multiples_of_3_or_5(15) == 45
        assert calculator.sum_multiples_of_3_or_5(20) == 78


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
