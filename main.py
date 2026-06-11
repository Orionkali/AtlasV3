#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
ATLAS v0.3 - Language Learning Bot
Criado por CÂNDIDO
Max World Group @ 2026
"""

from src.atlas import Atlas
from src.config import LANGUAGES

def main():
    """Função principal do ATLAS"""
    atlas = Atlas()
    atlas.welcome()
    atlas.run()

if __name__ == "__main__":
    main()