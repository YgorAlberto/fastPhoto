#!/bin/bash

# Navegar para o diretório do script
cd "$(dirname "$0")"

# Remover venv antigo se estiver corrompido ou com erro de permissão
if [ -d "venv" ]; then
    echo "Limpando ambiente virtual antigo..."
    rm -rf venv
fi

echo "Criando novo ambiente virtual..."
python3 -m venv venv

# Ativar o ambiente virtual
source venv/bin/activate

# Atualizar o pip dentro do venv
pip install --upgrade pip

echo "Instalando Flask no ambiente isolado..."
# NÃO use --break-system-packages aqui. O venv serve justamente para NÃO quebrar o sistema.
pip install flask

# Verificar se a instalação deu certo
if python3 -c "import flask" &> /dev/null; then
    echo "Flask instalado com sucesso! Iniciando App..."
    python3 app.py
else
    echo "ERRO: Falha ao instalar o Flask dentro do venv."
    exit 1
fi
