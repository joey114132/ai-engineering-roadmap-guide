---
name: pick-a-streaming-transport
description: Use when a model answer should appear as it is written, when choosing between Server-Sent Events and WebSockets, or when streamed text arrives garbled or split.
---

# Pick a streaming transport

1. Decide the direction. If the server only pushes tokens and the client sends one request per answer, use Server-Sent Events. If the client must also send messages while the stream runs, use a WebSocket.
2. Measure the first-token wait and the total time separately. Report both, in seconds.
3. Parse by buffer, never by chunk. Keep bytes until an event is complete (a blank line for Server-Sent Events, the declared length for a frame).
4. Test the parser by splitting a recorded stream at every byte position and checking the tokens are the same.
5. Send the stop signal and close the connection when the user leaves, so the model stops writing.

Return the chosen transport, one reason, both timings and the split test result.
