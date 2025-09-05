import docker
import os

client = docker.from_env()

def run_container(workdir: str, sim: str):
    """Start sandbox container with generated code mounted."""

    image = "ros-sandbox:latest"  # built from sandbox/Dockerfile.sandbox

    container = client.containers.run(
        image,
        detach=True,
        network_disabled=True,
        cap_drop=["ALL"],
        mem_limit="512m",
        cpu_period=100000,
        cpu_quota=50000,
        volumes={workdir: {'bind': '/home/sandbox/ws', 'mode': 'rw'}},
        security_opt=["no-new-privileges:true"],
        name=f"sim-{os.path.basename(workdir)}",
        remove=True
    )
    return container.id
