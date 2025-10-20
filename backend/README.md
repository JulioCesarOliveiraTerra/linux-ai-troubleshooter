# Backend - Linux AI Troubleshooter

Backend em Python usando FastAPI para orquestração de IA e execução segura de comandos.

## Estrutura

```
backend/
├── ai_providers/          # Provedores de IA
│   ├── base.py           # Interface base
│   ├── openai_provider.py
│   ├── anthropic_provider.py
│   └── ollama_provider.py
├── command_executor/      # Executor de comandos
│   └── executor.py
├── diagnostics/           # Ferramentas de diagnóstico
│   └── system_info.py
├── api/                   # API FastAPI
│   └── main.py
├── config.py              # Configurações
└── pyproject.toml         # Dependências
```

## Instalação

```bash
poetry install
```

## Configuração

Copie `.env.example` para `.env` e configure:

```bash
cp .env.example .env
nano .env
```

## Executar

```bash
poetry run python -m backend.api.main
```

Ou em modo de desenvolvimento:

```bash
poetry run uvicorn backend.api.main:app --reload --host 127.0.0.1 --port 8765
```

## Testes

```bash
poetry run pytest
```

## Adicionar Novo Provedor

1. Crie arquivo em `ai_providers/novo_provider.py`
2. Herde de `BaseAIProvider`
3. Implemente métodos `chat()` e `is_available()`
4. Registre em `api/main.py`

Exemplo:

```python
from .base import BaseAIProvider

class NovoProvider(BaseAIProvider):
    async def chat(self, messages, system_prompt=None):
        # Implementação
        pass

    async def is_available(self):
        # Verificar disponibilidade
        return True
```
