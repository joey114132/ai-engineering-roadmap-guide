# 레슨 11/03 그림: 두 작성자가 라운드마다 남긴 문제 수와, 서버가 돌려주는 응답 세 가지를 나란히 그린다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
GREEN, RED, BLUE = "#009E73", "#D55E00", "#0072B2"


def rpc(name, args):
    return m.handle({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": name, "arguments": args}})


def main():
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4), gridspec_kw={"width_ratios": [1, 1.1]})
    for k, (name, writer, col) in enumerate((("scripted writer", m.scripted_writer, GREEN), ("stubborn writer", m.stubborn_writer, RED))):
        hist = m.refine(m.TASK, writer)["history"]
        a.bar([h["round"] + (k - 0.5) * 0.38 for h in hist], [len(h["problems"]) for h in hist], 0.36, color=col, label=name)
        if not hist[-1]["problems"]:
            a.text(hist[-1]["round"] + (k - 0.5) * 0.38, 0.08, "0: accepted", ha="center", fontsize=9, color=col, rotation=90, va="bottom")
        else:
            a.text(hist[-1]["round"] + (k - 0.5) * 0.38, 2.08, "stopped", ha="center", fontsize=9, color=col)
    a.set_xticks([1, 2, 3], ["round 1", "round 2", "round 3"])
    a.set_ylabel("problems the critic found")
    a.set_yticks([0, 1, 2])
    a.set_ylim(0, 3)
    a.set_title("The round cap ends the stubborn writer", fontsize=11.5)
    a.legend(fontsize=9, loc="upper left")
    cases = [("find_fact(tides)", rpc("find_fact", {"topic": "tides"}), GREEN, "result, isError false"),
             ("find_fact(volcanoes)", rpc("find_fact", {"topic": "volcanoes"}), "#E69F00", "result, isError true"),
             ("teleport()", rpc("teleport", {}), RED, f"error code {rpc('teleport', {})['error']['code']}")]
    for i, (call, resp, col, kind) in enumerate(cases):
        y = 2 - i
        b.add_patch(plt.Rectangle((0, y - 0.3), 6.2, 0.6, fc=col, alpha=0.9))
        b.text(0.1, y + 0.1, f"tools/call {call}", color="white", fontsize=10, va="center")
        b.text(0.1, y - 0.15, kind, color="white", fontsize=10, va="center", weight="bold")
    b.set_xlim(0, 6.2)
    b.set_ylim(-0.6, 2.6)
    b.axis("off")
    b.set_title("Three kinds of reply", fontsize=11.5)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-rounds-and-replies.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
