# 레슨 figure.py 를 그대로 실행하되 fig.savefig 직후 같은 그림이 쌓여 올라가는 GIF 도 PNG 옆에 만든다 (사용법: python3 figgif.py <figure.py>)
import io
import runpy
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.container as mcont
import matplotlib.figure
import numpy as np
from matplotlib.patches import Rectangle
from PIL import Image

import gifs

WIDTH, BUILD_FRAMES = 640, 32        # GIF width in px; frames of the build-up, the last one is the finished figure
FIRST_MS, FRAME_MS, HOLD_MS = 400, 65, 1600   # empty axes, each build step (13 frames a second), the finished figure
_save = matplotlib.figure.Figure.savefig


def clamp(v):
    return min(1.0, max(0.0, v))


def out_cubic(t):
    return 1 - (1 - t) ** 3


def grow_track(ax, container):
    """Bars rise from their own base (or run out from it), one after another; on a log axis they grow by ratio.
    When the bars have different colours (the colour is a verdict, such as alert or not) they grow grey and take their colour when full."""
    horizontal = getattr(container, "orientation", "vertical") == "horizontal"
    log = (ax.get_xscale() if horizontal else ax.get_yscale()) == "log"
    lo = (ax.get_xlim() if horizontal else ax.get_ylim())[0]
    bars = [(p, p.get_x(), p.get_y(), p.get_width(), p.get_height(), p.get_facecolor()) for p in container.patches]
    neutral = len({b[5] for b in bars}) > 1
    n = len(bars)

    def fn(t):
        for i, (p, x, y, w, h, color) in enumerate(bars):
            u = 1.0 if t >= 1 else clamp(t * 1.6 - 0.6 * i / max(n - 1, 1))
            base, size = (x, w) if horizontal else (y, h)
            top = base + size
            if log and top > 0 and u < 1:
                b = base if base > 0 else lo
                size = (b * (top / b) ** u - base) if top > b else size * u
            else:
                size = size * u
            (p.set_width if horizontal else p.set_height)(size)
            if neutral:
                p.set_facecolor(color if u >= 1 else (0.72, 0.72, 0.72, color[3]))
    return fn


def line_track(ln):
    """The line is drawn from its first point to its last; a step line is revealed along its own steps, left to right."""
    x, y = np.asarray(ln.get_xdata(orig=False), dtype=float), np.asarray(ln.get_ydata(orig=False), dtype=float)
    n = len(x)
    style = ln.get_drawstyle()
    step = style in ("steps-post", "steps-pre") and np.all(np.diff(x) > 0)

    def fn(t):
        if t >= 1:
            ln.set_data(x, y)
            return
        if t <= 0:
            ln.set_data([], [])
            return
        if step:
            xc = x[0] + t * (x[-1] - x[0])
            k = int(np.searchsorted(x, xc, side="right")) - 1     # last point at or left of the cut
            level = y[k] if style == "steps-post" else y[min(k + 1, n - 1)]
            ln.set_data(np.append(x[:k + 1], xc), np.append(y[:k + 1], level))
            return
        f = t * (n - 1)
        k = int(f)
        xs, ys = x[:k + 1], y[:k + 1]
        if f > k and k + 1 < n:
            xs, ys = np.append(xs, x[k] + (x[k + 1] - x[k]) * (f - k)), np.append(ys, y[k] + (y[k + 1] - y[k]) * (f - k))
        ln.set_data(xs, ys)
    return fn


def scatter_track(sc):
    """Points appear one after another."""
    off, sizes, arr = np.asarray(sc.get_offsets()), sc.get_sizes(), sc.get_array()
    fc, ec = sc.get_facecolor(), sc.get_edgecolor()
    n = len(off)
    cut = lambda a, k: a[:k] if a is not None and len(a) == n and n > 1 else a

    def fn(t):
        k = n if t >= 1 else int(np.ceil(t * n - 1e-9))
        sc.set_offsets(off[:k])
        sc.set_sizes(cut(sizes, k))
        if arr is not None:
            sc.set_array(cut(arr, k))
        else:
            sc.set_facecolor(cut(fc, k))
            sc.set_edgecolor(cut(ec, k))
    return fn


def wipe_track(ax, art):
    """A filled or outlined shape is uncovered from left to right."""
    def fn(t):
        if t >= 1:
            art.set_clip_box(None)
            art.set_clip_path(ax.patch)
        else:
            art.set_clip_path(Rectangle((0, 0), t, 1, transform=ax.transAxes))
    return fn


def fade_track(art, arrow=None):
    """Alpha goes from 0 up to the artist's own alpha."""
    orig = art.get_alpha()
    base = 1.0 if orig is None else orig

    def fn(t):
        v = orig if t >= 1 else base * t
        art.set_alpha(v)
        if arrow is not None:
            arrow.set_alpha(v)
    return fn


def show_track(art):
    shown = art.get_visible()
    return lambda t: art.set_visible(shown and t >= 1)


DATA_END, GUIDE = 0.64, (0.72, 0.85)   # data is complete at 0.64; guides, rings and shapes follow; text and the legend come last


def is_guide(ax, ln):
    """axhline, axvline, dashed two-point lines and a single marker (a ring) mark a place; they are not data."""
    n = len(ln.get_xdata())
    return ln.get_transform() is not ax.transData or n <= 1 or (n <= 2 and ln.get_linestyle() != "-")


def tracks(ax):
    """(start, end, ease, fn) on a 0..1 timeline. Data series one after another (all of a series before the next), then guides, then text, then the legend."""
    groups, static = [], []
    for c in ax.containers:
        if isinstance(c, mcont.BarContainer):
            groups.append((grow_track(ax, c), out_cubic))
    bar_patches = {id(p) for c in ax.containers if isinstance(c, mcont.BarContainer) for p in c.patches}
    shapes = [p for p in ax.patches if id(p) not in bar_patches]
    for ln in ax.lines:
        if not ln.get_visible() or len(ln.get_xdata()) == 0:
            continue
        if is_guide(ax, ln):
            static.append(fade_track(ln))
        else:
            groups.append((line_track(ln), clamp))
    for c in ax.collections:
        if type(c).__name__ == "PathCollection" and len(c.get_offsets()) > 1:
            groups.append((scatter_track(c), clamp))
        else:
            static.append(fade_track(c))
    outlines = [p for p in shapes if not p.get_fill()]   # an unfilled outline (a step histogram) is data: it is drawn left to right with the rest
    groups += [(wipe_track(ax, p), clamp) for p in outlines]
    rest = [p for p in shapes if p.get_fill()]
    if groups:   # filled shapes next to data (a span, a ring) are marked up after it; a shapes-only panel is built from its shapes
        static += [fade_track(p) for p in rest]
    else:
        groups += [(fade_track(p), clamp) for p in rest]
    k = len(groups)
    out = [(0.02 + (DATA_END - 0.02) * i / k, 0.02 + (DATA_END - 0.02) * (i + 1) / k, ease, fn) for i, (fn, ease) in enumerate(groups)]
    out += [(*GUIDE, clamp, fn) for fn in static]
    out += [(0.02, 0.5, clamp, fade_track(i)) for i in ax.images]   # a picture is the data of its panel, so it fades in early
    out += [(0.85, 1.0, clamp, fade_track(t, getattr(t, "arrow_patch", None))) for t in ax.texts]
    if ax.get_legend() is not None:
        out.append((0.9, 0.9, clamp, show_track(ax.get_legend())))
    return out


def render(fig, dpi):
    buf = io.BytesIO()
    _save(fig, buf, format="png", dpi=dpi)
    buf.seek(0)
    return Image.open(buf).convert("RGB")


def animate(fig, out: Path, savekw: dict) -> int:
    assert "bbox_inches" not in savekw, "figgif needs a fixed canvas, not bbox_inches"
    for ax in fig.axes:
        ax.set_xlim(ax.get_xlim())     # limits stay put while the data grows
        ax.set_ylim(ax.get_ylim())
    plan = [t for ax in fig.axes for t in tracks(ax)]
    dpi = 2 * WIDTH / fig.get_figwidth()    # drawn at twice the size, then shrunk, so thin lines and text stay smooth
    frames = []
    for i in range(BUILD_FRAMES):
        p = i / (BUILD_FRAMES - 1)
        for s, e, ease, fn in plan:
            fn(ease(clamp((p - s) / (e - s))) if e > s else (1.0 if p >= s else 0.0))
        frames.append(render(fig, dpi))
    ms = [FIRST_MS] + [FRAME_MS] * (BUILD_FRAMES - 2) + [HOLD_MS]
    return gifs.save_gif(frames, ms, out, WIDTH)


def patched(self, fname, *a, **kw):
    _save(self, fname, *a, **kw)
    if isinstance(fname, (str, Path)) and str(fname).endswith(".png"):
        size = animate(self, Path(fname).with_suffix(".gif"), kw)
        print(f"{Path(fname).with_suffix('.gif')} {size // 1024} KB")


if __name__ == "__main__":
    matplotlib.figure.Figure.savefig = patched
    script = sys.argv[1]
    sys.argv = [script]
    runpy.run_path(script, run_name="__main__")
