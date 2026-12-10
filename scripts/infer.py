#!/usr/bin/env python3
"""CLI inference helper for HiggsQi/novel-humanizer v2.0 (raw completion template)."""
import argparse
import json
import urllib.request
from pathlib import Path

PROMPT_TMPL = (
    "【任务：中文小说整章去AI味润色】\n"
    "要求：完整保留全部剧情事件、人物设定、姓名地名、叙事视角与伏笔细节；"
    "彻底消除微表情套话、翻译腔、机械对话标签与强行升华金句，还原自然克制、节奏流畅的真人小说笔法，保持原有章节体量。\n\n"
    "### 原文：\n{text}\n\n### 润色后：\n"
)


def run_llama_server(prompt: str, url: str, temp: float, top_p: float, rep_pen: float, max_tokens: int) -> str:
    payload = {
        "prompt": prompt,
        "temperature": temp,
        "top_p": top_p,
        "repeat_penalty": rep_pen,
        "n_predict": max_tokens,
        "stop": ["<|im_end|>", "<|endoftext|>"],
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=300) as resp:
        return json.loads(resp.read().decode("utf-8")).get("content", "").strip()


def run_hf_lora(prompt: str, base_id: str, subfolder: str, temp: float, top_p: float, rep_pen: float, max_tokens: int) -> str:
    import torch
    from peft import PeftModel
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tok = AutoTokenizer.from_pretrained(base_id)
    model = AutoModelForCausalLM.from_pretrained(base_id, torch_dtype=torch.bfloat16, device_map="auto")
    model = PeftModel.from_pretrained(model, "HiggsQi/novel-humanizer", subfolder=subfolder)
    model.eval()
    inputs = tok(prompt, return_tensors="pt").to(model.device)
    with torch.no_grad():
        out = model.generate(
            **inputs,
            max_new_tokens=max_tokens,
            temperature=temp,
            top_p=top_p,
            do_sample=True,
            repetition_penalty=rep_pen,
        )
    return tok.decode(out[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True).strip()


def main():
    ap = argparse.ArgumentParser(description="Run HiggsQi/novel-humanizer v2.0")
    ap.add_argument("--backend", choices=["llama-server", "hf-lora"], default="llama-server")
    ap.add_argument("--url", default="http://127.0.0.1:8080/completion", help="llama-server /completion endpoint")
    ap.add_argument("--base-model", default="Qwen/Qwen4-35B-A3B", help="Base HF model for hf-lora backend")
    ap.add_argument("--subfolder", default="v2.0/novel-humanizer-35b-a3b-v2.0-lora", help="LoRA subfolder on HiggsQi/novel-humanizer")
    ap.add_argument("--input", type=Path, required=True, help="Input UTF-8 novel chapter file")
    ap.add_argument("--output", type=Path, help="Optional output UTF-8 file")
    ap.add_argument("--temp", type=float, default=0.72)
    ap.add_argument("--top-p", type=float, default=0.92)
    ap.add_argument("--repeat-penalty", type=float, default=1.06)
    ap.add_argument("--max-tokens", type=int, default=2400)
    args = ap.parse_args()

    text = args.input.read_text(encoding="utf-8").strip()
    prompt = PROMPT_TMPL.format(text=text)

    if args.backend == "llama-server":
        result = run_llama_server(prompt, args.url, args.temp, args.top_p, args.repeat_penalty, args.max_tokens)
    else:
        result = run_hf_lora(prompt, args.base_model, args.subfolder, args.temp, args.top_p, args.repeat_penalty, args.max_tokens)

    if args.output:
        args.output.write_text(result + "\n", encoding="utf-8")
        print(f"Saved -> {args.output} ({len(result)} chars)")
    else:
        print(result)


if __name__ == "__main__":
    main()
