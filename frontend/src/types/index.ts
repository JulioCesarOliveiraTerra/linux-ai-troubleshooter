// Shared types matching the backend schemas

export enum MessageRole {
  USER = "user",
  ASSISTANT = "assistant",
  SYSTEM = "system",
}

export enum AIProvider {
  OPENAI = "openai",
  ANTHROPIC = "anthropic",
  GOOGLE = "google",
  OLLAMA = "ollama",
  LM_STUDIO = "lm_studio",
}

export enum CommandStatus {
  PENDING = "pending",
  APPROVED = "approved",
  DENIED = "denied",
  EXECUTING = "executing",
  SUCCESS = "success",
  FAILED = "failed",
}

export interface ChatMessage {
  role: MessageRole;
  content: string;
  timestamp: string;
  metadata?: Record<string, any>;
}

export interface CommandRequest {
  command: string;
  description: string;
  requires_sudo: boolean;
  is_dangerous: boolean;
  estimated_impact: "low" | "medium" | "high";
}

export interface CommandResponse {
  request_id: string;
  status: CommandStatus;
  stdout?: string;
  stderr?: string;
  exit_code?: number;
  execution_time?: number;
  error_message?: string;
}

export interface TroubleshootRequest {
  message: string;
  provider: AIProvider;
  context?: Record<string, any>;
}

export interface TroubleshootResponse {
  message: string;
  suggested_commands: CommandRequest[];
  reasoning?: string;
  requires_user_input: boolean;
}

export interface SystemInfo {
  os_name: string;
  os_version: string;
  kernel_version: string;
  hostname: string;
  cpu_count: number;
  memory_total: number;
  memory_available: number;
  disk_usage: Record<string, any>;
}

export interface ProviderConfig {
  provider: AIProvider;
  api_key?: string;
  base_url?: string;
  model?: string;
  enabled: boolean;
}
