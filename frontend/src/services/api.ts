// API service for communicating with the backend

import {
  TroubleshootRequest,
  TroubleshootResponse,
  CommandRequest,
  CommandResponse,
  SystemInfo,
} from "../types";

const API_BASE_URL = "http://127.0.0.1:8765";

export class ApiService {
  private baseUrl: string;

  constructor(baseUrl: string = API_BASE_URL) {
    this.baseUrl = baseUrl;
  }

  async checkHealth(): Promise<boolean> {
    try {
      const response = await fetch(`${this.baseUrl}/health`);
      return response.ok;
    } catch {
      return false;
    }
  }

  async getSystemInfo(): Promise<SystemInfo> {
    const response = await fetch(`${this.baseUrl}/system/info`);
    if (!response.ok) {
      throw new Error("Failed to fetch system info");
    }
    return response.json();
  }

  async getSystemLogs(lines: number = 50): Promise<string> {
    const response = await fetch(`${this.baseUrl}/system/logs?lines=${lines}`);
    if (!response.ok) {
      throw new Error("Failed to fetch system logs");
    }
    const data = await response.json();
    return data.logs;
  }

  async listProviders(): Promise<any[]> {
    const response = await fetch(`${this.baseUrl}/providers`);
    if (!response.ok) {
      throw new Error("Failed to fetch providers");
    }
    const data = await response.json();
    return data.providers;
  }

  async chat(request: TroubleshootRequest): Promise<TroubleshootResponse> {
    const response = await fetch(`${this.baseUrl}/chat`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(request),
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || "Failed to chat with AI");
    }

    return response.json();
  }

  async requestCommand(command: CommandRequest): Promise<{ request_id: string }> {
    const response = await fetch(`${this.baseUrl}/command/request`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(command),
    });

    if (!response.ok) {
      throw new Error("Failed to request command");
    }

    return response.json();
  }

  async executeCommand(
    requestId: string,
    approved: boolean
  ): Promise<CommandResponse> {
    const response = await fetch(
      `${this.baseUrl}/command/execute/${requestId}?approved=${approved}`,
      {
        method: "POST",
      }
    );

    if (!response.ok) {
      throw new Error("Failed to execute command");
    }

    return response.json();
  }

  async getCommand(requestId: string): Promise<CommandRequest> {
    const response = await fetch(`${this.baseUrl}/command/${requestId}`);

    if (!response.ok) {
      throw new Error("Failed to get command");
    }

    return response.json();
  }

  async cancelCommand(requestId: string): Promise<void> {
    const response = await fetch(`${this.baseUrl}/command/${requestId}`, {
      method: "DELETE",
    });

    if (!response.ok) {
      throw new Error("Failed to cancel command");
    }
  }
}

export const apiService = new ApiService();
