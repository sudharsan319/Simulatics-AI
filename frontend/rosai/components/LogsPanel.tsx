"use client";

export default function LogsPanel({ logs }: { logs?: string[] }) {
  const logLines = logs || [];
  
  return (
    <div className="bg-black text-green-400 p-4 rounded-lg h-64 overflow-y-auto text-sm font-mono">
      {logLines.length > 0 ? (
        logLines.map((line, idx) => (
          <div key={idx}>{line}</div>
        ))
      ) : (
        <div className="text-gray-500">No logs available...</div>
      )}
    </div>
  );
}
