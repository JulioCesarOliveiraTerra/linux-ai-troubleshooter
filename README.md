# Linux AI Troubleshooter

Uma aplicação desktop para Linux que usa Inteligência Artificial para diagnosticar e resolver problemas do sistema. Interface gráfica moderna com chat interativo e execução segura de comandos.

## Características

- 🤖 **Múltiplos Provedores de IA**: Suporte para OpenAI, Anthropic Claude, Google Gemini, Ollama (local) e LM Studio
- 💬 **Interface de Chat Intuitiva**: Converse com a IA sobre seus problemas do sistema
- 🔒 **Execução Segura**: Sistema de aprovação para comandos com diferentes níveis de impacto
- 🛡️ **Autenticação Sudo**: Interface dedicada para comandos que requerem privilégios elevados
- 📝 **Logging Completo**: Auditoria de todos os comandos executados
- ⚡ **Diagnóstico Inteligente**: A IA sugere comandos apropriados baseados no problema descrito

## Arquitetura

### Backend (Python)
- **FastAPI**: API REST para comunicação com o frontend
- **LangChain**: Orquestração de múltiplos provedores de IA
- **Executor Seguro**: Sandbox para execução de comandos do sistema
- **Sistema de Logs**: Auditoria completa de todas as operações

### Frontend (React + TypeScript)
- **Interface Desktop**: Aplicação nativa com Tauri (ou pode usar Electron)
- **Chat em Tempo Real**: Interface de conversa fluida
- **Aprovação de Comandos**: Modal interativo para revisar comandos antes da execução
- **Seletor de Provedores**: Escolha o provedor de IA de sua preferência

## Instalação

### Pré-requisitos

- Python 3.11+
- Node.js 18+
- Poetry (gerenciador de pacotes Python)

### Backend

```bash
cd backend

# Instalar dependências com Poetry
poetry install

# Criar arquivo de configuração
cp .env.example .env

# Editar .env e adicionar suas API keys
nano .env
```

### Frontend

```bash
cd frontend

# Instalar dependências
npm install
```

## Configuração

### Backend (.env)

Edite o arquivo `backend/.env` e configure suas API keys:

```env
# API Settings
API_HOST=127.0.0.1
API_PORT=8765

# AI Provider API Keys (configure os que você pretende usar)
OPENAI_API_KEY=sk-your-key-here
ANTHROPIC_API_KEY=sk-ant-your-key-here
GOOGLE_API_KEY=your-key-here

# Para modelos locais (não requer API key)
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama2

# Configurações de Segurança
COMMAND_TIMEOUT=300
ENABLE_COMMAND_LOGGING=true
REQUIRE_SUDO_CONFIRMATION=true
```

### Modelos Locais (Opcional)

Para usar modelos de IA locais:

**Ollama:**
```bash
# Instalar Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Baixar um modelo
ollama pull llama2
ollama pull mistral
```

**LM Studio:**
- Baixe e instale do site oficial: https://lmstudio.ai/
- Configure o servidor local na porta 1234

## Uso

### Iniciar o Backend

```bash
cd backend
poetry run python -m backend.api.main
```

O backend estará disponível em `http://127.0.0.1:8765`

### Iniciar o Frontend

#### Modo Desenvolvimento

```bash
cd frontend
npm run dev
```

#### Build para Produção

```bash
cd frontend
npm run build
```

## Como Usar

1. **Inicie o Backend**: Execute o servidor Python
2. **Abra o Frontend**: Inicie a interface gráfica
3. **Selecione o Provedor**: Escolha qual IA você quer usar (canto superior direito)
4. **Descreva o Problema**: Digite no chat qual problema você está enfrentando
5. **Revise os Comandos**: A IA irá sugerir comandos para resolver o problema
6. **Aprove ou Negue**: Revise cada comando antes de executar
7. **Veja os Resultados**: A saída do comando será exibida no chat

## Exemplos de Uso

### Exemplo 1: Verificar Espaço em Disco

**Você:** "Meu sistema está ficando sem espaço em disco"

**IA:** Sugere comandos como:
- `df -h` - Ver uso de disco
- `du -sh /* | sort -h` - Identificar diretórios grandes
- `journalctl --vacuum-time=7d` - Limpar logs antigos

### Exemplo 2: Problemas de Rede

**Você:** "Não consigo conectar à internet"

**IA:** Sugere diagnósticos:
- `ip addr show` - Ver interfaces de rede
- `ping -c 4 8.8.8.8` - Testar conectividade
- `systemctl status NetworkManager` - Verificar serviço de rede

### Exemplo 3: Serviço Não Inicia

**Você:** "O Apache não está iniciando"

**IA:** Sugere:
- `systemctl status apache2` - Ver status do serviço
- `journalctl -u apache2 -n 50` - Ver logs recentes
- `sudo apache2ctl configtest` - Testar configuração

## Segurança

### Níveis de Impacto

Cada comando é classificado com um nível de impacto:

- **Low**: Comandos de leitura apenas (ex: `ls`, `cat`, `ps`)
- **Medium**: Comandos que podem modificar arquivos do usuário
- **High**: Comandos que podem afetar o sistema (ex: `sudo rm`, `systemctl`)

### Comandos Perigosos

Os seguintes comandos sempre requerem confirmação explícita:
- `rm` (remoção de arquivos)
- `dd` (cópia bit a bit)
- `mkfs` (formatação)
- `fdisk`, `parted` (particionamento)
- `systemctl stop/disable` (parar serviços)
- `reboot`, `shutdown`, `poweroff` (reiniciar/desligar)

### Logging

Todos os comandos executados são registrados em:
```
~/.linux-ai-troubleshooter/logs/YYYY-MM-DD.log
```

Cada entrada inclui:
- Timestamp
- Comando executado
- Descrição
- Resultado (stdout/stderr)
- Status de execução

## Estrutura do Projeto

```
linux-ai-troubleshooter/
├── backend/
│   ├── ai_providers/          # Adaptadores para APIs de IA
│   │   ├── base.py           # Interface base
│   │   ├── openai_provider.py
│   │   ├── anthropic_provider.py
│   │   └── ollama_provider.py
│   ├── command_executor/      # Executor seguro de comandos
│   │   └── executor.py
│   ├── diagnostics/           # Ferramentas de diagnóstico
│   │   └── system_info.py
│   ├── api/                   # API FastAPI
│   │   └── main.py
│   ├── config.py              # Configurações
│   └── pyproject.toml         # Dependências Python
│
├── frontend/
│   ├── src/
│   │   ├── components/        # Componentes React
│   │   │   ├── ChatInterface.tsx
│   │   │   ├── ChatMessage.tsx
│   │   │   ├── CommandApprovalModal.tsx
│   │   │   └── ProviderSelector.tsx
│   │   ├── services/          # Serviços de API
│   │   │   └── api.ts
│   │   ├── hooks/             # React hooks
│   │   │   └── useStore.ts
│   │   ├── types/             # TypeScript types
│   │   │   └── index.ts
│   │   ├── App.tsx
│   │   └── main.tsx
│   └── package.json
│
└── shared/
    └── schemas/               # Schemas compartilhados
        └── messages.py
```

## Endpoints da API

### GET /health
Verifica o status do backend

### GET /system/info
Retorna informações do sistema

### GET /system/logs
Retorna logs recentes do sistema

### GET /providers
Lista provedores de IA disponíveis

### POST /chat
Envia uma mensagem para a IA

### POST /command/request
Solicita execução de um comando

### POST /command/execute/{request_id}
Executa um comando previamente solicitado

## Desenvolvimento

### Adicionar Novo Provedor de IA

1. Crie um novo arquivo em `backend/ai_providers/`
2. Herde de `BaseAIProvider`
3. Implemente os métodos `chat()` e `is_available()`
4. Registre no `backend/api/main.py`

### Adicionar Novos Diagnósticos

1. Adicione funções em `backend/diagnostics/`
2. Crie endpoints na API se necessário
3. Use nos prompts do sistema para melhorar as respostas

## Solução de Problemas

### Backend não inicia
- Verifique se a porta 8765 está disponível
- Confirme que todas as dependências estão instaladas: `poetry install`
- Veja os logs para erros específicos

### Provedor de IA não disponível
- Verifique se a API key está correta no `.env`
- Para Ollama, certifique-se que o serviço está rodando: `ollama serve`
- Teste a conectividade com o provedor

### Comandos não executam
- Verifique os logs em `~/.linux-ai-troubleshooter/logs/`
- Confirme que você aprovou o comando na modal
- Verifique as permissões necessárias

## Roadmap

- [ ] Suporte a Google Gemini
- [ ] Integração com PolicyKit para elevação segura de privilégios
- [ ] Histórico persistente de conversas
- [ ] Export de sessões de troubleshooting
- [ ] Sugestões proativas baseadas em logs do sistema
- [ ] Modo especialista (menos confirmações)
- [ ] Temas customizáveis
- [ ] Internacionalização (i18n)

## Contribuindo

Contribuições são bem-vindas! Por favor:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## Licença

Este projeto está licenciado sob a MIT License.

## Avisos Importantes

⚠️ **ATENÇÃO**: Esta aplicação executa comandos no seu sistema. Sempre revise cuidadosamente cada comando antes de aprovar.

⚠️ **LOGS**: Todos os comandos são registrados para auditoria. Os logs podem conter informações sensíveis.

⚠️ **API KEYS**: Nunca compartilhe suas API keys. Mantenha o arquivo `.env` privado.

## Suporte

Para reportar bugs ou solicitar features, abra uma issue no repositório.

---

Desenvolvido com ❤️ para a comunidade Linux
