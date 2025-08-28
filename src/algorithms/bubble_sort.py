"""
Implementação do algoritmo Bubble Sort
"""


class BubbleSort:
    """Implementação do Bubble Sort com estatísticas."""
    
    def __init__(self):
        self.comparisons = 0
        self.swaps = 0
        self.iterations = 0
    
    def sort(self, array):
        """
        Ordena um array usando o algoritmo Bubble Sort.
        
        Args:
            array: Lista de elementos comparáveis
            
        Returns:
            Lista ordenada
        """
        if not array:
            return array
        
        arr = array.copy()
        n = len(arr)

        self.comparisons = 0
        self.swaps = 0
        self.iterations = 0
        
        for i in range(n):
            swapped = False
            self.iterations += 1
            
            for j in range(0, n - i - 1):
                self.comparisons += 1
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    self.swaps += 1
                    swapped = True
            
            if not swapped:
                break
        
        return arr
    
 
# !!! CURIOSIDADE !!!
# 
# CASO FOSSE BUSCAR POR UMA SOLUÇÃO MAIS EFICIENTE, PODEMOS USAR O MÉTODO NATIVO DO PYTHON
# 
# def sort_python(array):
#     """
#     Ordena um array usando o método nativo do Python.
    
#     Args:
#         array: Lista de elementos comparáveis
        
#     Returns:
#         Lista ordenada (nova lista, não modifica a original)
#     """
#     if not array:
#         return array
    
#     return sorted(array)


# def sort_native_inplace(array):
#     """
#     Ordena um array INPLACE usando o método nativo do Python.
#     Modifica a lista original.
    
#     Args:
#         array: Lista de elementos comparáveis
        
#     Returns:
#         None (modifica a lista original)
#     """
#     if not array:
#         return

#     array.sort()
    