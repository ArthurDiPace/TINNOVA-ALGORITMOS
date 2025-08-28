"""
Calculadora de percentuais de votos para eleições
"""


class VoteCalculator:
    """
    Calcula percentuais de votos válidos, brancos e nulos em relação ao total de eleitores.
    """
    
    def __init__(self, total_voters, valid_votes, blank_votes, null_votes):
        """
        Inicializa a calculadora de votos.
        
        Args:
            total_voters: Total de eleitores
            valid_votes: Total de votos válidos
            blank_votes: Total de votos brancos
            null_votes: Total de votos nulos
        """
        self.total_voters = total_voters
        self.valid_votes = valid_votes
        self.blank_votes = blank_votes
        self.null_votes = null_votes
    
    def valid_votes_percentage(self):
        """
        Calcula o percentual de votos válidos em relação ao total de eleitores.
        
        Returns:
            Percentual de votos válidos (0.0 a 100.0)
        """
        if self.total_voters == 0:
            return 0.0
        return (self.valid_votes / self.total_voters) * 100
    
    def blank_votes_percentage(self):
        """
        Calcula o percentual de votos brancos em relação ao total de eleitores.
        
        Returns:
            Percentual de votos brancos (0.0 a 100.0)
        """
        if self.total_voters == 0:
            return 0.0
        return (self.blank_votes / self.total_voters) * 100
    
    def null_votes_percentage(self):
        """
        Calcula o percentual de votos nulos em relação ao total de eleitores.
        
        Returns:
            Percentual de votos nulos (0.0 a 100.0)
        """
        if self.total_voters == 0:
            return 0.0
        return (self.null_votes / self.total_voters) * 100
