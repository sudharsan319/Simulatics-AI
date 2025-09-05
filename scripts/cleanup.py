import subprocess

def cleanup():
    """Stop sandbox container and clean temp files."""
    subprocess.run(["docker", "stop", "ros-sandbox"])
    subprocess.run(["docker", "rm", "ros-sandbox"])
    print("[INFO] Sandbox cleaned up.")

if __name__ == "__main__":
    cleanup()
