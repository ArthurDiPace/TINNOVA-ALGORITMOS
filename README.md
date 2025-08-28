# Tinnova - Teste de Algoritmos

Implementação dos 4 desafios solicitados em Python.

## **Visão Geral**

Este projeto implementa **4 desafios de algoritmos** em Python de forma direta e eficiente.

## **Desafios Implementados**

### **1. Calculadora de Percentuais de Votos** (`/src/models/vote_calculator.py`)
Calcula percentuais de votos válidos, brancos e nulos em relação ao total de eleitores.

**Exemplo:**
```python
from src.models.vote_calculator import VoteCalculator

calculator = VoteCalculator(1000, 800, 150, 50)
print(f"Votos válidos: {calculator.valid_votes_percentage():.1f}%")  # 80.0%
print(f"Votos brancos: {calculator.blank_votes_percentage():.1f}%")  # 15.0%
print(f"Votos nulos: {calculator.null_votes_percentage():.1f}%")    # 5.0%
```

### **2. Algoritmo Bubble Sort** (`/src/algorithms/bubble_sort.py`)
Implementação do algoritmo de ordenação Bubble Sort com estatísticas básicas.

**Exemplo:**
```python
from src.algorithms.bubble_sort import BubbleSort

# Implementação do Bubble Sort
bubble = BubbleSort()
array = [5, 3, 2, 4, 7, 1, 0, 6]
sorted_array = bubble.sort(array)
print(f"Array ordenado: {sorted_array}")
```

### **3. Cálculo de Fatorial** (`/src/algorithms/factorial.py`)
Calcula o fatorial de números naturais usando classe.

**Exemplo:**
```python
from src.algorithms.factorial import FactorialCalculator

factorial_calc = FactorialCalculator()
result = factorial_calc.factorial(5)
print(result)  # 120
```

### **4. Soma de Múltiplos de 3 ou 5** (`/src/algorithms/multiples.py`)
Soma todos os números que são múltiplos de 3 ou 5 abaixo de um limite.

**Exemplo:**
```python
from src.algorithms.multiples import MultiplesCalculator

multiples_calc = MultiplesCalculator()
result = multiples_calc.sum_multiples_of_3_or_5(10)
print(result)  # 23 (3+5+6+9)
```

## **Como Executar**

### **Instalação**
```bash
# Clone o repositório
git clone <url-do-repo>
cd <projeto>

# Crie ambiente virtual
python -m venv env
source env/bin/activate  # No Windows: env\Scripts\activate

# Instale dependências
pip install -r requirements.txt
```

### **Execução**
```bash
# Execute todos os desafios
python src/main.py
```

### **Testes**
```bash
# Execute todos os testes
python -m pytest

# Execute testes específicos
python -m pytest src/tests/test_bubble_sort.py
python -m pytest src/tests/test_vote_calculator.py
python -m pytest src/tests/test_factorial.py
python -m pytest src/tests/test_multiples.py
```

## **Estrutura do Projeto**

```
src/
├── algorithms/             # Implementações dos algoritmos
│   ├── bubble_sort.py      # Bubble Sort + versões nativas Python
│   ├── factorial.py        # Cálculo de fatorial
│   └── multiples.py        # Soma de múltiplos
├── models/                 # Modelos de dados
│   └── vote_calculator.py  # Calculadora de votos
├── tests/                  # Testes unitários
│   ├── test_bubble_sort.py
│   ├── test_vote_calculator.py
│   ├── test_factorial.py
│   └── test_multiples.py
└── main.py                 # Arquivo principal
```

---