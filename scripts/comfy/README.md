# ComfyUI media for the course

Covers and two real-model examples are made with ComfyUI on a GPU machine. Every number in a lesson still comes from its own code; these files are illustrations and labelled examples.

| Output | Model | License | Where it shows |
|---|---|---|---|
| `assets/cover.jpg` (56 lessons) | Z-Image Turbo (`z_image_turbo_int8_convrot`) | Apache-2.0 | under the title, captioned "AI-generated illustration (Z-Image Turbo)" |
| `assets/real-denoise.jpg` | Z-Image Turbo, same seed decoded after steps 1, 2, 3, 4, 6, 8 of 8 | Apache-2.0 | lesson 09-02, Use It |
| `assets/h3-clip.mp4` + `h3-clip.gif` | MiniMax H3 first-frame-to-video with audio (`minimax_h3_fl2va_pruned_int8_convrot`) | MiniMax H3 Community License (the page says "Generated with MiniMax H3") | lesson 09-03, Use It |

## Files

- `covers.json`: one prompt and seed per lesson, plus the shared style sentence.
- `workflows/*.json`: ComfyUI API-format graphs (`zimage_cover`, `zimage_denoise`, `h3_fl2va`). Built from the official ComfyUI templates `image_z_image_turbo_int8` and `video_minimax_h3_i2v`.
- `gen.py`: submits a graph to `http://127.0.0.1:8188`, waits, downloads, writes the JPEG. It checks the GPU machine's `MemAvailable` before each job.
- `insert_covers.py`: adds the cover and caption under the Type line of `docs/en.md` and `docs/ko.md` (skips lessons that already have it).
- `remote/start_comfy.sh`, `remote/memguard.sh`: start ComfyUI on the GPU machine only when at least 30 GB of RAM is available, and kill it if `MemAvailable` falls under 20 GB.

## Rerun

```bash
bash ~/comfyui/start_comfy.sh                       # on the GPU machine; listens on 127.0.0.1 only, refuses below 30 GB free RAM
bash ~/comfyui/memguard.sh &                        # kills ComfyUI (by PID) if MemAvailable < 20 GB
python3 scripts/comfy/gen.py covers --only 09-generative-ai       # a lesson, or no flag for all 56
python3 scripts/comfy/gen.py covers --only 09-generative-ai --retry 1   # new seed after a rejected cover
python3 scripts/comfy/insert_covers.py
python3 scripts/comfy/gen.py denoise --prompt "..." --seed 20260  # 09-02 strip
python3 phases/09-generative-ai/03-sound-video-and-mixed-inputs/code/h3-clip.py /tmp/h3  # frame + H3 clip (needs ~36 GB of model files, 30 GB free RAM)
python3 scripts/check_lessons.py
```

Models come from Hugging Face `Comfy-Org/z_image_turbo` (`split_files/diffusion_models/z_image_turbo_int8_convrot.safetensors`, `text_encoders/qwen_3_4b_fp8_mixed.safetensors`, `vae/ae.safetensors`) and `Comfy-Org/MiniMax-H3`. Check each file against the `lfs.oid` that the Hugging Face API reports before use.

Run `gen.py` on the ComfyUI machine, or tunnel port 8188 and set `COMFY_SSH_HOST=<ssh name>` so it waits for free RAM there. H3 clip: ffmpeg to 480p-class mp4 and a 10 fps gif poster afterwards (`-c copy` was enough: the node already writes 832x480 h264 + aac).
