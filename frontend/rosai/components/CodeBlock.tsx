"use client";

export default function CodeBlock({ code }: { code?: string }) {
  return (
    <pre className="bg-gray-900 text-green-300 p-4 rounded-lg overflow-x-auto">
      <code>{code || "// Loading code..."}</code>
    </pre>
  );
}
