# 레슨 06/03: 신호 하나를 얼마나 오래 기억하는가 - 단순 RNN, 게이트 셀(LSTM 꼴), attention 을 같은 잣대로 잰다
import numpy as np


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


def logit(p: float) -> float:
    return float(np.log(p / (1 - p)))


def rnn_run(xs, w: float = 0.5, u: float = 1.0) -> list[float]:
    """Plain RNN: the new hidden state mixes the old one (times w) with the input. Returns every state."""
    h, out = 0.0, []
    for x in xs:
        h = float(np.tanh(w * h + u * x))
        out.append(h)
    return out


def lstm_run(xs, bf: float = logit(0.95)) -> list[float]:
    """Gated cell with hand-set gates that read only x (shortcut: a real LSTM also reads h and learns the gates)."""
    c, out = 0.0, []
    for x in xs:
        f = sigmoid(bf)               # forget gate: the share of old memory that is kept
        i = sigmoid(8 * x - 4)        # input gate: opens for a real signal, nearly shut for silence
        c = f * c + i * np.tanh(5 * x)  # cell memory: kept part plus the new write
        out.append(float(sigmoid(3.0) * np.tanh(c)))  # output gate shows most of the memory
    return out


def remembered(run, t: int, **kw) -> float:
    """After t steps, how much the last hidden state still differs because a pulse arrived at step one."""
    pulse, silent = run([1.0] + [0.0] * (t - 1), **kw), run([0.0] * t, **kw)
    return float(abs(pulse[-1] - silent[-1]))


def attend_weights(T: int, key: float = 6.0, query: float = 1.0) -> np.ndarray:
    """Attention from the last step: step one holds the pulse's key, every other step holds nothing."""
    s = np.array([key * query] + [0.0] * (T - 1))
    e = np.exp(s - s.max())
    return e / e.sum()


def hops(kind: str, T: int) -> int:
    """Steps a signal must travel from the first step to the last."""
    return T - 1 if kind == "rnn" else 1


if __name__ == "__main__":
    for t in (1, 6, 12, 24):
        print(f"after {t:2d} steps: rnn {remembered(rnn_run, t):.6f}  gated {remembered(lstm_run, t):.3f}  attention {attend_weights(t)[0]:.3f}")
