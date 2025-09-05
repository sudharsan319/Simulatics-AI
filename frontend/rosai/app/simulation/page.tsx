"use client";
import { useEffect, useState } from "react";
import { useSearchParams } from "next/navigation";
import { getSimulation } from "@/lib/api";
import CodeBlock from "@/components/CodeBlock";
import LogsPanel from "@/components/LogsPanel";
import SimulationViewer from "@/components/SimulationViewer";

export default function SimulationPage() {
  const params = useSearchParams();
  const prompt = params.get("prompt") || "";
  const [code, setCode] = useState("");
  const [logs, setLogs] = useState<string[]>([]);
  const [simUrl, setSimUrl] = useState("");

  useEffect(() => {
    async function fetchData() {
      const res = await getSimulation(prompt);
      setCode(res.code);
      setLogs(res.logs);
      setSimUrl(res.stream_url); // e.g. MJPEG / WebRTC feed
    }
    fetchData();
  }, [prompt]);

  return (
    <main className="p-6 space-y-6">
      <h2 className="text-xl font-bold">Simulation Result for:</h2>
      <p className="italic">{prompt}</p>

      <CodeBlock code={code} />
      <LogsPanel logs={logs} />
      <SimulationViewer result={simUrl} />
    </main>
  );
}
