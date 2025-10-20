# Quick Start Guide

Guia rápido para começar a usar o Linux AI Troubleshooter em 5 minutos.

## Instalação Rápida

### 1. Pré-requisitos

```bash
# Verificar se você tem tudo instalado
python3 --version  # Precisa 3.11+
poetry --version
node --version     # Precisa 18+
npm --version
```

Se faltar algo, veja [INSTALL.md](INSTALL.md) para instruções completas.

### 2. Clone e Configure

```bash
cd ~/repos
git clone <url-do-repo>
cd linux-ai-troubleshooter

# Backend
cd backend
poetry install
cp .env.example .env

# Frontend
cd ../frontend
npm install
```

### 3. Configure um Provedor de IA

**Opção A: Ollama (Local, Grátis, Offline)**

```bash
# Instalar
curl -fsSL https://ollama.com/install.sh | sh

# Baixar modelo (escolha um)
ollama pull llama2    # Recomendado para começar
```

**Opção B: OpenAI (Pago, Melhor qualidade)**

```bash
# Editar backend/.env
nano backend/.env

# Adicionar:
OPENAI_API_KEY=sk-sua-key-aqui
```

Obtenha uma key em: https://platform.openai.com/api-keys

### 4. Iniciar

Use o script automático:

```bash
./start.sh
```

Ou manualmente em dois terminais:

**Terminal 1:**
```bash
cd backend
poetry run python -m backend.api.main
```

**Terminal 2:**
```bash
cd frontend
npm run dev
```

### 5. Usar

1. Abra http://localhost:1420
2. Se necessário, selecione o provedor de IA (canto superior direito)
3. Digite seu problema no chat
4. Revise e aprove os comandos sugeridos

## Exemplos de Uso

### Exemplo 1: Disco Cheio

**Você digita:**
> "Meu disco está ficando sem espaço, ajude-me a encontrar o que está ocupando"

**IA responde:**
> "Vou te ajudar a identificar o que está ocupando espaço. Vou sugerir alguns comandos..."

**Comandos sugeridos:**
- `df -h` - Ver uso geral de disco
- `du -sh /home/* | sort -h | tail -10` - Top 10 maiores diretórios

**Você aprova** e vê os resultados no chat.

### Exemplo 2: Serviço com Problema

**Você digita:**
> "O nginx não está respondendo"

**IA responde:**
> "Vou verificar o status do nginx e seus logs..."

**Comandos sugeridos:**
- `systemctl status nginx` - Ver status
- `journalctl -u nginx -n 50` - Ver logs recentes
- `sudo nginx -t` - Testar configuração

### Exemplo 3: Rede Lenta

**Você digita:**
> "Internet está muito lenta"

**IA responde:**
> "Vamos fazer alguns testes de rede..."

**Comandos sugeridos:**
- `ping -c 10 8.8.8.8` - Testar conectividade
- `speedtest-cli` - Testar velocidade
- `netstat -tuln` - Ver conexões ativas

## Dicas

### ✅ Boas Práticas

1. **Seja específico**: Quanto mais detalhes você der, melhores serão as sugestões
2. **Revise comandos**: Sempre leia o que cada comando faz antes de aprovar
3. **Comece simples**: Teste com problemas simples primeiro
4. **Use Ollama para treinar**: É grátis e offline, ótimo para aprender

### ⚠️ Avisos

1. **Comandos perigosos**: Sempre têm um aviso vermelho, revise com cuidado
2. **Sudo**: Comandos com sudo requerem sua senha do sistema
3. **Logs**: Tudo é registrado em `~/.linux-ai-troubleshooter/logs/`

### 🎯 Quando Usar

**Use para:**
- Diagnosticar problemas
- Encontrar arquivos grandes
- Ver status de serviços
- Analisar logs
- Testar conectividade
- Verificar uso de recursos

**Não use para:**
- Operações críticas sem backup
- Sistemas de produção (ainda em beta)
- Modificações que você não entende

## Atalhos Úteis

### Ver Logs da Aplicação

```bash
# Backend
tail -f /tmp/troubleshooter-backend.log

# Frontend
tail -f /tmp/troubleshooter-frontend.log

# Logs de comandos executados
tail -f ~/.linux-ai-troubleshooter/logs/$(date +%Y-%m-%d).log
```

### Parar a Aplicação

Se iniciou com `./start.sh`:
- Pressione `Ctrl+C`

Se iniciou manualmente:
```bash
# Encontrar processos
ps aux | grep -E "(uvicorn|vite)"

# Matar
kill <PID>
```

### Resetar Configuração

```bash
# Limpar e reconfigurar
rm backend/.env
cp backend/.env.example backend/.env
nano backend/.env
```

## Próximos Passos

1. ✅ Completou o Quick Start? Leia o [README.md](README.md) completo
2. 🎓 Quer entender melhor? Veja [INSTALL.md](INSTALL.md)
3. 🐛 Problemas? Confira "Solução de Problemas" no INSTALL.md
4. 💡 Quer contribuir? Veja as issues no GitHub

## Suporte

- **Documentação**: [README.md](README.md)
- **Instalação detalhada**: [INSTALL.md](INSTALL.md)
- **Issues**: GitHub Issues
- **Logs**: `~/.linux-ai-troubleshooter/logs/`

---

**Dica Pro**: Configure um alias para iniciar rapidamente:

```bash
echo "alias troubleshoot='~/repos/linux-ai-troubleshooter/start.sh'" >> ~/.bashrc
source ~/.bashrc

# Agora use:
troubleshoot
```
