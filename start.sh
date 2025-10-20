#!/bin/bash

# Linux AI Troubleshooter - Start Script
# Este script inicia o backend e frontend automaticamente

set -e

# Cores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Diretório do projeto
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo -e "${BLUE}╔════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║   Linux AI Troubleshooter - Inicializando     ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════╝${NC}"
echo ""

# Verificar dependências
check_dependency() {
    if ! command -v "$1" &> /dev/null; then
        echo -e "${RED}✗ $1 não encontrado. Por favor, instale $1${NC}"
        echo -e "${YELLOW}  Consulte INSTALL.md para instruções${NC}"
        exit 1
    else
        echo -e "${GREEN}✓ $1 encontrado${NC}"
    fi
}

echo -e "${BLUE}Verificando dependências...${NC}"
check_dependency python3
check_dependency poetry
check_dependency node
check_dependency npm
echo ""

# Verificar se .env existe
if [ ! -f "$PROJECT_DIR/backend/.env" ]; then
    echo -e "${YELLOW}⚠ Arquivo .env não encontrado!${NC}"
    echo -e "${YELLOW}  Criando .env a partir de .env.example...${NC}"
    cp "$PROJECT_DIR/backend/.env.example" "$PROJECT_DIR/backend/.env"
    echo -e "${RED}  ATENÇÃO: Configure suas API keys em backend/.env${NC}"
    echo ""
fi

# Função para limpar processos ao sair
cleanup() {
    echo -e "\n${YELLOW}Parando aplicação...${NC}"
    if [ ! -z "$BACKEND_PID" ]; then
        kill $BACKEND_PID 2>/dev/null || true
    fi
    if [ ! -z "$FRONTEND_PID" ]; then
        kill $FRONTEND_PID 2>/dev/null || true
    fi
    if [ ! -z "$OLLAMA_PID" ]; then
        kill $OLLAMA_PID 2>/dev/null || true
    fi
    echo -e "${GREEN}✓ Aplicação parada${NC}"
    exit 0
}

trap cleanup SIGINT SIGTERM EXIT

# Iniciar Ollama se instalado
if command -v ollama &> /dev/null; then
    echo -e "${BLUE}Verificando Ollama...${NC}"
    if ! pgrep -x "ollama" > /dev/null; then
        echo -e "${GREEN}Iniciando Ollama...${NC}"
        ollama serve > /tmp/ollama.log 2>&1 &
        OLLAMA_PID=$!
        sleep 2
        echo -e "${GREEN}✓ Ollama iniciado (PID: $OLLAMA_PID)${NC}"
    else
        echo -e "${GREEN}✓ Ollama já está rodando${NC}"
    fi
    echo ""
fi

# Iniciar Backend
echo -e "${BLUE}Iniciando Backend...${NC}"
cd "$PROJECT_DIR/backend"

# Verificar se as dependências estão instaladas
if [ ! -d "$PROJECT_DIR/backend/.venv" ]; then
    echo -e "${YELLOW}Instalando dependências do backend...${NC}"
    poetry install
fi

# Iniciar backend em background
poetry run python -m backend.api.main > /tmp/troubleshooter-backend.log 2>&1 &
BACKEND_PID=$!
echo -e "${GREEN}✓ Backend iniciado (PID: $BACKEND_PID)${NC}"
echo -e "${BLUE}  Aguardando backend inicializar...${NC}"
sleep 3

# Verificar se o backend está respondendo
if curl -s http://127.0.0.1:8765/health > /dev/null; then
    echo -e "${GREEN}✓ Backend está respondendo${NC}"
else
    echo -e "${RED}✗ Backend não está respondendo${NC}"
    echo -e "${YELLOW}  Verifique os logs em: /tmp/troubleshooter-backend.log${NC}"
    exit 1
fi
echo ""

# Iniciar Frontend
echo -e "${BLUE}Iniciando Frontend...${NC}"
cd "$PROJECT_DIR/frontend"

# Verificar se as dependências estão instaladas
if [ ! -d "$PROJECT_DIR/frontend/node_modules" ]; then
    echo -e "${YELLOW}Instalando dependências do frontend...${NC}"
    npm install
fi

# Iniciar frontend em background
npm run dev > /tmp/troubleshooter-frontend.log 2>&1 &
FRONTEND_PID=$!
echo -e "${GREEN}✓ Frontend iniciado (PID: $FRONTEND_PID)${NC}"
sleep 3
echo ""

# Informações finais
echo -e "${GREEN}╔════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║        Aplicação iniciada com sucesso!         ║${NC}"
echo -e "${GREEN}╚════════════════════════════════════════════════╝${NC}"
echo ""
echo -e "${BLUE}URLs:${NC}"
echo -e "  Frontend: ${GREEN}http://localhost:1420${NC}"
echo -e "  Backend:  ${GREEN}http://127.0.0.1:8765${NC}"
echo ""
echo -e "${BLUE}Processos:${NC}"
echo -e "  Backend PID:  ${YELLOW}$BACKEND_PID${NC}"
echo -e "  Frontend PID: ${YELLOW}$FRONTEND_PID${NC}"
if [ ! -z "$OLLAMA_PID" ]; then
    echo -e "  Ollama PID:   ${YELLOW}$OLLAMA_PID${NC}"
fi
echo ""
echo -e "${BLUE}Logs:${NC}"
echo -e "  Backend:  ${YELLOW}/tmp/troubleshooter-backend.log${NC}"
echo -e "  Frontend: ${YELLOW}/tmp/troubleshooter-frontend.log${NC}"
if [ ! -z "$OLLAMA_PID" ]; then
    echo -e "  Ollama:   ${YELLOW}/tmp/ollama.log${NC}"
fi
echo ""
echo -e "${YELLOW}Pressione Ctrl+C para parar a aplicação${NC}"
echo ""

# Manter o script rodando
wait
