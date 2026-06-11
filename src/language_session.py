"""
Módulo de sessão de aprendizado de idioma
Gerencia a interação do utilizador durante a prática de idioma
"""

from src.config import LANGUAGES


class LanguageSession:
    """Gerencia uma sessão de aprendizado de idioma"""
    
    def __init__(self, user, language_choice):
        """
        Inicializa uma sessão de aprendizado
        
        Args:
            user (User): Objeto do utilizador
            language_choice (str): Escolha do idioma (1, 2 ou 3)
        """
        self.user = user
        self.language_choice = language_choice
        self.language_info = LANGUAGES[language_choice]
        self.messages_count = 0
    
    def run(self):
        """Executa a sessão de aprendizado"""
        # Saudação no idioma escolhido
        greeting = self.language_info['greeting'].format(nome=self.user.name)
        print(greeting)
        print()
        
        # Loop de prática
        while True:
            user_input = input(f"{self.user.name}: ").strip()
            
            # Verificar se é comando de saída
            if user_input.lower() == self.language_info['exit_word']:
                print(self.language_info['goodbye'])
                break
            
            # Se vazio, pedir novamente
            if not user_input:
                continue
            
            # Processar mensagem
            self.process_message(user_input)
            self.messages_count += 1
    
    def process_message(self, message):
        """
        Processa a mensagem do utilizador
        
        Args:
            message (str): Mensagem do utilizador
        """
        # Aqui pode adicionar lógica de correção, feedback, etc.
        language_name = self.language_info['name']
        print(f"ATLAS (em {language_name}): Ótimo! Você disse: {message}")
        print()