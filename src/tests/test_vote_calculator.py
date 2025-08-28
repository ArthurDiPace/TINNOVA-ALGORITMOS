"""
Testes para o VoteCalculator
"""

from src.models.vote_calculator import VoteCalculator


class TestVoteCalculator:
    """Testes para a classe VoteCalculator."""
    
    def test_valid_vote_calculator_creation(self):
        """Testa criação válida de um VoteCalculator."""
        calculator = VoteCalculator(1000, 800, 150, 50)
        
        assert calculator.total_voters == 1000
        assert calculator.valid_votes == 800
        assert calculator.blank_votes == 150
        assert calculator.null_votes == 50
    
    def test_valid_votes_percentage(self):
        """Testa cálculo de percentual de votos válidos."""
        calculator = VoteCalculator(1000, 800, 150, 50)
        
        expected = 80.0
        assert calculator.valid_votes_percentage() == expected
    
    def test_blank_votes_percentage(self):
        """Testa cálculo de percentual de votos brancos."""
        calculator = VoteCalculator(1000, 800, 150, 50)
        
        expected = 15.0
        assert calculator.blank_votes_percentage() == expected
    
    def test_null_votes_percentage(self):
        """Testa cálculo de percentual de votos nulos."""
        calculator = VoteCalculator(1000, 800, 150, 50)
        
        expected = 5.0  # 50/1000 * 100
        assert calculator.null_votes_percentage() == expected
    
    def test_zero_total_voters(self):
        """Testa comportamento com zero eleitores."""
        calculator = VoteCalculator(0, 0, 0, 0)
        
        assert calculator.valid_votes_percentage() == 0.0
        assert calculator.blank_votes_percentage() == 0.0
        assert calculator.null_votes_percentage() == 0.0
    
    def test_different_vote_scenario(self):
        """Testa com diferentes números de votos."""
        calculator = VoteCalculator(500, 400, 80, 20)
        assert calculator.valid_votes_percentage() == 80.0
        assert calculator.blank_votes_percentage() == 16.0
        assert calculator.null_votes_percentage() == 4.0
    
    def test_edge_case_single_voter(self):
        """Testa caso extremo com um eleitor."""
        calculator = VoteCalculator(1, 1, 0, 0)
        assert calculator.valid_votes_percentage() == 100.0
        assert calculator.blank_votes_percentage() == 0.0
        assert calculator.null_votes_percentage() == 0.0
    
    def test_all_blank_votes(self):
        """Testa cenário com todos os votos brancos."""
        calculator = VoteCalculator(100, 0, 100, 0)
        assert calculator.valid_votes_percentage() == 0.0
        assert calculator.blank_votes_percentage() == 100.0
        assert calculator.null_votes_percentage() == 0.0
    
    def test_all_null_votes(self):
        """Testa cenário com todos os votos nulos."""
        calculator = VoteCalculator(100, 0, 0, 100)
        assert calculator.valid_votes_percentage() == 0.0
        assert calculator.blank_votes_percentage() == 0.0
        assert calculator.null_votes_percentage() == 100.0
