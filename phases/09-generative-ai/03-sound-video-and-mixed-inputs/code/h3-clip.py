# assets/h3-clip.mp4 를 만든 방법: MiniMax H3 첫 프레임 영상(오디오 포함)을 ComfyUI로 돌린다. 이 레슨의 수치와는 무관한 예시 클립이다.
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
GEN = ROOT / "scripts" / "comfy" / "gen.py"
FRAME_PROMPT = "A small friendly toy robot sitting at a wooden table, holding two mallets over a colorful toy xylophone, warm morning light from a window, soft background, cozy photograph, shallow depth of field"
CLIP_PROMPT = "Static camera, warm morning light. The small toy robot taps the colorful xylophone keys one after another with its two mallets, nodding its head to the beat. A bright, cheerful xylophone melody rings out clearly, with soft room tone and no speech."

if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/h3")
    out.mkdir(parents=True, exist_ok=True)
    subprocess.run([sys.executable, str(GEN), "frame", "--seed", "11", "--out", str(out / "frame.png"), "--prompt", FRAME_PROMPT], check=True)
    subprocess.run([sys.executable, str(GEN), "h3", "--seed", "7", "--frame", str(out / "frame.png"), "--out", str(out / "clip.mp4"), "--prompt", CLIP_PROMPT], check=True)
