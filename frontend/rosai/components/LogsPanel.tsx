"use client";

export default function LogsPanel({ logs }: { logs: string[] }) {
  return (
    <div className="bg-black text-green-400 p-4 rounded-lg h-64 overflow-y-auto text-sm font-mono">
      {logs.map((line, idx) => (
        <div key={idx}>{line}</div>
      ))}
    </div>
  );
}
