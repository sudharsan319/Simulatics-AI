import subprocess
import os

def run_gazebo():
    """Launch Gazebo inside sandbox container."""
    try:
        subprocess.run(
            ["docker", "exec", "-it", "ros-sandbox", "roslaunch", "turtlebot3_gazebo", "turtlebot3_empty_world.launch"],
            check=True
        )
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Gazebo launch failed: {e}")

if __name__ == "__main__":
    run_gazebo()
