import React from "react";
import { CommandRequest } from "../types";
import { AlertTriangle, Terminal, Shield } from "lucide-react";

interface Props {
  command: CommandRequest;
  onApprove: () => void;
  onDeny: () => void;
}

export const CommandApprovalModal: React.FC<Props> = ({
  command,
  onApprove,
  onDeny,
}) => {
  const impactColors = {
    low: "text-green-600 bg-green-50",
    medium: "text-yellow-600 bg-yellow-50",
    high: "text-red-600 bg-red-50",
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
      <div className="bg-white rounded-lg shadow-xl max-w-2xl w-full max-h-[90vh] overflow-y-auto">
        <div className="p-6">
          {/* Header */}
          <div className="flex items-center gap-3 mb-4">
            {command.is_dangerous ? (
              <AlertTriangle className="w-8 h-8 text-red-600" />
            ) : (
              <Terminal className="w-8 h-8 text-blue-600" />
            )}
            <div>
              <h2 className="text-xl font-bold text-gray-900">
                Command Approval Required
              </h2>
              <p className="text-sm text-gray-600">
                Please review and approve this command before execution
              </p>
            </div>
          </div>

          {/* Warning banner for dangerous commands */}
          {command.is_dangerous && (
            <div className="mb-4 p-4 bg-red-50 border border-red-200 rounded-lg">
              <div className="flex items-center gap-2 text-red-800">
                <AlertTriangle className="w-5 h-5" />
                <span className="font-semibold">Warning: Dangerous Command</span>
              </div>
              <p className="text-sm text-red-700 mt-1">
                This command may modify system files or settings. Please ensure
                you understand what it does before approving.
              </p>
            </div>
          )}

          {/* Command details */}
          <div className="space-y-4">
            {/* Command */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Command
              </label>
              <div className="bg-gray-900 text-green-400 p-4 rounded-lg font-mono text-sm overflow-x-auto">
                {command.command}
              </div>
            </div>

            {/* Description */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Description
              </label>
              <p className="text-sm text-gray-800 bg-gray-50 p-3 rounded-lg">
                {command.description}
              </p>
            </div>

            {/* Metadata */}
            <div className="grid grid-cols-3 gap-4">
              <div className="bg-gray-50 p-3 rounded-lg">
                <div className="text-xs text-gray-600 mb-1">Impact Level</div>
                <span
                  className={`inline-flex px-2 py-1 rounded text-xs font-medium ${
                    impactColors[command.estimated_impact]
                  }`}
                >
                  {command.estimated_impact.toUpperCase()}
                </span>
              </div>

              <div className="bg-gray-50 p-3 rounded-lg">
                <div className="text-xs text-gray-600 mb-1">
                  Requires Sudo
                </div>
                <span
                  className={`inline-flex items-center gap-1 px-2 py-1 rounded text-xs font-medium ${
                    command.requires_sudo
                      ? "text-orange-600 bg-orange-50"
                      : "text-gray-600 bg-gray-100"
                  }`}
                >
                  {command.requires_sudo ? (
                    <>
                      <Shield className="w-3 h-3" />
                      Yes
                    </>
                  ) : (
                    "No"
                  )}
                </span>
              </div>

              <div className="bg-gray-50 p-3 rounded-lg">
                <div className="text-xs text-gray-600 mb-1">Dangerous</div>
                <span
                  className={`inline-flex px-2 py-1 rounded text-xs font-medium ${
                    command.is_dangerous
                      ? "text-red-600 bg-red-50"
                      : "text-green-600 bg-green-50"
                  }`}
                >
                  {command.is_dangerous ? "Yes" : "No"}
                </span>
              </div>
            </div>
          </div>

          {/* Actions */}
          <div className="flex gap-3 mt-6">
            <button
              onClick={onDeny}
              className="flex-1 px-4 py-3 bg-gray-200 hover:bg-gray-300 text-gray-800 font-medium rounded-lg transition-colors"
            >
              Deny
            </button>
            <button
              onClick={onApprove}
              className={`flex-1 px-4 py-3 font-medium rounded-lg transition-colors ${
                command.is_dangerous
                  ? "bg-red-600 hover:bg-red-700 text-white"
                  : "bg-green-600 hover:bg-green-700 text-white"
              }`}
            >
              {command.requires_sudo ? "Approve with Sudo" : "Approve"}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};
