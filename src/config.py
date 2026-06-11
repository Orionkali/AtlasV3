"""
Configuração centralizada do ATLAS
Define idiomas, mensagens e configurações gerais
"""

# Dicionário de idiomas disponíveis
LANGUAGES = {
    '1': {
        'name': 'Português',
        'code': 'pt',
        'greeting': 'Olá {nome}! Ótimo! Vamos praticar português!',
        'ask_input': 'Escreve algo em português: ',
        'goodbye': 'Até logo! Continua a praticar!',
        'invalid_option': 'Opção inválida. Escolhe 1, 2 ou 3.',
        'exit_word': 'sair'
    },
    '2': {
        'name': 'English',
        'code': 'en',
        'greeting': 'Hi {nome}! Great! Let\'s practice English!',
        'ask_input': 'Type something in English: ',
        'goodbye': 'See you soon! Keep practicing!',
        'invalid_option': 'Invalid option. Choose 1, 2, or 3.',
        'exit_word': 'exit'
    },
    '3': {
        'name': 'Español',
        'code': 'es',
        'greeting': '¡Hola {nome}! ¡Excelente! ¡Vamos a practicar español!',
        'ask_input': 'Escribe algo en español: ',
        'goodbye': '¡Hasta luego! ¡Sigue practicando!',
        'invalid_option': 'Opción inválida. Elige 1, 2 o 3.',
        'exit_word': 'salir'
    }
}

# Mensagens gerais
APP_TITLE = "ATLAS v0.3"
APP_CREATOR = "Criado por CÂNDIDO"
APP_COMPANY = "Max World Group @ 2026"
APP_DESCRIPTION = "O teu assistente pessoal de idiomas."