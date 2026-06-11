# 🌍 ATLAS v0.3

**ATLAS** é um assistente pessoal inteligente para aprendizado de idiomas criado em Python.

## 📋 Descrição

ATLAS permite que os utilizadores pratiquem idiomas de forma interativa através de uma interface em linha de comando. Atualmente suporta:
- 🇵🇹 Português
- 🇬🇧 English
- 🇪🇸 Español

## 🚀 Funcionalidades Atuais

- ✅ Saudação personalizada com nome do utilizador
- ✅ Seleção de idioma
- ✅ Sessão interativa de prática
- ✅ Suporte a múltiplos idiomas

## 📦 Instalação

### Pré-requisitos
- Python 3.7+
- pip (gerenciador de pacotes)

### Passos

1. **Clone o repositório:**
```bash
git clone https://github.com/Orionkali/AtlasV3.git
cd AtlasV3
```

2. **Crie um ambiente virtual (opcional mas recomendado):**
```bash
python3 -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
```

3. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

## 💻 Como Usar

Execute o programa:
```bash
python3 main.py
```

Após iniciar:
1. Digite seu nome
2. Escolha o idioma (1, 2 ou 3)
3. Comece a praticar!
4. Digite `sair` (português), `exit` (inglês) ou `salir` (espanhol) para sair

## 📁 Estrutura do Projeto

```
AtlasV3/
├── main.py                 # Ponto de entrada da aplicação
├── requirements.txt        # Dependências do projeto
├── README.md              # Este arquivo
├── .gitignore             # Arquivos a ignorar pelo Git
└── src/
    ├── __init__.py        # Inicialização do pacote
    ├── atlas.py           # Classe principal do ATLAS
    ├── config.py          # Configurações centralizadas
    ├── user.py            # Classe de utilizador
    └── language_session.py # Gerenciamento de sessões de aprendizado
```

## 🔜 Funcionalidades Futuras

- [ ] Correção automática de gramática
- [ ] Exercícios de vocabulário
- [ ] Sistema de pontos e recompensas
- [ ] Histórico de progresso
- [ ] Integração com APIs de tradução
- [ ] Suporte a mais idiomas
- [ ] Interface gráfica

## 👨‍💻 Autor

**CÂNDIDO**  
Max World Group @ 2026

## 📝 Licença

Este projeto é de código aberto. Sinta-se livre para usar e modificar.

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se livre para abrir issues ou fazer pull requests.

---

**Última atualização:** 2026-06-11