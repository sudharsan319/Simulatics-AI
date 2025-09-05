"use client";

export default function SimulationViewer({ result }: { result: string }) {
  return (
    <div className="p-4 border rounded-lg bg-gray-50">
      <h2 className="font-semibold mb-2">Simulation Result</h2>
      <p>{result}</p>
    </div>
  );
}
