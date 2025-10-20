# Contribuindo para Linux AI Troubleshooter

Obrigado por considerar contribuir! Este projeto é mantido pela comunidade e toda ajuda é bem-vinda.

## Como Contribuir

### Reportar Bugs

Se você encontrar um bug:

1. Verifique se já não existe uma issue sobre isso
2. Crie uma nova issue com:
   - Descrição clara do problema
   - Passos para reproduzir
   - Comportamento esperado vs atual
   - Logs relevantes
   - Versão do sistema operacional
   - Versão do Python e Node.js

### Sugerir Features

Para sugerir uma nova funcionalidade:

1. Abra uma issue descrevendo:
   - O problema que a feature resolveria
   - Como você imagina que funcionaria
   - Exemplos de uso
2. Aguarde feedback antes de começar a implementar

### Pull Requests

#### Processo

1. **Fork** o repositório
2. **Clone** seu fork
3. **Crie uma branch** para sua feature:
   ```bash
   git checkout -b feature/minha-feature
   ```
4. **Faça suas mudanças**
5. **Teste** suas mudanças
6. **Commit** com mensagens claras
7. **Push** para seu fork
8. **Abra um Pull Request**

#### Padrões de Código

**Python (Backend):**
- Use Black para formatação: `poetry run black .`
- Use Ruff para linting: `poetry run ruff check .`
- Type hints obrigatórios
- Docstrings para classes e funções públicas

**TypeScript (Frontend):**
- Use o formatter do projeto
- Tipos explícitos sempre que possível
- Componentes funcionais com React.FC
- Props interface para cada componente

#### Mensagens de Commit

Use mensagens descritivas no formato:

```
tipo: descrição curta

Descrição mais detalhada se necessário
```

Tipos:
- `feat`: Nova funcionalidade
- `fix`: Correção de bug
- `docs`: Mudanças na documentação
- `style`: Formatação, espaços em branco
- `refactor`: Refatoração sem mudança de funcionalidade
- `test`: Adicionar ou modificar testes
- `chore`: Tarefas de manutenção

Exemplos:
```
feat: adiciona suporte ao Google Gemini

Implementa provider para Google Gemini API com fallback
e tratamento de erros.
```

```
fix: corrige validação de comandos sudo

Comandos com sudo no meio não eram detectados corretamente.
Agora usa regex para detectar sudo em qualquer posição.
```

### Áreas para Contribuir

#### Backend

- **Novos Provedores de IA**
  - Arquivo: `backend/ai_providers/`
  - Herde de `BaseAIProvider`
  - Implemente `chat()` e `is_available()`

- **Melhorias no Executor**
  - Arquivo: `backend/command_executor/executor.py`
  - Sandbox mais robusto
  - Detecção melhor de comandos perigosos

- **Diagnósticos**
  - Arquivo: `backend/diagnostics/`
  - Novas ferramentas de diagnóstico
  - Análise de logs do sistema

#### Frontend

- **Novos Componentes**
  - Arquivo: `frontend/src/components/`
  - Histórico de comandos
  - Visualização de logs
  - Configurações avançadas

- **UX Melhorias**
  - Temas (dark/light)
  - Atalhos de teclado
  - Responsividade

- **Features**
  - Export de conversas
  - Favoritos
  - Templates de problemas comuns

#### Documentação

- Melhorias no README
- Tutoriais
- Exemplos de uso
- Tradução para outras línguas

## Estrutura do Projeto

### Backend (Python)

```
backend/
├── ai_providers/          # Provedores de IA
├── command_executor/      # Execução de comandos
├── diagnostics/           # Ferramentas de diagnóstico
├── api/                   # FastAPI endpoints
└── config.py              # Configurações
```

### Frontend (React)

```
frontend/src/
├── components/            # Componentes React
├── services/              # Services (API, etc)
├── hooks/                 # Custom hooks
└── types/                 # TypeScript types
```

## Testando

### Backend

```bash
cd backend
poetry run pytest
poetry run black --check .
poetry run ruff check .
poetry run mypy .
```

### Frontend

```bash
cd frontend
npm run build  # Verificar se compila
npm run lint   # Se configurado
```

### Teste Manual

1. Inicie backend e frontend
2. Teste a funcionalidade que você modificou
3. Teste casos extremos
4. Verifique logs de erro

## Checklist para Pull Request

Antes de submeter, verifique:

- [ ] Código está formatado (Black para Python)
- [ ] Não há erros de linting
- [ ] Type hints adicionados (Python)
- [ ] Tipos explícitos (TypeScript)
- [ ] Documentação atualizada se necessário
- [ ] README atualizado se adicionar feature visível
- [ ] Testei localmente
- [ ] Commit messages seguem o padrão
- [ ] PR tem descrição clara

## Código de Conduta

### Nosso Compromisso

Nós, como membros, contribuidores e administradores, nos comprometemos a fazer da participação em nossa comunidade uma experiência livre de assédio para todos.

### Nossos Padrões

Exemplos de comportamento que contribuem para um ambiente positivo:

- Usar linguagem acolhedora e inclusiva
- Respeitar diferentes pontos de vista e experiências
- Aceitar críticas construtivas graciosamente
- Focar no que é melhor para a comunidade
- Mostrar empatia com outros membros

Exemplos de comportamento inaceitável:

- Uso de linguagem ou imagens sexualizadas
- Trolling, insultos ou comentários depreciativos
- Assédio público ou privado
- Publicar informações privadas de outros sem permissão
- Outras condutas que poderiam ser consideradas inapropriadas

## Precisa de Ajuda?

- **Issues**: Para bugs e sugestões
- **Discussions**: Para perguntas gerais
- **Discord**: [Link se houver]

## Reconhecimento

Contribuidores serão adicionados ao README. Contribuições significativas podem ganhar status de maintainer.

## Licença

Ao contribuir, você concorda que suas contribuições serão licenciadas sob a MIT License.

---

**Obrigado por contribuir!** 🎉
