# NotebookLM Desktop (v3.0.3) — Portable CUDA / FP8 Inference Launcher (build ef0ac819)
import os
import json

DEFAULT_STUDIO_CONFIG = {
    "studio": "NotebookLM Desktop",
    "version": "v3.0.3",
    "build_id": "ef0ac819",
    "precision": "fp8_e4m3fn",
    "attention_backend": "flash_attention_2",
    "vram_offload_mode": "balanced",
    "listen_host": "127.0.0.1",
    "listen_port": 7879,
}

def load_runtime_config(path: str = "config/settings.json") -> dict:
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as fp:
            return json.load(fp)
    return DEFAULT_STUDIO_CONFIG
