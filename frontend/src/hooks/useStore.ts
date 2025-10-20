// Global state management using Zustand

import { create } from "zustand";
import { ChatMessage, AIProvider, CommandRequest } from "../types";

interface AppState {
  messages: ChatMessage[];
  selectedProvider: AIProvider;
  pendingCommands: Map<string, CommandRequest>;
  isLoading: boolean;
  error: string | null;

  addMessage: (message: ChatMessage) => void;
  setProvider: (provider: AIProvider) => void;
  addPendingCommand: (id: string, command: CommandRequest) => void;
  removePendingCommand: (id: string) => void;
  setLoading: (loading: boolean) => void;
  setError: (error: string | null) => void;
  clearMessages: () => void;
}

export const useStore = create<AppState>((set) => ({
  messages: [],
  selectedProvider: AIProvider.OPENAI,
  pendingCommands: new Map(),
  isLoading: false,
  error: null,

  addMessage: (message) =>
    set((state) => ({
      messages: [...state.messages, message],
    })),

  setProvider: (provider) =>
    set({
      selectedProvider: provider,
    }),

  addPendingCommand: (id, command) =>
    set((state) => {
      const newMap = new Map(state.pendingCommands);
      newMap.set(id, command);
      return { pendingCommands: newMap };
    }),

  removePendingCommand: (id) =>
    set((state) => {
      const newMap = new Map(state.pendingCommands);
      newMap.delete(id);
      return { pendingCommands: newMap };
    }),

  setLoading: (loading) =>
    set({
      isLoading: loading,
    }),

  setError: (error) =>
    set({
      error,
    }),

  clearMessages: () =>
    set({
      messages: [],
    }),
}));
