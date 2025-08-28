#!/usr/bin/env python3
"""
Tinnova - Teste de Algoritmos
Implementação dos 4 desafios solicitados
"""

from src.models.vote_calculator import VoteCalculator
from src.algorithms.bubble_sort import BubbleSort
from src.algorithms.factorial import FactorialCalculator
from src.algorithms.multiples import MultiplesCalculator


def main():
    """Executa todos os desafios de forma simples e direta."""
    print("=" * 60)
    print("TINNOVA - TESTE DE ALGORITMOS")
    print("=" * 60)
    
    # Cálculo de percentuais de votos
    print("\n1. CÁLCULO DE PERCENTUAIS DE VOTOS")
    print("-" * 40)
    
    total_voters = 1000
    valid_votes = 800
    blank_votes = 150
    null_votes = 50
    
    calculator = VoteCalculator(total_voters, valid_votes, blank_votes, null_votes)
    
    print(f"Total de eleitores: {total_voters}")
    print(f"Votos válidos: {valid_votes} ({calculator.valid_votes_percentage():.1f}%)")
    print(f"Votos brancos: {blank_votes} ({calculator.blank_votes_percentage():.1f}%)")
    print(f"Votos nulos: {null_votes} ({calculator.null_votes_percentage():.1f}%)")
    
    # Bubble Sort
    print("\n2. BUBBLE SORT")
    print("-" * 40)
    
    array = [5, 3, 2, 4, 7, 1, 0, 6]
    print(f"Array original: {array}")
    
    sorter = BubbleSort()
    sorted_array = sorter.sort(array.copy())
    print(f"Array ordenado: {sorted_array}")
    
    # Cálculo de Fatorial
    print("\n3. CÁLCULO DE FATORIAL")
    print("-" * 40)
    
    n = 5
    factorial_calc = FactorialCalculator()
    result = factorial_calc.factorial(n)
    print(f"{n}! = {result}")
    
    # Soma de múltiplos de 3 ou 5
    print("\n4. SOMA DE MÚLTIPLOS DE 3 OU 5")
    print("-" * 40)
    
    limit = 10
    multiples_calc = MultiplesCalculator()
    result = multiples_calc.sum_multiples_of_3_or_5(limit)
    print(f"Soma dos múltiplos de 3 ou 5 abaixo de {limit}: {result}")
    
    print("\n" + "=" * 60)
    print("TODOS OS DESAFIOS EXECUTADOS COM SUCESSO!")
    print("=" * 60)


if __name__ == "__main__":
    main()
