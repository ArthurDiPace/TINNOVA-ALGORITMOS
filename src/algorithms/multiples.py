"""
Implementação da soma de múltiplos de 3 ou 5
"""


class MultiplesCalculator:
    """Calculadora de múltiplos de 3 ou 5."""
    
    def sum_multiples_of_3_or_5(self, limit):
        """
        Calcula a soma de todos os números que são múltiplos de 3 ou 5 abaixo do limite.
        
        Args:
            limit: Limite superior (exclusivo)
            
        Returns:
            Soma dos múltiplos de 3 ou 5
        """
        if limit <= 0:
            return 0
        
        total = 0
        for i in range(limit):
            if i % 3 == 0 or i % 5 == 0:
                total += i
        
        return total
