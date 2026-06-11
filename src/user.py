"""
Módulo de utilizador
Gerencia dados e perfil do utilizador
"""

from datetime import datetime


class User:
    """Representa um utilizador do ATLAS"""
    
    def __init__(self, name):
        """
        Inicializa um utilizador
        
        Args:
            name (str): Nome do utilizador
        """
        self.name = name
        self.created_at = datetime.now()
        self.languages_learned = []
        self.total_sessions = 0
    
    def __str__(self):
        return f"User: {self.name}"
    
    def get_profile(self):
        """Retorna o perfil do utilizador"""
        return {
            'name': self.name,
            'created_at': self.created_at.strftime("%d/%m/%Y %H:%M:%S"),
            'languages': self.languages_learned,
            'total_sessions': self.total_sessions
        }