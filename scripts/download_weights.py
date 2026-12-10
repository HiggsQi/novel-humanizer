#!/usr/bin/env python3
"""Download Novel Humanizer v2.0 GGUF or LoRA weights from Hugging Face (HiggsQi/novel-humanizer)."""
import argparse
from pathlib import Path

TARGETS = {
    "9b-gguf": ["v2.0/novel-humanizer-9b-v2.0-gguf/novel-humanizer-9b-v2.0-Q4_K_M.gguf", "Modelfile.9b-v2.0"],
    "9b-lora": ["v2.0/novel-humanizer-9b-v2.0-lora/*"],
    "35b-lora": ["v2.0/novel-humanizer-35b-a3b-v2.0-lora/*"],
    "9b-clean-lora": ["v1.0-clean/novel-humanizer-9b-clean-lora/*"],
}


def main():
    ap = argparse.ArgumentParser(description="Download HiggsQi/novel-humanizer weights")
    ap.add_argument("--tier", choices=list(TARGETS.keys()), default="9b-gguf", help="Model tier to download")
    ap.add_argument("--out-dir", type=Path, default=Path("weights"), help="Local output directory")
    args = ap.parse_args()

    from huggingface_hub import snapshot_download

    args.out_dir.mkdir(parents=True, exist_ok=True)
    path = snapshot_download(
        repo_id="HiggsQi/novel-humanizer",
        local_dir=str(args.out_dir),
        allow_patterns=TARGETS[args.tier],
    )
    print(f"Downloaded {args.tier} -> {path}")


if __name__ == "__main__":
    main()
