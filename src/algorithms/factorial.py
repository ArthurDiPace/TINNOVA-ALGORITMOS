"""
Implementação do cálculo de fatorial
"""


class FactorialCalculator:
    """Calculadora de fatorial."""
    
    def factorial(self, n):
        """
        Calcula o fatorial de um número natural.
        
        Args:
            n: Número natural (n >= 0)
            
        Returns:
            Fatorial de n
            
        Raises:
            ValueError: Se n for negativo
        """
        if n < 0:
            raise ValueError("Fatorial não é definido para números negativos")
        
        if n == 0 or n == 1:
            return 1
        
        result = 1
        for i in range(2, n + 1):
            result *= i
        
        return result
