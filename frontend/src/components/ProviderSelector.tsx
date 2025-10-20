import React, { useEffect, useState } from "react";
import { useStore } from "../hooks/useStore";
import { AIProvider } from "../types";
import { apiService } from "../services/api";
import { Settings, Check } from "lucide-react";

export const ProviderSelector: React.FC = () => {
  const { selectedProvider, setProvider } = useStore();
  const [providers, setProviders] = useState<any[]>([]);
  const [showDropdown, setShowDropdown] = useState(false);

  useEffect(() => {
    loadProviders();
  }, []);

  const loadProviders = async () => {
    try {
      const data = await apiService.listProviders();
      setProviders(data);
    } catch (err) {
      console.error("Failed to load providers:", err);
    }
  };

  const providerNames = {
    [AIProvider.OPENAI]: "OpenAI",
    [AIProvider.ANTHROPIC]: "Anthropic Claude",
    [AIProvider.GOOGLE]: "Google Gemini",
    [AIProvider.OLLAMA]: "Ollama (Local)",
    [AIProvider.LM_STUDIO]: "LM Studio (Local)",
  };

  const handleSelect = (provider: AIProvider) => {
    setProvider(provider);
    setShowDropdown(false);
  };

  return (
    <div className="relative">
      <button
        onClick={() => setShowDropdown(!showDropdown)}
        className="flex items-center gap-2 px-4 py-2 bg-white border border-gray-300 rounded-lg hover:bg-gray-50 transition-colors"
      >
        <Settings className="w-4 h-4" />
        <span className="text-sm font-medium">
          {providerNames[selectedProvider]}
        </span>
      </button>

      {showDropdown && (
        <div className="absolute right-0 mt-2 w-64 bg-white border border-gray-200 rounded-lg shadow-lg z-10">
          <div className="p-2">
            <div className="text-xs text-gray-600 px-2 py-1 font-medium">
              Select AI Provider
            </div>
            {Object.entries(providerNames).map(([key, name]) => {
              const provider = providers.find((p) => p.name === key);
              const isAvailable = provider?.available ?? false;
              const isSelected = selectedProvider === key;

              return (
                <button
                  key={key}
                  onClick={() => isAvailable && handleSelect(key as AIProvider)}
                  disabled={!isAvailable}
                  className={`w-full flex items-center justify-between px-3 py-2 rounded text-sm transition-colors ${
                    isSelected
                      ? "bg-blue-50 text-blue-700"
                      : isAvailable
                      ? "hover:bg-gray-100 text-gray-700"
                      : "text-gray-400 cursor-not-allowed"
                  }`}
                >
                  <span>{name}</span>
                  <div className="flex items-center gap-2">
                    {!isAvailable && (
                      <span className="text-xs text-red-500">Unavailable</span>
                    )}
                    {isSelected && <Check className="w-4 h-4" />}
                  </div>
                </button>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
};
