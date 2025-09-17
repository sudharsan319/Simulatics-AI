"use client";

export default function SimulationViewer({ result }: { result?: string }) {
  return (
    <div className="p-4 border rounded-lg bg-gray-50">
      <h2 className="font-semibold mb-2">Simulation Result</h2>
      {result ? (
        <iframe 
          src={result} 
          className="w-full h-96 border rounded" 
          title="Simulation Viewer"
        />
      ) : (
        <p className="text-gray-500">Loading simulation...</p>
      )}
    </div>
  );
}
