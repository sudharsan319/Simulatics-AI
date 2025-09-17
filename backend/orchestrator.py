import docker
import os
import shutil

client = docker.from_env()

def run_container(workdir: str, sim: str):
    """Copy generated code to main sandbox container and run it there."""
    
    # Find the main sandbox container
    try:
        sandbox_container = client.containers.get("sandbox")
    except docker.errors.NotFound:
        raise Exception("Main sandbox container not found. Please start it with docker-compose up sandbox.")
    
    # Copy the generated code to the sandbox container
    user_code_path = os.path.join(workdir, "src", "user_pkg", "user_node.py")
    if os.path.exists(user_code_path):
        # Stop any existing user_node processes
        try:
            sandbox_container.exec_run("pkill -f user_node.py", detach=True)
        except:
            pass  # Process might not be running
        
        # Copy the new code to the sandbox using docker cp equivalent
        import tarfile
        import io
        
        # Create a tar archive containing the file
        tar_buffer = io.BytesIO()
        with tarfile.open(fileobj=tar_buffer, mode='w') as tar:
            tar.add(user_code_path, arcname='user_node.py')
        tar_buffer.seek(0)
        
        # Copy to container
        sandbox_container.put_archive('/home/sandbox/', tar_buffer.getvalue())
        
        # Run the code in the background
        exec_result = sandbox_container.exec_run(
            "bash -c 'cd /home/sandbox && source /opt/ros/humble/setup.bash && python3 user_node.py'",
            detach=True
        )
        
        # Return the sandbox container ID (for consistency)
        return sandbox_container.id
    else:
        raise Exception(f"Generated code not found at {user_code_path}")
