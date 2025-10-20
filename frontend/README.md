# Frontend - Linux AI Troubleshooter

Interface gráfica em React + TypeScript para o troubleshooter.

## Estrutura

```
frontend/src/
├── components/            # Componentes React
│   ├── ChatInterface.tsx
│   ├── ChatMessage.tsx
│   ├── CommandApprovalModal.tsx
│   └── ProviderSelector.tsx
├── services/              # Serviços
│   └── api.ts            # Cliente API
├── hooks/                 # React hooks
│   └── useStore.ts       # Estado global
├── types/                 # TypeScript types
│   └── index.ts
├── App.tsx
└── main.tsx
```

## Tecnologias

- **React 18**: Framework UI
- **TypeScript**: Type safety
- **Vite**: Build tool
- **Zustand**: State management
- **Lucide React**: Ícones

## Instalação

```bash
npm install
```

## Desenvolvimento

```bash
npm run dev
```

Acesse: http://localhost:1420

## Build

```bash
npm run build
```

## Estrutura de Estado (Zustand)

```typescript
interface AppState {
  messages: ChatMessage[]
  selectedProvider: AIProvider
  pendingCommands: Map<string, CommandRequest>
  isLoading: boolean
  error: string | null

  // Actions
  addMessage: (message: ChatMessage) => void
  setProvider: (provider: AIProvider) => void
  // ...
}
```

## Adicionar Novo Componente

1. Crie arquivo em `src/components/`
2. Use TypeScript para tipagem
3. Exporte o componente
4. Importe no `App.tsx` ou outro componente

Exemplo:

```typescript
import React from 'react'

interface Props {
  title: string
  onAction: () => void
}

export const MeuComponente: React.FC<Props> = ({ title, onAction }) => {
  return (
    <div>
      <h2>{title}</h2>
      <button onClick={onAction}>Ação</button>
    </div>
  )
}
```

## Estilização

O projeto usa Tailwind CSS inline para estilização. Classes são aplicadas diretamente nos elementos:

```typescript
<div className="flex items-center gap-2 p-4 bg-blue-50 rounded-lg">
  <span className="text-sm font-medium text-gray-900">Conteúdo</span>
</div>
```

## API Service

O serviço de API (`services/api.ts`) centraliza todas as chamadas ao backend:

```typescript
import { apiService } from './services/api'

// Usar
const response = await apiService.chat({
  message: "Meu problema",
  provider: AIProvider.OPENAI
})
```
