# Guia de Instalação - Linux AI Troubleshooter

## Pré-requisitos

### Sistema Operacional
- Linux (testado em Ubuntu 22.04+, Arch Linux, Fedora)
- Kernel 5.0+

### Software Necessário

1. **Python 3.11 ou superior**
```bash
# Ubuntu/Debian
sudo apt install python3.11 python3.11-venv python3-pip

# Arch Linux
sudo pacman -S python

# Fedora
sudo dnf install python3.11
```

2. **Poetry** (Gerenciador de pacotes Python)
```bash
curl -sSL https://install.python-poetry.org | python3 -
```

Adicione ao PATH (adicione ao ~/.bashrc ou ~/.zshrc):
```bash
export PATH="$HOME/.local/bin:$PATH"
```

3. **Node.js 18+** e **npm**
```bash
# Ubuntu/Debian (usando NodeSource)
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt install -y nodejs

# Arch Linux
sudo pacman -S nodejs npm

# Fedora
sudo dnf install nodejs npm
```

4. **Git**
```bash
# Ubuntu/Debian
sudo apt install git

# Arch Linux
sudo pacman -S git

# Fedora
sudo dnf install git
```

## Instalação Passo a Passo

### 1. Clonar o Repositório

```bash
cd ~/repos
git clone https://github.com/seu-usuario/linux-ai-troubleshooter.git
cd linux-ai-troubleshooter
```

### 2. Configurar o Backend

```bash
cd backend

# Instalar dependências
poetry install

# Criar arquivo de configuração
cp .env.example .env

# Editar configurações
nano .env  # ou use seu editor preferido
```

**Configuração do .env:**

```env
# API Settings
API_HOST=127.0.0.1
API_PORT=8765
DEBUG=false

# Configure pelo menos um provedor de IA:

# OpenAI (requer conta e API key)
OPENAI_API_KEY=sk-seu-key-aqui

# OU Anthropic Claude (requer conta e API key)
ANTHROPIC_API_KEY=sk-ant-seu-key-aqui

# OU use um modelo local (sem API key necessária)
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama2
```

### 3. Configurar o Frontend

```bash
cd ../frontend

# Instalar dependências
npm install
```

### 4. (Opcional) Instalar Ollama para IA Local

Se você quer usar IA sem depender de APIs pagas:

```bash
# Instalar Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Iniciar o serviço
ollama serve &

# Baixar um modelo (escolha um)
ollama pull llama2        # ~4GB - Modelo geral
ollama pull mistral       # ~4GB - Melhor para código
ollama pull codellama     # ~4GB - Especializado em código
ollama pull llama3        # ~4GB - Versão mais recente
```

Modelos recomendados por uso de memória:
- **8GB RAM**: llama2, mistral (7B)
- **16GB+ RAM**: llama3, codellama (13B)
- **32GB+ RAM**: Qualquer modelo (70B+)

## Obter API Keys (Opcional)

### OpenAI
1. Crie uma conta em https://platform.openai.com/
2. Vá para https://platform.openai.com/api-keys
3. Clique em "Create new secret key"
4. Copie a key e adicione no `.env`

**Custo aproximado**: $0.01-0.03 por interação

### Anthropic Claude
1. Crie uma conta em https://console.anthropic.com/
2. Vá para https://console.anthropic.com/settings/keys
3. Clique em "Create Key"
4. Copie a key e adicione no `.env`

**Custo aproximado**: $0.015-0.075 por interação

### Google Gemini (em breve)
1. Acesse https://makersuite.google.com/app/apikey
2. Crie uma API key
3. Adicione no `.env`

## Iniciar a Aplicação

### Terminal 1 - Backend
```bash
cd ~/repos/linux-ai-troubleshooter/backend
poetry run python -m backend.api.main
```

Você deve ver:
```
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8765
```

### Terminal 2 - Frontend
```bash
cd ~/repos/linux-ai-troubleshooter/frontend
npm run dev
```

Você deve ver:
```
  VITE v5.x.x  ready in xxx ms

  ➜  Local:   http://localhost:1420/
  ➜  press h to show help
```

### Acessar a Aplicação

Abra seu navegador em: **http://localhost:1420**

## Verificar Instalação

### 1. Testar Backend

```bash
curl http://127.0.0.1:8765/health
```

Resposta esperada: `{"status":"healthy"}`

### 2. Testar Provedores

```bash
curl http://127.0.0.1:8765/providers
```

Deve listar os provedores configurados e seu status.

### 3. Testar Frontend

Acesse http://localhost:1420 e você deve ver a interface do chat.

## Scripts de Inicialização (Opcional)

Crie um script para iniciar tudo de uma vez:

```bash
nano ~/start-troubleshooter.sh
```

Adicione:
```bash
#!/bin/bash

# Cores para output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}Iniciando Linux AI Troubleshooter...${NC}"

# Iniciar Ollama (se instalado)
if command -v ollama &> /dev/null; then
    echo -e "${GREEN}Iniciando Ollama...${NC}"
    ollama serve &
    sleep 2
fi

# Iniciar Backend
echo -e "${GREEN}Iniciando Backend...${NC}"
cd ~/repos/linux-ai-troubleshooter/backend
poetry run python -m backend.api.main &
BACKEND_PID=$!
sleep 3

# Iniciar Frontend
echo -e "${GREEN}Iniciando Frontend...${NC}"
cd ~/repos/linux-ai-troubleshooter/frontend
npm run dev &
FRONTEND_PID=$!

echo -e "${BLUE}Aplicação iniciada!${NC}"
echo -e "Backend PID: $BACKEND_PID"
echo -e "Frontend PID: $FRONTEND_PID"
echo -e "Acesse: ${GREEN}http://localhost:1420${NC}"
echo -e ""
echo -e "Para parar: kill $BACKEND_PID $FRONTEND_PID"
```

Tornar executável:
```bash
chmod +x ~/start-troubleshooter.sh
```

Usar:
```bash
~/start-troubleshooter.sh
```

## Solução de Problemas

### Erro: "poetry: command not found"
```bash
# Reinstalar Poetry
curl -sSL https://install.python-poetry.org | python3 -

# Adicionar ao PATH
export PATH="$HOME/.local/bin:$PATH"

# Verificar
poetry --version
```

### Erro: "Port 8765 already in use"
```bash
# Encontrar processo usando a porta
sudo lsof -i :8765

# Matar processo
kill -9 <PID>

# Ou mudar a porta no .env
API_PORT=8766
```

### Erro: "Failed to connect to backend"
```bash
# Verificar se o backend está rodando
curl http://127.0.0.1:8765/health

# Verificar logs do backend
cd backend
poetry run python -m backend.api.main

# Procurar por erros
```

### Erro: Ollama não conecta
```bash
# Verificar se está rodando
ps aux | grep ollama

# Iniciar manualmente
ollama serve

# Testar
curl http://localhost:11434/api/tags
```

### Erro: "Provider not available"
1. Verifique se a API key está correta no `.env`
2. Para Ollama, certifique-se que o modelo está baixado:
   ```bash
   ollama list
   ollama pull llama2  # se não estiver na lista
   ```

### Frontend não carrega
```bash
# Limpar cache e reinstalar
cd frontend
rm -rf node_modules package-lock.json
npm install

# Tentar novamente
npm run dev
```

## Próximos Passos

1. Leia o [README.md](README.md) para aprender a usar
2. Teste com problemas simples primeiro
3. Configure seu provedor de IA preferido
4. Revise os logs em `~/.linux-ai-troubleshooter/logs/`

## Suporte

Se encontrar problemas:
1. Verifique os logs do backend e frontend
2. Consulte a documentação
3. Abra uma issue no GitHub

---

**Dica**: Comece usando Ollama localmente para testar sem custo, depois migre para OpenAI/Claude se quiser respostas mais sofisticadas.
