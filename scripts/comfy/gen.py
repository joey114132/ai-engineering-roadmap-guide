# ComfyUI(GPU 기계, 127.0.0.1:8188 ssh 터널)에 API 워크플로를 보내 표지, 디노이징 띠, H3 클립을 만든다.
# 가벼운 파이썬만 쓴다(urllib, json, Pillow). 무거운 모델은 GPU 기계의 ComfyUI가 돌린다.
import argparse
import os
import json
import random
import subprocess
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
WF = HERE / "workflows"
HOST = "http://127.0.0.1:8188"
MIN_AVAIL_GB = 25          # 작업 사이 최소 MemAvailable. 20 GB 밑이면 remote/memguard.sh 가 ComfyUI를 죽인다.


GPU_SSH = os.environ.get("COMFY_SSH_HOST")   # ComfyUI 를 돌리는 기계의 ssh 이름. 없으면 메모리를 기다리지 않는다


def avail_gb() -> float:
    out = subprocess.run(["ssh", GPU_SSH, "awk '/MemAvailable/{print $2}' /proc/meminfo"], capture_output=True, text=True, timeout=30).stdout
    return int(out.strip()) / 1048576


def wait_for_ram():
    if not GPU_SSH:
        return
    while (a := avail_gb()) < MIN_AVAIL_GB:
        print(f"MemAvailable {a:.1f} GB < {MIN_AVAIL_GB}, waiting", flush=True)
        time.sleep(30)


def call(path, data=None):
    req = urllib.request.Request(HOST + path, data=None if data is None else json.dumps(data).encode(), headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=60))


def run(graph: dict, timeout=1800) -> dict:
    """그래프를 큐에 넣고 끝날 때까지 기다린 뒤 history 항목을 돌려준다."""
    wait_for_ram()
    pid = call("/prompt", {"prompt": graph})["prompt_id"]
    t0 = time.time()
    while time.time() - t0 < timeout:
        h = call(f"/history/{pid}")
        if pid in h:
            st = h[pid]["status"]
            if st["status_str"] != "success":
                raise RuntimeError(json.dumps(st)[:2000])
            return h[pid]
        time.sleep(3)
    raise TimeoutError(pid)


def fetch(img: dict) -> bytes:
    q = urllib.parse.urlencode({"filename": img["filename"], "subfolder": img.get("subfolder", ""), "type": img.get("type", "output")})
    return urllib.request.urlopen(f"{HOST}/view?{q}", timeout=120).read()


def load(name: str) -> dict:
    return json.loads((WF / name).read_text())


def to_cover(png: bytes, dst: Path):
    from io import BytesIO
    from PIL import Image
    im = Image.open(BytesIO(png)).convert("RGB")
    im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
    for q in (82, 78, 74, 70, 65):
        im.save(dst, "JPEG", quality=q, optimize=True, progressive=True)
        if dst.stat().st_size < 250_000:
            return q
    return None


def cover_graph(prompt: str, seed: int, cfg: dict) -> dict:
    g = load("zimage_cover.json")
    g["pos"]["inputs"]["text"] = cfg["style"] + prompt
    g["sampler"]["inputs"]["seed"] = seed
    g["latent"]["inputs"]["width"], g["latent"]["inputs"]["height"] = cfg["width"], cfg["height"]
    g["sampler"]["inputs"]["steps"] = cfg["steps"]
    return g


def cmd_covers(a):
    cfg = json.loads((HERE / "covers.json").read_text())
    scratch = Path(a.scratch)
    scratch.mkdir(parents=True, exist_ok=True)
    for c in cfg["covers"]:
        if a.only and a.only not in c["lesson"]:
            continue
        seed = c["seed"] + 1000 * a.retry
        raw = scratch / (c["lesson"].replace("/", "__") + f"_s{seed}.png")
        if not raw.exists():
            h = run(cover_graph(c["prompt"], seed, cfg))
            raw.write_bytes(fetch(h["outputs"]["save"]["images"][0]))
        dst = ROOT / "phases" / c["lesson"] / "assets" / "cover.jpg"
        q = to_cover(raw.read_bytes(), dst)
        print(c["lesson"], "seed", seed, "jpeg q", q, dst.stat().st_size, flush=True)


def cmd_denoise(a):
    """Z-Image Turbo의 같은 시드를 1..N 단계 뒤마다 디코드해 띠로 붙인다."""
    from io import BytesIO
    from PIL import Image, ImageDraw
    cfg = json.loads((HERE / "covers.json").read_text())
    stops = [1, 2, 3, 4, 6, 8]
    g = load("zimage_denoise.json")
    g["pos"]["inputs"]["text"] = a.prompt
    g["sampler_1"]["inputs"]["noise_seed"] = a.seed
    h = run(g)
    frames = [Image.open(BytesIO(fetch(i))).convert("RGB") for i in h["outputs"]["save"]["images"]]
    assert len(frames) == len(stops), len(frames)
    w = 256
    frames = [f.resize((w, w), Image.LANCZOS) for f in frames]
    strip = Image.new("RGB", (w * len(frames), w + 28), "white")
    d = ImageDraw.Draw(strip)
    for i, (f, s) in enumerate(zip(frames, stops)):
        strip.paste(f, (i * w, 28))
        d.text((i * w + 8, 8), f"after step {s} of 8", fill="black")
    out = ROOT / "phases/09-generative-ai/02-diffusion-from-noise/assets/real-denoise.jpg"
    strip.save(out, "JPEG", quality=82, optimize=True)
    print(out, out.stat().st_size)


def upload(path: Path) -> str:
    """LoadImage가 읽을 수 있게 input 폴더로 올리고 저장된 이름을 돌려준다."""
    b = "----comfygen"
    body = (f"--{b}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{path.name}\"\r\nContent-Type: image/png\r\n\r\n").encode() + path.read_bytes() + f"\r\n--{b}--\r\n".encode()
    req = urllib.request.Request(HOST + "/upload/image", data=body, headers={"Content-Type": f"multipart/form-data; boundary={b}"})
    return json.load(urllib.request.urlopen(req, timeout=60))["name"]


def cmd_frame(a):
    """H3의 첫 프레임을 Z-Image Turbo로 만든다(스타일 문장 없이, 832x480)."""
    g = load("zimage_cover.json")
    g["pos"]["inputs"]["text"] = a.prompt
    g["sampler"]["inputs"]["seed"] = a.seed
    g["latent"]["inputs"]["width"], g["latent"]["inputs"]["height"] = 832, 480
    h = run(g)
    Path(a.out).write_bytes(fetch(h["outputs"]["save"]["images"][0]))
    print(a.out)


def cmd_h3(a):
    g = load("h3_fl2va.json")
    g["img"]["inputs"]["image"] = upload(Path(a.frame))
    g["pos"]["inputs"]["prompt"] = a.prompt
    g["pos"]["inputs"]["length"] = a.length
    g["noise"]["inputs"]["noise_seed"] = a.seed
    h = run(g, timeout=3600)
    f = next(i for v in h["outputs"].values() for l in v.values() if isinstance(l, list) for i in l if isinstance(i, dict) and "filename" in i)
    Path(a.out).write_bytes(fetch(f))
    print(a.out, f)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(required=True)
    s = sub.add_parser("covers")
    s.add_argument("--only", default="")
    s.add_argument("--retry", type=int, default=0, help="seed offset for a regeneration round")
    s.add_argument("--scratch", default="/tmp/claude-1000/s/200502210213/scratchpad/comfy/raw")
    s.set_defaults(f=cmd_covers)
    s = sub.add_parser("denoise")
    s.add_argument("--prompt", required=True)
    s.add_argument("--seed", type=int, default=random.randrange(1 << 30))
    s.set_defaults(f=cmd_denoise)
    s = sub.add_parser("frame")
    s.add_argument("--prompt", required=True)
    s.add_argument("--seed", type=int, default=1)
    s.add_argument("--out", required=True)
    s.set_defaults(f=cmd_frame)
    s = sub.add_parser("h3")
    s.add_argument("--prompt", required=True)
    s.add_argument("--frame", required=True)
    s.add_argument("--out", required=True)
    s.add_argument("--seed", type=int, default=7)
    s.add_argument("--length", type=int, default=107, help="frames at 24 fps, 17k+5 grid (107 = 4.5 s)")
    s.set_defaults(f=cmd_h3)
    a = p.parse_args()
    a.f(a)
