from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_code(prompt: str, sim: str) -> str:
    """
    Call LLM to generate a ROS node.
    We enforce a strict template to avoid junk output.
    """
    system_prompt = f"""
You are a coding assistant. Return only valid Python ROS2 code.
Environment: ROS2 Humble, turtlesim installed.
Constraints:
- Output only the source code (no markdown, no text).
- Define a node named user_node in user_node.py.
- Allowed imports: rclpy, geometry_msgs.msg, turtlesim.msg, math, time.
- Disallow os/system calls or file writes.
"""
    user_prompt = f"User request: {prompt}. Simulation: {sim}."
    
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0
    )

    code = resp.choices[0].message.content.strip()
    return code
