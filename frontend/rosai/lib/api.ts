export async function getSimulation(prompt: string) {
  const res = await fetch("http://localhost:8000/run-simulation", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ prompt }),
  });

  if (!res.ok) throw new Error("Failed to run simulation");
  return res.json();
}
