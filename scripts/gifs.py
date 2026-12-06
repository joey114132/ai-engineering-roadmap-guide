# 프레임 목록을 GitHub 에서 바로 재생되는 작은 GIF 로 저장한다: 폭 축소, 전 프레임 공통 팔레트, 용량 상한 확인
from pathlib import Path

import numpy as np
from PIL import Image

MAX_BYTES = 1_000_000


def diagram_width(src_width: int) -> int:
    """480 px wide; a wide diagram would shrink its text below 11 px, so it gets 640."""
    return 480 if src_width <= 800 else 640


def to_palette(frame: Image.Image, rgb: np.ndarray) -> Image.Image:
    """Nearest palette colour per pixel, exact (PIL's own palette matching rounds colours to 6 bits, which turns white into off-white)."""
    a = np.asarray(frame).reshape(-1, 3).astype(np.int32)
    key = (a[:, 0] << 16) | (a[:, 1] << 8) | a[:, 2]
    uniq, inv = np.unique(key, return_inverse=True)
    colours = np.stack([uniq >> 16, (uniq >> 8) & 255, uniq & 255], 1)
    near = ((colours[:, None, :] - rgb[None, :, :]) ** 2).sum(2).argmin(1)
    out = Image.fromarray(near[inv].reshape(frame.height, frame.width).astype(np.uint8), "P")
    out.putpalette(rgb.astype(np.uint8).flatten().tolist())
    return out


def save_gif(frames: list[Image.Image], durations: list[int], path, width: int) -> int:
    """Write an endless-loop GIF at `width` px, one shared palette; returns the file size in bytes."""
    frames = [f.convert("RGB") for f in frames]
    if frames[0].width > width:
        h = round(frames[0].height * width / frames[0].width)
        frames = [f.resize((width, h), Image.LANCZOS) for f in frames]
    picks = sorted({0, len(frames) // 3, 2 * len(frames) // 3, len(frames) - 1})
    sheet = Image.new("RGB", (frames[0].width, frames[0].height * len(picks)))
    for i, k in enumerate(picks):
        sheet.paste(frames[k], (0, i * frames[0].height))
    for colors in (128, 64, 32):
        pal = sheet.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        rgb = np.array(pal.getpalette()[:colors * 3]).reshape(-1, 3)
        rgb[((rgb - 255) ** 2).sum(1).argmin()] = 255   # the page background stays exact white, not the average of white and near-white
        out = [to_palette(f, rgb) for f in frames]
        out[0].save(path, save_all=True, append_images=out[1:], duration=durations, loop=0, optimize=False, disposal=1)
        size = Path(path).stat().st_size
        if size <= MAX_BYTES:
            return size
    raise ValueError(f"{path}: {size} bytes, over the {MAX_BYTES} limit with 32 colours")
