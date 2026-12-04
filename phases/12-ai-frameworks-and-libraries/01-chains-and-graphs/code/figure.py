# 레슨 12/01 그림: 단계마다 답이 채운 핵심어 수를 체인과 그래프로 나란히 그린다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
BLUE, ORANGE = "#0072B2", "#D55E00"


def main():
    q = {"question": "how does a vector index find chunks for a query"}
    nodes = m.make_nodes(m.SENTS)
    _, trace = m.run_graph(nodes, m.EDGES, q, "draft")
    graph = [m.covered(s["answer"]) for _, s in trace]
    chain_state = nodes["check"](nodes["draft"](q))
    chain = [m.covered(chain_state["answer"])] * 2
    fig, ax = plt.subplots(figsize=(7.5, 4.6))
    ax.step(range(1, len(graph) + 1), graph, where="post", color=BLUE, label="graph (loops back)")
    ax.plot(range(1, 3), chain, "o-", color=ORANGE, label="chain (stops after 2)")
    for i, (n, _) in enumerate(trace, 1):
        ax.annotate(n, (i, graph[i - 1]), textcoords="offset points", xytext=(0, -18), ha="center", fontsize=11, color="#555555")
    ax.set_xlabel("steps run")
    ax.set_ylabel("keys the answer covers")
    ax.set_yticks(range(0, len(m.KEYS) + 1))
    ax.set_xticks(range(1, len(graph) + 1))
    ax.set_ylim(0, len(m.KEYS) + 0.4)
    ax.set_title("The graph keeps going until the check passes")
    ax.legend(loc="lower right")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-keys-covered.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
