import React from "react";
import { ChatMessage as ChatMessageType, MessageRole } from "../types";
import { User, Bot } from "lucide-react";

interface Props {
  message: ChatMessageType;
}

export const ChatMessage: React.FC<Props> = ({ message }) => {
  const isUser = message.role === MessageRole.USER;

  return (
    <div
      className={`flex gap-3 p-4 ${
        isUser ? "bg-blue-50" : "bg-gray-50"
      } rounded-lg`}
    >
      <div className="flex-shrink-0">
        {isUser ? (
          <User className="w-6 h-6 text-blue-600" />
        ) : (
          <Bot className="w-6 h-6 text-green-600" />
        )}
      </div>
      <div className="flex-1 min-w-0">
        <div className="text-sm font-medium text-gray-900 mb-1">
          {isUser ? "You" : "AI Assistant"}
        </div>
        <div className="text-sm text-gray-700 whitespace-pre-wrap break-words">
          {message.content}
        </div>
        <div className="text-xs text-gray-500 mt-2">
          {new Date(message.timestamp).toLocaleTimeString()}
        </div>
      </div>
    </div>
  );
};
