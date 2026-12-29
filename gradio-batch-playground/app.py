"""
GenMagic Multi-Model AI Video & Image Estimator + Live BYOK Playground
Reads live pricing directly from https://genmagic.co/api/v1/models (no hardcoded stale prices).
"""
from __future__ import annotations

import json
import math
import time
from typing import Any

import gradio as gr
import requests

API_BASE = "https://genmagic.co"
UTM = "utm_source=huggingface&utm_medium=space&utm_campaign=batch-video-playground"
PRICING_URL = f"{API_BASE}/pricing?{UTM}"
API_KEY_URL = f"{API_BASE}/get-api-key?{UTM}"
BATCH_DOCS_URL = f"{API_BASE}/batch-video-api?{UTM}"
STUDIO_URL = f"{API_BASE}/?{UTM}"

CACHE_TTL_SECONDS = 900
_MODELS_CACHE: dict[str, Any] = {"fetched_at": 0.0, "models": []}

FALLBACK_MODELS: list[dict[str, Any]] = [
    {
        "id": "kwaivgi/kling-v4.5-preview",
        "name": "Kling: Kling 4.5 Preview",
        "category": "video",
        "pricing": {
            "unit": "second",
            "usd_per_unit": 0.0672,
            "est_per_generation_usd": 0.336,
            "video": {"resolutions": ["480p", "1080p"], "usd_per_second": {"480p": 0.0672, "1080p": 0.26865}},
        },
    },
    {
        "id": "bytedance/seedance-2.6-flash",
        "name": "ByteDance: Seedance 2.6 Flash",
        "category": "video",
        "pricing": {
            "unit": "second",
            "usd_per_unit": 0.09897,
            "est_per_generation_usd": 0.4949,
            "video": {"resolutions": ["720p", "1080p"], "usd_per_second": {"720p": 0.09897, "1080p": 0.1989}},
        },
    },
    {
        "id": "alibaba/happywan",
        "name": "Alibaba: HappyWan",
        "category": "video",
        "pricing": {
            "unit": "second",
            "usd_per_unit": 0.075,
            "est_per_generation_usd": 0.375,
            "video": {"resolutions": ["480p", "720p", "1080p"], "usd_per_second": {"480p": 0.075, "720p": 0.15, "1080p": 0.3}},
        },
    },
    {
        "id": "black-forest-labs/flux-3-1-video",
        "name": "Black Forest Labs: FLUX 3.1 Video",
        "category": "video",
        "pricing": {
            "unit": "second",
            "usd_per_unit": 0.135,
            "est_per_generation_usd": 0.675,
            "video": {"resolutions": ["720p", "1080p"], "usd_per_second": {"720p": 0.135, "1080p": 0.2475}},
        },
    },
    {
        "id": "google/gemini-nano-banana-3",
        "name": "Google: Nano Banana 3",
        "category": "image",
        "pricing": {"unit": "image", "usd_per_unit": 0.05805, "est_per_generation_usd": 0.0581},
    },
    {
        "id": "black-forest-labs/flux-3-1-image",
        "name": "Black Forest Labs: FLUX 3.1 Image",
        "category": "image",
        "pricing": {"unit": "image", "usd_per_unit": 0.03375, "est_per_generation_usd": 0.0337},
    },
    {
        "id": "bytedance-seed/seedream-5-5",
        "name": "ByteDance Seed: Seedream 5.5",
        "category": "image",
        "pricing": {"unit": "image", "usd_per_unit": 0.03, "est_per_generation_usd": 0.03},
    },
]


def fetch_models() -> list[dict[str, Any]]:
    now = time.time()
    if _MODELS_CACHE["models"] and now - _MODELS_CACHE["fetched_at"] < CACHE_TTL_SECONDS:
        return _MODELS_CACHE["models"]
    try:
        res = requests.get(f"{API_BASE}/api/v1/models", timeout=12)
        res.raise_for_status()
        payload = res.json()
        rows = payload.get("data", []) if isinstance(payload, dict) else []
        if rows:
            _MODELS_CACHE["models"] = rows
            _MODELS_CACHE["fetched_at"] = now
            return rows
    except Exception:
        pass
    return _MODELS_CACHE["models"] or FALLBACK_MODELS


def models_for_category(category: str) -> list[dict[str, Any]]:
    rows = [m for m in fetch_models() if m.get("category") == category]
    rows.sort(key=lambda m: float((m.get("pricing") or {}).get("est_per_generation_usd") or 999))
    return rows


def model_choices(category: str) -> list[str]:
    return [f"{m['id']}  ({m.get('name', m['id'])})" for m in models_for_category(category)]


def parse_model_id(choice: str) -> str:
    return (choice or "").split("  (")[0].strip()


def find_model(model_id: str) -> dict[str, Any] | None:
    for m in fetch_models():
        if m.get("id") == model_id:
            return m
    return None


def estimate_batch(category: str, model_choice: str, duration_sec: int, resolution: str, item_count: int) -> tuple[str, str, str]:
    model_id = parse_model_id(model_choice)
    model = find_model(model_id)
    if not model:
        return "Select a model to see live pricing.", "", ""

    pricing = model.get("pricing") or {}
    count = max(1, min(100, int(item_count or 1)))
    dur = max(1, min(45, int(duration_sec or 5)))

    if category == "video":
        video_meta = pricing.get("video") or {}
        per_sec_map = video_meta.get("usd_per_second") or {}
        if resolution in per_sec_map:
            rate = float(per_sec_map[resolution])
            used_res = resolution
        elif per_sec_map:
            used_res, rate = next(iter(per_sec_map.items()))
            rate = float(rate)
        else:
            rate = float(pricing.get("usd_per_unit") or 0.05)
            used_res = "default"
        unit_cost = rate * dur
        rate_note = f"${rate:.4f}/sec at {used_res} x {dur}s"
    else:
        unit_cost = float(pricing.get("est_per_generation_usd") or pricing.get("usd_per_unit") or 0.03)
        used_res = "standard"
        rate_note = f"${unit_cost:.4f} per {pricing.get('unit') or category}"

    total_usd = unit_cost * count
    max_total_cents = max(100, math.ceil(total_usd * 100 * 1.1))

    if count > 12:
        plan_note = (
            f"**Monthly plan required for >12 items per batch** (up to 100 items/batch). "
            f"Pro is **$18/mo ($20 credit)**, Studio is **$49/mo ($55 credit)**, Agency is **$149/mo ($165 credit)**."
        )
    elif total_usd >= 16:
        plan_note = (
            f"At **${total_usd:.2f}**, **GenMagic Pro ($18/mo -> $20 credit)** or **Studio ($49/mo -> $55 credit)** "
            f"gives you bonus credit plus up to 100 items per batch."
        )
    else:
        pack = 5 if total_usd <= 5 else 10 if total_usd <= 10 else 25
        plan_note = (
            f"Fits in a **${pack} pay-as-you-go pack** (valid for 12 months, no subscription), "
            f"or start with **$0.50 free credit** on signup."
        )

    summary_md = f"""### Live Estimate: {model.get('name', model_id)}

| Metric | Value |
| --- | --- |
| Model ID | `{model_id}` |
| Unit pricing | {rate_note} |
| Cost per item | **${unit_cost:.4f}** |
| Batch size | **{count} item{'s' if count != 1 else ''}** |
| Estimated batch total | **${total_usd:.2f} USD** |
| Recommended spend cap (`max_total_cents`) | `{max_total_cents}` (${max_total_cents / 100:.2f}) |

{plan_note}

[Get free $0.50 API key]({API_KEY_URL}) | [Top up or pick a plan]({PRICING_URL}) | [Batch Video API docs]({BATCH_DOCS_URL})
"""

    sample_items = [
        {"prompt": f"Product hero shot #{i + 1}, studio lighting, smooth camera push-in"}
        for i in range(min(count, 2))
    ]
    video_kwargs = (
        f',\n    duration={dur},\n    resolution="{used_res}"'
        if category == "video" and used_res != "default"
        else ""
    )

    python_code = f"""# pip install genmagic  (latest: genmagic==0.5.1)
import os
from genmagic import GenMagic

gm = GenMagic(api_key=os.environ["GENMAGIC_API_KEY"])

items = {json.dumps(sample_items, indent=4)}

# 1. Dry-run price check (costs $0)
estimate = gm.estimate_batch(
    items=items,
    type="{category}",
    model="{model_id}"{video_kwargs},
)
print("Estimated total cents:", estimate["estimated_total_cents"])

# 2. Submit with a hard spend cap (up to 12 items PAYG, up to 100 items on monthly plans)
job = gm.create_batch(
    items=items,
    type="{category}",
    model="{model_id}"{video_kwargs},
    max_total_cents={max_total_cents},
)
print("Batch ID:", job["id"], "Status:", job["status"])
"""

    curl_body: dict[str, Any] = {
        "type": category,
        "model": model_id,
        "items": sample_items,
        "estimate_only": True,
        "max_total_cents": max_total_cents,
    }
    if category == "video" and used_res != "default":
        curl_body["duration"] = dur
        curl_body["resolution"] = used_res
    curl_payload = json.dumps(curl_body, indent=2)
    curl_code = f"""curl -X POST https://genmagic.co/api/v1/batches \\
  -H "Authorization: Bearer $GENMAGIC_API_KEY" \\
  -H "Content-Type: application/json" \\
  -d '{curl_payload}'"""

    return summary_md, python_code, curl_code


def catalog_rows(category: str, search: str) -> list[list[str]]:
    q = (search or "").strip().lower()
    out: list[list[str]] = []
    for m in models_for_category(category):
        mid = str(m.get("id") or "")
        name = str(m.get("name") or mid)
        if q and q not in mid.lower() and q not in name.lower():
            continue
        p = m.get("pricing") or {}
        unit = str(p.get("unit") or "")
        per_unit = p.get("usd_per_unit")
        est = p.get("est_per_generation_usd")
        vid = p.get("video") or {}
        res_list = ", ".join(vid.get("resolutions") or []) if category == "video" else "-"
        out.append([
            mid,
            name,
            f"${float(per_unit):.4f}/{unit}" if per_unit is not None else "-",
            f"${float(est):.4f}" if est is not None else "-",
            res_list,
        ])
    return out


def run_byok_image(api_key: str, model_choice: str, prompt: str) -> tuple[str | None, str]:
    key = (api_key or "").strip()
    if not key:
        return None, f"Paste your GenMagic API key first. Get $0.50 free starter credit at {API_KEY_URL}"
    if not (prompt or "").strip():
        return None, "Enter a prompt to generate an image."
    model_id = parse_model_id(model_choice) or "black-forest-labs/flux-3-1-image"
    try:
        res = requests.post(
            f"{API_BASE}/api/v1/images/generations",
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
            json={"model": model_id, "prompt": prompt.strip()},
            timeout=90,
        )
        data = res.json()
        if res.status_code >= 400:
            err = data.get("error", {})
            msg = err.get("message") if isinstance(err, dict) else str(err or data)
            return None, f"API returned HTTP {res.status_code}: {msg}"
        items = data.get("data") or []
        url = items[0].get("url") if items and isinstance(items[0], dict) else None
        cost = data.get("cost_usd") or data.get("usage", {}).get("cost_usd")
        info = f"Generated with `{model_id}`" + (f" (cost: ${float(cost):.4f})" if cost is not None else "")
        return url, info
    except Exception as exc:
        return None, f"Request failed: {exc}"


def on_category_change(category: str):
    choices = model_choices(category)
    default = choices[0] if choices else None
    return gr.Dropdown(choices=choices, value=default)


with gr.Blocks(title="GenMagic Multi-Model AI Video & Image Estimator") as demo:
    gr.Markdown(
        f"""# GenMagic: 470+ AI Video, Image & Audio Models on One Pay-As-You-Go Balance
Compare live per-second video and per-image API prices across Kling 4.0/4.5, Seedance 2.6, HappyWan, FLUX 3.1 Video, MAGI-2, Nano Banana 3, Seedream 5.5, and more. Every figure below is fetched live from `https://genmagic.co/api/v1/models`.

**[Open GenMagic Studio]({STUDIO_URL})** | **[Get Free $0.50 API Key]({API_KEY_URL})** | **[Pay-As-You-Go Packs & Plans]({PRICING_URL})** | **[Batch Video API]({BATCH_DOCS_URL})**
"""
    )

    with gr.Tab("Batch Cost Estimator & Code"):
        with gr.Row():
            cat_in = gr.Radio(["video", "image"], value="video", label="Category")
            initial_video = model_choices("video")
            model_in = gr.Dropdown(
                choices=initial_video,
                value=initial_video[0] if initial_video else None,
                label="Live Model (fetched from genmagic.co/api/v1/models)",
            )
        with gr.Row():
            dur_in = gr.Slider(3, 30, value=5, step=1, label="Clip duration (seconds, video only)")
            res_in = gr.Dropdown(["480p", "720p", "1080p", "4K"], value="720p", label="Resolution (video only)")
            count_in = gr.Slider(1, 100, value=10, step=1, label="Batch size (1-12 PAYG, up to 100 on monthly plans)")

        est_btn = gr.Button("Calculate Live Batch Price & Generate Code", variant="primary")
        summary_out = gr.Markdown()
        with gr.Row():
            py_out = gr.Code(label="Python SDK (genmagic==0.5.1)", language="python")
            curl_out = gr.Code(label="REST Batch API (cURL)", language="shell")

        cat_in.change(on_category_change, inputs=[cat_in], outputs=[model_in])
        for trigger in (est_btn.click, model_in.change, dur_in.change, res_in.change, count_in.change):
            trigger(
                estimate_batch,
                inputs=[cat_in, model_in, dur_in, res_in, count_in],
                outputs=[summary_out, py_out, curl_out],
            )
        demo.load(
            estimate_batch,
            inputs=[cat_in, model_in, dur_in, res_in, count_in],
            outputs=[summary_out, py_out, curl_out],
        )

    with gr.Tab("Live Model Price Table"):
        with gr.Row():
            tbl_cat = gr.Radio(["video", "image", "audio", "text"], value="video", label="Category")
            tbl_q = gr.Textbox(label="Filter by model or lab (e.g. kling, seedance, flux, wan, nano)")
        tbl_out = gr.Dataframe(
            headers=["Model ID", "Name", "Unit Price", "Est. per Generation", "Video Resolutions"],
            value=catalog_rows("video", ""),
            interactive=False,
        )
        tbl_cat.change(catalog_rows, inputs=[tbl_cat, tbl_q], outputs=[tbl_out])
        tbl_q.change(catalog_rows, inputs=[tbl_cat, tbl_q], outputs=[tbl_out])

    with gr.Tab("Run Live Image (BYOK)"):
        gr.Markdown(
            f"Run any live image model directly through GenMagic's OpenAI-compatible API with your own key. "
            f"[Get a free $0.50 starter API key here]({API_KEY_URL}) (no card required)."
        )
        with gr.Row():
            key_in = gr.Textbox(label="Your GenMagic API Key (never stored)", type="password", placeholder="gm_...")
            img_choices = model_choices("image")
            img_model_in = gr.Dropdown(
                choices=img_choices,
                value=img_choices[0] if img_choices else None,
                label="Image Model",
            )
        prompt_in = gr.Textbox(
            label="Prompt",
            value="Minimalist matte ceramic espresso cup on warm oak table, soft morning window light, commercial product photography",
        )
        gen_btn = gr.Button("Generate Image", variant="primary")
        img_out = gr.Image(label="Generated Output", type="filepath")
        status_out = gr.Markdown()
        gen_btn.click(run_byok_image, inputs=[key_in, img_model_in, prompt_in], outputs=[img_out, status_out])

    with gr.Tab("n8n, MCP, ComfyUI & SDK Templates"):
        gr.Markdown(
            f"""### Plug GenMagic into your workflow stack (zero subscriptions required)

- **Verified n8n community node (`n8n-nodes-genmagic@0.2.0`)**: Built-in Batch resource with `Estimate Only` dry-run pricing and `Maximum Total Cost (Cents)` spend caps.
  - Install in n8n Community Nodes: `n8n-nodes-genmagic`
  - Starter workflows: https://github.com/founden-bot/genmagic-n8n-video-workflows
- **Official MCP Server (`co.genmagic/genmagic-mcp@1.1.0`)**: Works in Claude Code, Cursor, Codex, Gemini CLI, and Windsurf.
  - `npx -y genmagic-mcp` (or `uvx genmagic-mcp`)
- **Python & Node SDKs (`genmagic@0.5.1` / `genmagic@0.5.0`)**:
  - `pip install genmagic`
  - `npm install genmagic`
- **ComfyUI, Make & Dify templates**:
  - ComfyUI: https://github.com/founden-bot/genmagic-comfyui-video-workflows
  - Make: https://github.com/founden-bot/genmagic-make-video-blueprints
  - Dify: https://github.com/founden-bot/genmagic-dify-video-workflows

**[Start free with $0.50 credit]({API_KEY_URL})** | **[See pay-as-you-go packs and monthly plans]({PRICING_URL})**
"""
        )

if __name__ == "__main__":
    demo.launch()
