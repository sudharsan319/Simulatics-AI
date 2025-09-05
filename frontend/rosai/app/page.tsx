"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";
import { Button } from "../components/ui/button";

export default function HomePage() {
  const [prompt, setPrompt] = useState("");
  const router = useRouter();

  const handleSubmit = async () => {
    if (!prompt) return;
    router.push(`/simulation?prompt=${encodeURIComponent(prompt)}`);
  };

  return (
    <main className="flex flex-col items-center justify-center min-h-screen p-6">
      <h1 className="text-3xl font-bold mb-6">🤖 ROS Simulation Generator</h1>
      <textarea
        value={prompt}
        onChange={(e) => setPrompt(e.target.value)}
        placeholder="Describe your simulation (e.g., Move turtle from (0,0) to (5,5))"
        className="w-full max-w-2xl p-4 border rounded-xl shadow-sm"
      />
      <Button onClick={handleSubmit} className="mt-4">
        Generate Simulation
      </Button>
    </main>
  );
}
