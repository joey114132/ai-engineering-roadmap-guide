# 레슨 14/02: 토큰을 SSE 로 흘려보내는 형식과 파서, WebSocket 악수 키와 작은 프레임, 첫 토큰까지의 시간을 표준 라이브러리로 만든다
import base64
import hashlib

GUID = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"  # fixed string from RFC 6455 for the handshake


def sse(tokens) -> bytes:
    """One event per token: 'data: <text>' then a blank line. A newline inside a token becomes another data line."""
    return b"".join(("".join(f"data: {line}\n" for line in t.split("\n")) + "\n").encode() for t in tokens)


def parse_sse(chunks):
    """Yield tokens from byte chunks cut anywhere. An event is complete only at its blank line; the rest waits in the buffer."""
    buf = b""
    for chunk in chunks:
        buf += chunk
        while b"\n\n" in buf:
            event, buf = buf.split(b"\n\n", 1)
            lines = [ln.decode()[5:] for ln in event.split(b"\n") if ln.startswith(b"data:")]
            yield "\n".join(s[1:] if s.startswith(" ") else s for s in lines)


def accept_key(key: str) -> str:
    return base64.b64encode(hashlib.sha1((key + GUID).encode()).digest()).decode()


def frame(text: str) -> bytes:
    """Server-to-client text frame: 0x81, length, payload. Only payloads up to 125 bytes."""
    data = text.encode()
    if len(data) > 125:
        raise ValueError("this small framer handles payloads up to 125 bytes")
    return bytes([0x81, len(data)]) + data


def unframe(raw: bytes) -> str:
    """Read one short text frame. A client frame sets the mask bit and adds 4 key bytes that XOR the payload."""
    n, masked = raw[1] & 0x7F, raw[1] & 0x80
    if not masked:
        return raw[2:2 + n].decode()
    key, body = raw[2:6], raw[6:6 + n]
    return bytes(b ^ key[i % 4] for i, b in enumerate(body)).decode()


def timeline(n_tokens: int, start_delay: float, per_token: float) -> tuple[float, float]:
    """Seconds until the first token is visible when streaming, and until the whole answer exists."""
    return start_delay + per_token, start_delay + n_tokens * per_token


if __name__ == "__main__":
    toks = ["The", " cat", " sat", "."]
    print(sse(toks))
    print(list(parse_sse([sse(toks)[:9], sse(toks)[9:]])))
    print(accept_key("dGhlIHNhbXBsZSBub25jZQ=="), frame("Hi"))
    first, total = timeline(20, 0.3, 0.05)
    print(f"20 tokens: first visible at {first:.2f} s, all done at {total:.2f} s")
