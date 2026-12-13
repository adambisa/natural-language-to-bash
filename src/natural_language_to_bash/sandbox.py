import subprocess


def run_command(cmd: str) -> tuple[int, str, str]:
    try:
        result = subprocess.run(
            ["docker", "run", "--rm", "intercode-bash-1", "bash", "-c", cmd],
            capture_output=True, text=True, timeout=10,
        )
    except subprocess.TimeoutExpired:
        return 124, "timed out"
    return result.returncode, result.stdout, result.stderr