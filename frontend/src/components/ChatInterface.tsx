import React, { useState, useRef, useEffect } from "react";
import { useStore } from "../hooks/useStore";
import { ChatMessage } from "./ChatMessage";
import { CommandApprovalModal } from "./CommandApprovalModal";
import { apiService } from "../services/api";
import { MessageRole } from "../types";
import { Send, Loader2, AlertCircle } from "lucide-react";

export const ChatInterface: React.FC = () => {
  const [input, setInput] = useState("");
  const [currentCommandId, setCurrentCommandId] = useState<string | null>(null);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const {
    messages,
    selectedProvider,
    isLoading,
    error,
    addMessage,
    setLoading,
    setError,
    addPendingCommand,
    removePendingCommand,
    pendingCommands,
  } = useStore();

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const handleSend = async () => {
    if (!input.trim() || isLoading) return;

    const userMessage = {
      role: MessageRole.USER,
      content: input,
      timestamp: new Date().toISOString(),
    };

    addMessage(userMessage);
    setInput("");
    setLoading(true);
    setError(null);

    try {
      const response = await apiService.chat({
        message: input,
        provider: selectedProvider,
      });

      // Add AI response
      addMessage({
        role: MessageRole.ASSISTANT,
        content: response.message,
        timestamp: new Date().toISOString(),
      });

      // Handle suggested commands
      if (response.suggested_commands.length > 0) {
        for (const cmd of response.suggested_commands) {
          const { request_id } = await apiService.requestCommand(cmd);
          addPendingCommand(request_id, cmd);
          setCurrentCommandId(request_id);
        }
      }
    } catch (err) {
      const errorMessage =
        err instanceof Error ? err.message : "An error occurred";
      setError(errorMessage);
      addMessage({
        role: MessageRole.ASSISTANT,
        content: `Error: ${errorMessage}`,
        timestamp: new Date().toISOString(),
      });
    } finally {
      setLoading(false);
    }
  };

  const handleApprove = async () => {
    if (!currentCommandId) return;

    setLoading(true);
    try {
      const response = await apiService.executeCommand(currentCommandId, true);

      let resultMessage = `Command executed:\n\`${
        pendingCommands.get(currentCommandId)?.command
      }\`\n\n`;

      if (response.status === "success") {
        resultMessage += "✓ Success\n";
        if (response.stdout) {
          resultMessage += `\nOutput:\n\`\`\`\n${response.stdout}\n\`\`\``;
        }
      } else {
        resultMessage += "✗ Failed\n";
        if (response.stderr) {
          resultMessage += `\nError:\n\`\`\`\n${response.stderr}\n\`\`\``;
        }
        if (response.error_message) {
          resultMessage += `\n${response.error_message}`;
        }
      }

      addMessage({
        role: MessageRole.ASSISTANT,
        content: resultMessage,
        timestamp: new Date().toISOString(),
      });

      removePendingCommand(currentCommandId);
      setCurrentCommandId(null);
    } catch (err) {
      const errorMessage =
        err instanceof Error ? err.message : "Failed to execute command";
      setError(errorMessage);
      addMessage({
        role: MessageRole.ASSISTANT,
        content: `Error executing command: ${errorMessage}`,
        timestamp: new Date().toISOString(),
      });
    } finally {
      setLoading(false);
    }
  };

  const handleDeny = async () => {
    if (!currentCommandId) return;

    try {
      await apiService.executeCommand(currentCommandId, false);
      removePendingCommand(currentCommandId);
      setCurrentCommandId(null);

      addMessage({
        role: MessageRole.ASSISTANT,
        content: "Command denied by user.",
        timestamp: new Date().toISOString(),
      });
    } catch (err) {
      console.error("Error denying command:", err);
    }
  };

  const currentCommand = currentCommandId
    ? pendingCommands.get(currentCommandId)
    : null;

  return (
    <div className="flex flex-col h-full bg-white">
      {/* Messages area */}
      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        {messages.length === 0 && (
          <div className="text-center text-gray-500 mt-8">
            <p className="text-lg font-medium mb-2">
              Welcome to Linux AI Troubleshooter
            </p>
            <p className="text-sm">
              Describe your Linux issue and I'll help you troubleshoot it.
            </p>
          </div>
        )}

        {messages.map((message, index) => (
          <ChatMessage key={index} message={message} />
        ))}

        {isLoading && (
          <div className="flex items-center gap-2 text-gray-600 p-4">
            <Loader2 className="w-5 h-5 animate-spin" />
            <span>Thinking...</span>
          </div>
        )}

        {error && (
          <div className="flex items-center gap-2 text-red-600 p-4 bg-red-50 rounded-lg">
            <AlertCircle className="w-5 h-5" />
            <span>{error}</span>
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>

      {/* Input area */}
      <div className="border-t border-gray-200 p-4">
        <div className="flex gap-2">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyPress={(e) => e.key === "Enter" && handleSend()}
            placeholder="Describe your issue..."
            className="flex-1 px-4 py-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            disabled={isLoading}
          />
          <button
            onClick={handleSend}
            disabled={isLoading || !input.trim()}
            className="px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:bg-gray-300 disabled:cursor-not-allowed transition-colors flex items-center gap-2"
          >
            <Send className="w-5 h-5" />
            Send
          </button>
        </div>
      </div>

      {/* Command approval modal */}
      {currentCommand && (
        <CommandApprovalModal
          command={currentCommand}
          onApprove={handleApprove}
          onDeny={handleDeny}
        />
      )}
    </div>
  );
};
