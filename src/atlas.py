"""
Módulo principal do ATLAS
Contém a classe Atlas que gerencia toda a aplicação
"""

from src.config import LANGUAGES, APP_TITLE, APP_CREATOR, APP_COMPANY, APP_DESCRIPTION
from src.user import User
from src.language_session import LanguageSession


class Atlas:
    """Classe principal do assistente de idiomas ATLAS"""
    
    def __init__(self):
        """Inicializa o ATLAS"""
        self.user = None
        self.language = None
        self.session = None
    
    def welcome(self):
        """Exibe mensagem de boas-vindas"""
        print('=' * 40)
        print(f'   {APP_TITLE}')
        print(f'   {APP_CREATOR}')
        print(f' {APP_COMPANY}')
        print('=' * 40)
        print()
    
    def get_user_name(self):
        """Obtém o nome do utilizador"""
        nome = input('Qual é o teu nome? ').strip()
        return nome
    
    def display_language_options(self):
        """Mostra opções de idiomas disponíveis"""
        print(f"🌍 Olá! Eu sou o ATLAS!")
        print(f"{APP_DESCRIPTION}")
        print()
        print("Idiomas disponíveis:")
        for key, lang_info in LANGUAGES.items():
            print(f"{key} - {lang_info['name']}")
        print()
    
    def select_language(self):
        """Permite ao utilizador escolher um idioma"""
        while True:
            escolha = input("Escolhe um número: ").strip()
            
            if escolha in LANGUAGES:
                self.language = escolha
                return True
            else:
                print(LANGUAGES['1']['invalid_option'])  # Usar mensagem em português como padrão
    
    def run(self):
        """Executa o fluxo principal do ATLAS"""
        # Obter nome do utilizador
        nome = self.get_user_name()
        self.user = User(nome)
        
        # Mostrar opções de idiomas
        self.display_language_options()
        
        # Selecionar idioma
        self.select_language()
        
        # Iniciar sessão de aprendizado
        self.session = LanguageSession(self.user, self.language)
        self.session.run()