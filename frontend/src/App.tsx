import React, { useEffect, useState } from "react";
import { ChatInterface } from "./components/ChatInterface";
import { ProviderSelector } from "./components/ProviderSelector";
import { apiService } from "./services/api";
import { Terminal, AlertCircle } from "lucide-react";

function App() {
  const [backendStatus, setBackendStatus] = useState<
    "checking" | "online" | "offline"
  >("checking");

  useEffect(() => {
    checkBackend();
    const interval = setInterval(checkBackend, 10000);
    return () => clearInterval(interval);
  }, []);

  const checkBackend = async () => {
    const isHealthy = await apiService.checkHealth();
    setBackendStatus(isHealthy ? "online" : "offline");
  };

  return (
    <div className="h-screen flex flex-col bg-gray-50">
      {/* Header */}
      <header className="bg-gradient-to-r from-blue-600 to-blue-700 text-white shadow-lg">
        <div className="px-6 py-4 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <Terminal className="w-8 h-8" />
            <div>
              <h1 className="text-xl font-bold">Linux AI Troubleshooter</h1>
              <p className="text-sm text-blue-100">
                AI-powered system diagnostics and fixes
              </p>
            </div>
          </div>

          <div className="flex items-center gap-4">
            {/* Backend status */}
            <div className="flex items-center gap-2 text-sm">
              <div
                className={`w-2 h-2 rounded-full ${
                  backendStatus === "online"
                    ? "bg-green-400"
                    : backendStatus === "offline"
                    ? "bg-red-400"
                    : "bg-yellow-400 animate-pulse"
                }`}
              />
              <span className="text-blue-100">
                {backendStatus === "online"
                  ? "Connected"
                  : backendStatus === "offline"
                  ? "Backend Offline"
                  : "Connecting..."}
              </span>
            </div>

            <ProviderSelector />
          </div>
        </div>
      </header>

      {/* Main content */}
      <main className="flex-1 overflow-hidden">
        {backendStatus === "offline" ? (
          <div className="h-full flex items-center justify-center">
            <div className="text-center max-w-md p-8">
              <AlertCircle className="w-16 h-16 text-red-500 mx-auto mb-4" />
              <h2 className="text-2xl font-bold text-gray-800 mb-2">
                Backend Offline
              </h2>
              <p className="text-gray-600 mb-4">
                The backend server is not running. Please start it with:
              </p>
              <code className="block bg-gray-900 text-green-400 p-4 rounded-lg font-mono text-sm">
                cd backend && python -m backend.api.main
              </code>
            </div>
          </div>
        ) : (
          <ChatInterface />
        )}
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-gray-200 px-6 py-3">
        <p className="text-xs text-gray-500 text-center">
          All commands are logged. Dangerous operations require explicit
          approval.
        </p>
      </footer>
    </div>
  );
}

export default App;
