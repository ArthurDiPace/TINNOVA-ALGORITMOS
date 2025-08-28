"""
Testes para o algoritmo Bubble Sort
"""

import pytest
from src.algorithms.bubble_sort import BubbleSort


class TestBubbleSort:
    """Testes para o algoritmo Bubble Sort."""
    
    def test_bubble_sort_class(self):
        """Testa a classe BubbleSort."""
        sorter = BubbleSort()
        array = [5, 3, 2, 4, 7, 1, 0, 6]
        expected = [0, 1, 2, 3, 4, 5, 6, 7]
        
        result = sorter.sort(array)
        assert result == expected
    
    def test_bubble_sort_empty_array(self):
        """Testa ordenação de array vazio."""
        sorter = BubbleSort()
        array = []
        result = sorter.sort(array)
        assert result == []
    
    def test_bubble_sort_single_element(self):
        """Testa ordenação de array com um elemento."""
        sorter = BubbleSort()
        array = [5]
        result = sorter.sort(array)
        assert result == [5]
    
    def test_bubble_sort_already_sorted(self):
        """Testa ordenação de array já ordenado."""
        sorter = BubbleSort()
        array = [1, 2, 3, 4, 5]
        result = sorter.sort(array)
        assert result == [1, 2, 3, 4, 5]
    
    def test_bubble_sort_reverse_sorted(self):
        """Testa ordenação de array em ordem reversa."""
        sorter = BubbleSort()
        array = [5, 4, 3, 2, 1]
        result = sorter.sort(array)
        assert result == [1, 2, 3, 4, 5]
    
    def test_bubble_sort_duplicate_elements(self):
        """Testa ordenação com elementos duplicados."""
        sorter = BubbleSort()
        array = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
        result = sorter.sort(array)
        assert result == [1, 1, 2, 3, 3, 4, 5, 5, 5, 6, 9]
    
    def test_bubble_sort_negative_numbers(self):
        """Testa ordenação com números negativos."""
        sorter = BubbleSort()
        array = [-5, 3, -2, 4, -7, 1, 0, -6]
        result = sorter.sort(array)
        assert result == [-7, -6, -5, -2, 0, 1, 3, 4]



if __name__ == "__main__":
    pytest.main([__file__, "-v"])
