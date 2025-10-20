# Estrutura do Projeto

Visão geral completa da arquitetura e organização do Linux AI Troubleshooter.

## Estrutura de Diretórios

```
linux-ai-troubleshooter/
│
├── backend/                          # Backend Python
│   ├── ai_providers/                 # Provedores de IA
│   │   ├── __init__.py
│   │   ├── base.py                   # Interface base para provedores
│   │   ├── openai_provider.py        # OpenAI GPT
│   │   ├── anthropic_provider.py     # Anthropic Claude
│   │   └── ollama_provider.py        # Ollama (local)
│   │
│   ├── command_executor/             # Executor de comandos
│   │   ├── __init__.py
│   │   └── executor.py               # Execução segura com logging
│   │
│   ├── diagnostics/                  # Ferramentas de diagnóstico
│   │   ├── __init__.py
│   │   └── system_info.py            # Info do sistema (CPU, RAM, disco)
│   │
│   ├── security/                     # Sistema de segurança (futuro)
│   │   └── (planejado)
│   │
│   ├── api/                          # API FastAPI
│   │   ├── __init__.py
│   │   └── main.py                   # Endpoints e servidor
│   │
│   ├── __init__.py
│   ├── config.py                     # Configurações e settings
│   ├── pyproject.toml                # Dependências Poetry
│   ├── .env.example                  # Template de configuração
│   └── README.md                     # Docs do backend
│
├── frontend/                         # Frontend React
│   ├── src/
│   │   ├── components/               # Componentes React
│   │   │   ├── ChatInterface.tsx     # Interface principal de chat
│   │   │   ├── ChatMessage.tsx       # Mensagem individual
│   │   │   ├── CommandApprovalModal.tsx  # Modal de aprovação
│   │   │   └── ProviderSelector.tsx  # Seletor de provedor IA
│   │   │
│   │   ├── services/                 # Serviços
│   │   │   └── api.ts                # Cliente da API backend
│   │   │
│   │   ├── hooks/                    # React hooks
│   │   │   └── useStore.ts           # Estado global (Zustand)
│   │   │
│   │   ├── types/                    # TypeScript types
│   │   │   └── index.ts              # Interfaces e enums
│   │   │
│   │   ├── App.tsx                   # Componente raiz
│   │   ├── App.css                   # Estilos globais
│   │   └── main.tsx                  # Entry point
│   │
│   ├── index.html                    # HTML template
│   ├── package.json                  # Dependências npm
│   ├── tsconfig.json                 # Config TypeScript
│   ├── vite.config.ts                # Config Vite
│   └── README.md                     # Docs do frontend
│
├── shared/                           # Código compartilhado
│   └── schemas/                      # Schemas Pydantic
│       ├── __init__.py
│       └── messages.py               # Modelos de dados
│
├── tests/                            # Testes
│   ├── backend/                      # Testes do backend
│   └── frontend/                     # Testes do frontend
│
├── start.sh                          # Script de inicialização
├── .gitignore                        # Git ignore
├── LICENSE                           # Licença MIT
├── README.md                         # Documentação principal
├── INSTALL.md                        # Guia de instalação
├── QUICKSTART.md                     # Guia rápido
├── CONTRIBUTING.md                   # Guia de contribuição
└── PROJECT_STRUCTURE.md              # Este arquivo
```

## Fluxo de Dados

```
┌─────────────────────────────────────────────────────────────────┐
│                          FRONTEND                               │
│  ┌─────────────┐    ┌──────────────┐    ┌──────────────────┐  │
│  │ ChatInterface│───▶│  useStore    │───▶│ ProviderSelector │  │
│  │     .tsx     │    │   (Zustand)  │    │      .tsx        │  │
│  └──────┬───────┘    └──────┬───────┘    └──────────────────┘  │
│         │                   │                                   │
│         │                   │                                   │
│         ▼                   ▼                                   │
│  ┌──────────────────────────────────────┐                      │
│  │         api.ts (API Service)         │                      │
│  │  - checkHealth()                     │                      │
│  │  - chat(request)                     │                      │
│  │  - executeCommand(id)                │                      │
│  └──────────────┬───────────────────────┘                      │
└─────────────────┼───────────────────────────────────────────────┘
                  │
                  │ HTTP (REST API)
                  │ Port 8765
                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                          BACKEND                                │
│  ┌──────────────────────────────────────────────────────┐      │
│  │              FastAPI (main.py)                       │      │
│  │  Routes:                                             │      │
│  │  - GET  /health                                      │      │
│  │  - GET  /system/info                                 │      │
│  │  - POST /chat                                        │      │
│  │  - POST /command/request                             │      │
│  │  - POST /command/execute/{id}                        │      │
│  └──────┬──────────────────────┬──────────────┬─────────┘      │
│         │                      │              │                │
│         ▼                      ▼              ▼                │
│  ┌─────────────┐    ┌──────────────────┐  ┌────────────┐     │
│  │ AI Providers│    │ CommandExecutor  │  │ Diagnostics│     │
│  │  - OpenAI   │    │  - request()     │  │ - sysinfo  │     │
│  │  - Claude   │    │  - execute()     │  │ - logs     │     │
│  │  - Ollama   │    │  - logging       │  └────────────┘     │
│  └─────────────┘    └──────────────────┘                      │
│         │                      │                               │
│         │                      │                               │
│         ▼                      ▼                               │
│  External APIs          System Commands                        │
│  (OpenAI, etc)         (bash, systemctl)                       │
└─────────────────────────────────────────────────────────────────┘
```

## Interação Usuário-Sistema

```
┌──────────┐
│  Usuário │
└────┬─────┘
     │ 1. Descreve problema
     ▼
┌─────────────────┐
│  ChatInterface  │
│   (Frontend)    │
└────┬────────────┘
     │ 2. POST /chat
     ▼
┌─────────────────┐
│  FastAPI        │
│   (Backend)     │
└────┬────────────┘
     │ 3. Envia para IA
     ▼
┌─────────────────┐
│  AI Provider    │
│ (OpenAI/Ollama) │
└────┬────────────┘
     │ 4. Resposta + comandos
     ▼
┌─────────────────┐
│  Backend        │
│  Cria requests  │
└────┬────────────┘
     │ 5. Retorna comandos
     ▼
┌─────────────────┐
│  Frontend       │
│  Mostra modal   │
└────┬────────────┘
     │ 6. Usuário aprova?
     ▼
    ┌───┐
    │Sim│───────────┐
    └───┘           │
                    ▼
           ┌─────────────────┐
           │ CommandExecutor │
           │  Executa comando│
           └────┬────────────┘
                │ 7. Resultado
                ▼
           ┌─────────────────┐
           │  Frontend       │
           │  Mostra output  │
           └─────────────────┘
```

## Componentes Principais

### Backend

#### 1. AI Providers (`backend/ai_providers/`)

**Responsabilidade**: Comunicação com APIs de IA

**Classes**:
- `BaseAIProvider`: Interface abstrata
- `OpenAIProvider`: Implementação OpenAI
- `AnthropicProvider`: Implementação Anthropic
- `OllamaProvider`: Implementação Ollama

**Métodos principais**:
```python
async def chat(messages, system_prompt) -> TroubleshootResponse
async def is_available() -> bool
```

#### 2. Command Executor (`backend/command_executor/`)

**Responsabilidade**: Execução segura de comandos do sistema

**Classe**: `CommandExecutor`

**Métodos principais**:
```python
async def request_command(request: CommandRequest) -> str
async def execute_command(request_id: str, approved: bool) -> CommandResponse
def _is_dangerous_command(command: str) -> bool
```

**Recursos**:
- Validação de comandos perigosos
- Timeout de execução
- Logging completo
- Gestão de aprovações

#### 3. Diagnostics (`backend/diagnostics/`)

**Responsabilidade**: Coleta de informações do sistema

**Funções**:
```python
async def get_system_info() -> SystemInfo
async def get_system_logs(lines: int) -> str
```

#### 4. API (`backend/api/main.py`)

**Responsabilidade**: Endpoints REST

**Principais endpoints**:
- `GET /health`: Health check
- `GET /system/info`: Informações do sistema
- `POST /chat`: Conversar com IA
- `POST /command/request`: Solicitar execução
- `POST /command/execute/{id}`: Executar comando

### Frontend

#### 1. ChatInterface (`frontend/src/components/ChatInterface.tsx`)

**Responsabilidade**: Interface principal de chat

**Estado gerenciado**:
- Mensagens da conversa
- Estado de loading
- Comandos pendentes

**Ações**:
- Enviar mensagem
- Aprovar/negar comandos
- Exibir resultados

#### 2. CommandApprovalModal

**Responsabilidade**: Modal de aprovação de comandos

**Mostra**:
- Comando completo
- Descrição
- Nível de impacto
- Requer sudo?
- É perigoso?

#### 3. useStore (Zustand)

**Responsabilidade**: Estado global

**Estado**:
```typescript
{
  messages: ChatMessage[]
  selectedProvider: AIProvider
  pendingCommands: Map<string, CommandRequest>
  isLoading: boolean
  error: string | null
}
```

#### 4. API Service

**Responsabilidade**: Cliente HTTP

**Métodos**:
```typescript
checkHealth(): Promise<boolean>
chat(request): Promise<TroubleshootResponse>
executeCommand(id, approved): Promise<CommandResponse>
```

## Segurança

### Níveis de Proteção

1. **Frontend**:
   - Validação de input
   - Confirmação visual de comandos
   - Avisos para operações perigosas

2. **Backend**:
   - Validação de comandos
   - Lista de comandos perigosos
   - Timeout de execução
   - Logging de auditoria
   - Sandbox (limitado por permissões do usuário)

3. **Sistema**:
   - Comandos executados com permissões do usuário
   - Sudo requer senha do sistema
   - Logs imutáveis

### Comandos Perigosos

Detectados automaticamente:
- `rm`, `dd`, `mkfs`
- `fdisk`, `parted`
- `systemctl stop/disable`
- `reboot`, `shutdown`

## Extensibilidade

### Adicionar Novo Provedor de IA

1. Criar `backend/ai_providers/novo_provider.py`
2. Herdar de `BaseAIProvider`
3. Implementar métodos abstratos
4. Registrar em `api/main.py`

### Adicionar Nova Feature de Diagnóstico

1. Criar função em `backend/diagnostics/`
2. Adicionar endpoint em `api/main.py`
3. Usar no prompt do sistema

### Adicionar Componente Frontend

1. Criar em `frontend/src/components/`
2. Usar tipos de `types/index.ts`
3. Integrar com `useStore` se necessário

## Dependências Principais

### Backend
- **FastAPI**: Framework web
- **Uvicorn**: ASGI server
- **Pydantic**: Validação de dados
- **OpenAI**: SDK OpenAI
- **Anthropic**: SDK Claude
- **httpx**: Cliente HTTP assíncrono
- **psutil**: Informações do sistema

### Frontend
- **React 18**: Framework UI
- **TypeScript**: Type safety
- **Vite**: Build tool
- **Zustand**: State management
- **Lucide React**: Ícones

## Performance

### Backend
- **Assíncrono**: Usa async/await para I/O
- **Concorrência**: Múltiplas requisições simultâneas
- **Timeout**: Previne comandos travados

### Frontend
- **Virtual DOM**: React otimizado
- **Code splitting**: Vite lazy loading
- **Estado eficiente**: Zustand sem re-renders desnecessários

## Logs

### Backend
```
~/.linux-ai-troubleshooter/logs/YYYY-MM-DD.log
```

Contém:
- Timestamp
- Comando executado
- Status
- Output (stdout/stderr)

### Temporários
```
/tmp/troubleshooter-backend.log
/tmp/troubleshooter-frontend.log
```

## Configuração

### Backend (`.env`)
```env
API_HOST=127.0.0.1
API_PORT=8765
OPENAI_API_KEY=...
ANTHROPIC_API_KEY=...
OLLAMA_BASE_URL=...
```

### Frontend
Configurações em `vite.config.ts` e `package.json`

## Roadmap Técnico

### Curto Prazo
- [ ] Testes unitários
- [ ] Testes de integração
- [ ] CI/CD
- [ ] Docker containers

### Médio Prazo
- [ ] PolicyKit integration
- [ ] Banco de dados para histórico
- [ ] WebSocket para streaming
- [ ] Desktop app com Tauri

### Longo Prazo
- [ ] Plugin system
- [ ] Multi-usuário
- [ ] Análise preditiva
- [ ] Machine learning local

---

Este documento é atualizado conforme o projeto evolui.
