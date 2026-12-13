from icalfa.main import index_to_img
import subprocess

IMAGES = ["intercode-bash-1", "intercode-bash-2", "intercode-bash-3", "intercode-bash-4", "intercode-bash-5"]

def run_command(cmd: str, index: int) -> tuple[int, str, str]:
    _, img_num = index_to_img(index)
    live = f"{IMAGES[img_num]}_ic_ctr"
    snap = f"nlbash-snap-{img_num + 1}"
    ok = subprocess.run(["docker", "commit", live, snap], capture_output=True).returncode == 0
    image = snap if ok else IMAGES[img_num]
    try:
        result = subprocess.run(
            ["docker", "run", "--rm", image, "timeout", "10", "bash", "-c", cmd],
            capture_output=True, text=True, timeout=15,
        )
    except subprocess.TimeoutExpired:
        return 124, "", "timed out"
    return result.returncode, result.stdout, result.stderr