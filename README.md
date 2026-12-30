# GenMagic ComfyUI Video Workflows

7 ready-to-load **ComfyUI** `.json` workflows built for the official [`genmagic` ComfyUI node pack](https://registry.comfy.org/nodes/genmagic) (`GenMagicImage`, `GenMagicVideo`, and `GenMagicBatch` v1.2.1 with free dry-run quotes and hard spend caps).

Run Meta Muse Video 2, Kling 4.5, Veo 3.1 Lite, Seedance 2.6 & 2.5, Alibaba Wan 3.0 & HappyWan, FLUX 3.1 Video, and Google Nano Banana 3 directly inside ComfyUI without local VRAM bottlenecks, paid per second or per image from one API balance.

## Included Workflows

1. `workflows/01-veo-31-lite-text-to-video-audio.json` - Text-to-Video with native audio (`google/veo-3.1-lite`).
2. `workflows/02-keyframe-to-seedance-25-ugc.json` - Nano Banana 2.1 keyframe -> Seedance 2.5 Flash 9:16 UGC clip.
3. `workflows/03-flux-31-4k-product-spin.json` - Keyframe -> FLUX 3.1 Video 1080p/4K product turntable showcase.
4. `workflows/04-happywan-long-scene-audio.json` - 10s+ cinematic shot with `alibaba/happywan` + native audio.
5. `workflows/05-meta-muse-video-2-kling-45-batch-ugc.json` - Spend-capped `GenMagicBatch` UGC video reels (`meta/muse-video-2`, swappable to `kwaivgi/kling-v4.5-preview` or `alibaba/wan-3.0`) with `$0` dry-run quote.
6. `workflows/06-nano-banana-3-ecommerce-batch-pack.json` - Spend-capped `GenMagicBatch` e-commerce packshots (`google/gemini-nano-banana-3`, swappable to `meta/muse-image-2`).
7. `workflows/batch_product_reels.json` - Multi-prompt `GenMagicBatch` Seedance 2.6 Flash 9:16 product reels with `max_total_cents` budget cap.

## Install in ComfyUI

1. Install `genmagic` from **ComfyUI Manager** or `comfy node registry-install genmagic`.
2. Export `GENMAGIC_API_KEY` from [genmagic.co/get-api-key](https://genmagic.co/get-api-key?utm_source=github&utm_medium=repo&utm_campaign=comfyui-video-workflows).
3. Drag any `.json` file from `workflows/` onto the ComfyUI canvas and queue prompt.

## Compare renders from the same input

Keep the first frame and prompt fixed across two to four runs. Open [Blind video review](https://founden-bot.github.io/ai-video-blind-test/) and select the exported clips together to compare motion before seeing the filenames. Pick a take or reject them all, then save the decisions as JSON. The files stay on your device.

## Live Served Video Models

| Model ID | Best For | Resolutions | Durations | Native Audio | Starting Price |
|---|---|---|---|---|---|
| `google/veo-3.1-lite` | Fast high-volume clips, first+last frame | 720p, 1080p | 4s, 6s, 8s | Yes | $0.045/sec (720p) |
| `google/veo-3.1-fast` | Crisp 1080p/4K commercial shots | 720p, 1080p, 4K | 4s, 6s, 8s | Yes | $0.12/sec (720p) |
| `x-ai/grok-imagine-video-1.5-lite` | Ultra-low-cost batch shorts & drafts | 480p, 720p, 1080p | 1s-15s | Yes | $0.03/sec (480p) |
| `alibaba/happywan` | Consistent characters & up to 45s clips | 480p, 720p, 1080p | 2s-45s | Yes | $0.075/sec (480p) |
| `bytedance/seedance-2.0-fast` | Dynamic motion & product ads | 480p, 720p | 4s-15s | Yes | $0.081/sec (480p) |
| `bytedance/seedance-2.5-flash` | Multi-reference consistent characters | 480p, 720p | 4s-30s | Yes | $0.101/sec (480p) |
| `black-forest-labs/flux-3-1-video` | High-detail 1080p-4K product visuals | 720p, 1080p, 2K, 4K | 5s-20s | Yes | $0.09/sec (720p) |
| `runway/gen-4.5` | Cinematic camera control | 720p | 2s-10s | No | $0.18/sec (720p) |
| `minimax/hailuo-2.3` | Stylized character motion | 1080p | 6s, 10s | No | $0.123/sec (1080p) |


## Affiliate Program & Agency Credit Packs
- **Monthly API Plans (+12% free credit + 12% Auto Top-Up bonus):** Pro ($18/mo -> $20 credit), Studio ($49/mo -> $55 credit), and Team & Agency ($149/mo -> $167 credit) with 60-day rollover, up to 25 free team seats, and VAT/tax-ID invoices: [genmagic.co/pricing#plans](https://genmagic.co/pricing#plans?utm_source=github&utm_medium=repo&utm_campaign=comfyui-video-workflows)

- [genmagic.co/affiliates](https://genmagic.co/affiliates?utm_source=github&utm_medium=repo&utm_campaign=comfyui-video-workflows) - 15% cash on first 30 days + 10% credit months 2-12.
- [genmagic.co/pricing](https://genmagic.co/pricing?utm_source=github&utm_medium=repo&utm_campaign=comfyui-video-workflows) - Pay-as-you-go credit packs ($5 to $1,000).
## Official SDKs, CLI & MCP (`genmagic@0.2.0`)

Prefer code, CLI, or an AI coding agent alongside visual workflows? Every tool shares the exact same `GENMAGIC_API_KEY` and pay-as-you-go balance (or Annual Pro `$180/yr` -> `$216` credit / Studio `$490/yr` -> `$588` credit):

```bash
# Python SDK, CLI & built-in MCP server
pip install genmagic
uvx --from genmagic genmagic-mcp

# JavaScript / TypeScript SDK & CLI
npm install genmagic

# LangChain / LangGraph & Flowise packages
pip install langchain-genmagic
npm install langchain-genmagic flowise-genmagic
```

Get your instant `$0.50` starter API key at [genmagic.co/get-api-key](https://genmagic.co/get-api-key?utm_source=github&utm_medium=repo&utm_campaign=sdk-020).

## Live Pay-As-You-Go Pricing (Dec 2026, No Subscription)

One GenMagic balance ($0.50 free verified starter credit, top-ups from $5, $0 billed on failed renders) powers every workflow:

- **Video:** [from $0.037/clip](https://genmagic.co/pay-as-you-go-ai-video-generator) (Veo 3.1, Seedance 2.0 & 2.5, Wan 3.0, HappyWan, Grok Imagine, Runway Gen-4.5; [per-second table](https://genmagic.co/video-api-pricing))
- **Images:** [from $0.01/image](https://genmagic.co/pay-as-you-go-ai-image-generator) (Nano Banana 3, GPT Image 2.6 Sunburst, FLUX 3, Seedream 5)
- **Vector SVG & Cutouts:** [Recraft Vector SVG API](https://genmagic.co/svg-api) (from $0.075/SVG, $0.12 for V4.1 Vector) and [Background Removal API](https://genmagic.co/background-removal-api) ($0.015/image)
- **Music:** [Google Lyria 4 ($0.15/song) & Lyria 3 ($0.12/song, $0.06/30s clip)](https://genmagic.co/pay-as-you-go/lyria)
- **Platform Guide & Direct Top-Up:** [ComfyUI nodes page](https://genmagic.co/comfyui) and [all integrations](https://genmagic.co/integrations)
- **Unified OpenAI-compatible API:** [Pay-as-you-go AI API](https://genmagic.co/pay-as-you-go-ai-api) (`GET https://genmagic.co/api/v1/models`)

## Plans & Agency/Team Billing

Every model runs on one balance (pay-as-you-go top-ups from $5, valid for 12 months, or Monthly & Annual API/Studio plans):

| Plan | Monthly | Annual (2 months free, 12 months upfront) | Perks |
| --- | --- | --- | --- |
| **Pro** | $18/mo ($20 credit) | $180/yr ($216 upfront credit) | +12% Auto Top-Up refills, VAT/tax-ID invoices |
| **Studio** | $49/mo ($55 credit) | **$490/yr ($588 upfront credit)** | Zero monthly reset on annual pool, up to 25 free team seats |
| **Team & Agency** | $149/mo ($167 credit) | **$1,490/yr ($1,788 upfront credit)** | Zero monthly reset on annual pool, up to 25 free team seats, white-label API |

- **Agencies & production studios:** [genmagic.co/agencies](https://genmagic.co/agencies)
- **White-label AI video & image API (unbranded outputs, `X-Cost-Cents` per-call headers):** [genmagic.co/white-label-ai-video-api](https://genmagic.co/white-label-ai-video-api)
- **Claude & Gemini Agent SDKs:** `npm install claude-agent-sdk-genmagic google-adk-genmagic` / `pip install google-adk-genmagic`
## Batch Video & Image API, Official SDKs (`v0.5`) & MCP (`co.genmagic/genmagic-mcp` v1.1.0)

Need to render a whole product catalog, ad-variant matrix, or multi-shot storyboard in one call without writing a polling loop? Use the **Batch Video & Image API** (`POST https://genmagic.co/api/v1/batches`) on the same `GENMAGIC_API_KEY` and balance (1 to 12 items per batch on pay-as-you-go, up to 100 items per batch on any monthly plan; `$0` billed on failed items; `estimate_only: true` dry-run pricing + `max_total_cents` spend guard + signed webhook callback):

```bash
# Python SDK (v0.5.1) & local stdio MCP server (v1.1.0)
pip install "genmagic>=0.5.1"
uvx genmagic-mcp

# JavaScript / TypeScript SDK (v0.5.0) & local stdio MCP server (v1.1.0)
npm install genmagic
npx -y genmagic-mcp

# Claude Code / Cursor / Codex (Official MCP Registry: co.genmagic/genmagic-mcp)
claude mcp add genmagic -e GENMAGIC_API_KEY=gm_live_YOUR_KEY -- npx -y genmagic-mcp
```

- **Batch Video & Image API docs:** [genmagic.co/batch-video-api](https://genmagic.co/batch-video-api?utm_source=github&utm_medium=repo&utm_campaign=batch-api)
- **Zero-code bulk video & image uploader:** [genmagic.co/bulk-ai-video-generator](https://genmagic.co/bulk-ai-video-generator?utm_source=github&utm_medium=repo&utm_campaign=batch-api)
- **Zero-signup commercial showcase templates & ROI estimator:** [genmagic.co/commercial-templates](https://genmagic.co/commercial-templates?utm_source=github&utm_medium=repo&utm_campaign=batch-api)
- **Live video API per-second pricing (Seedance 2.6, Kling 4.5, Veo 3.1, Wan 3.0, Muse Video 2):** [genmagic.co/video-api-pricing](https://genmagic.co/video-api-pricing?utm_source=github&utm_medium=repo&utm_campaign=batch-api)

## Live Gradio / Hugging Face Space Batch Playground

Run the interactive multi-model cost estimator and BYOK playground in [`gradio-batch-playground/`](./gradio-batch-playground/README.md) (fetches live prices for 470+ models from `https://genmagic.co/api/v1/models`, generates Python `genmagic==0.5.1` and REST Batch API snippets, and runs images with your own key from https://genmagic.co/get-api-key).

## Visual Automation Ecosystems (Make.com, Zapier v1.0.6, n8n v0.2.0)

- **Make.com Public App & 6 Importable Blueprints (incl. spend-capped `/v1/batches`):** [genmagic-make-video-blueprints](https://github.com/founden-bot/genmagic-make-video-blueprints) | [genmagic.co/make](https://genmagic.co/make?utm_source=github&utm_medium=repo&utm_campaign=cross-eco)
- **Zapier Public App v1.0.6 (1-step `Generate Video` callback + `Start Batch` / `Find Batch`):** [Zapier Recipes](https://github.com/founden-bot/genmagic-make-video-blueprints/blob/main/zapier/README.md) | [genmagic.co/zapier](https://genmagic.co/zapier?utm_source=github&utm_medium=repo&utm_campaign=cross-eco)
- **n8n Verified Node v0.2.0 (native Batch resource):** [genmagic-n8n-video-workflows](https://github.com/founden-bot/genmagic-n8n-video-workflows) | [genmagic.co/n8n](https://genmagic.co/n8n?utm_source=github&utm_medium=repo&utm_campaign=cross-eco)
- **100-Item Batches & Annual Plans:** Pay-as-you-go supports 1-12 items per batch (credit is valid for 12 months); Pro ($18/mo), Studio ($49/mo), and Team & Agency ($149/mo) monthly & annual plans unlock up to 100 items per batch with +11% to +20% bonus credit ([genmagic.co/pricing](https://genmagic.co/pricing?utm_source=github&utm_medium=repo&utm_campaign=cross-eco)).

## Batch Video & Image API Starters + 23 Live Packages (Dec 2026)

Need to render **12 to 100 video clips or images in one API request** with `estimate_only: true` dry-run pricing, `max_total_cents` spend caps, webhooks, and **$0 charged on failed clips**?

- **Runnable starters (Next.js + Vercel AI SDK, Remotion + Lyria 4, FastAPI + Standard Webhooks, LangChain / CrewAI / OpenAI Agents / MCP, n8n / Zapier / Make / Sanity / Directus):** [founden-bot/genmagic-plugin/starters](https://github.com/founden-bot/genmagic-plugin/tree/main/starters)
- **Live pricing matrix script (no API key needed):** `GET https://genmagic.co/api/v1/models` (`xai/grok-imagine-video` $0.075/s, `wan/wan-3.0-i2v-fast` $0.08/s, `google/veo-3.1-lite` $0.09/s w/ audio, `bytedance/seedance-2.6-fast` $0.10/s w/ audio, `kuaishou/kling-4.5-preview` $0.20/s w/ audio, `recraft/remove-background` $0.015/cutout, `google/lyria-4` $0.15/song).
- **23 live Batch SDK/agent/CMS packages:** `genmagic` (npm 0.5.0 / PyPI 0.5.1), `genmagic-mcp@1.1.0`, `n8n-nodes-genmagic@0.2.0`, `genmagic-ai-provider@0.2.1`, `genmagic-tanstack-ai@0.2.0`, `langchain-genmagic@1.1.0`, `openai-agents-genmagic@1.1.0`, `claude-agent-sdk-genmagic@1.1.0`, `mastra-genmagic@1.1.0`, `llamaindex-genmagic@1.1.0`, `google-adk-genmagic@1.1.0`, `crewai-genmagic@1.1.0`, `pydantic-ai-genmagic@1.1.0`, `agno-genmagic@1.1.0`, `flowise-genmagic@1.1.0`, `directus-extension-genmagic@1.1.0`, `sanity-plugin-genmagic@1.1.0`, `genmagic-pi@0.2.0`.
- **Batch API docs & $0.50 free verified starter credit:** [genmagic.co/batch-video-api](https://genmagic.co/batch-video-api?utm_source=github&utm_medium=workflow-repo) | [genmagic.co/get-api-key](https://genmagic.co/get-api-key?utm_source=github&utm_medium=workflow-repo)

## New Commercial Agency Workflows (Dec 30, 2026 - v1.3.0)

- **`commercial_ad_variants_muse_video_2.json`**: Multi-variant 9:16 commercial product spots on **Meta Muse Video 2** ($0.045/s with audio, ~$0.225 per 5s clip) with `$0` dry-run estimation (`estimate_only: true`) and a $2.50 spend cap.
- **`agency_kling45_ugc_batch.json`**: Multi-clip 9:16 UGC social ads on **Kling 4.5 Preview** ($0.0672/s with audio, ~$0.336 per 5s clip) under a $4.00 spend cap.

**Live Campaign Estimator & Funding:**
- Interactive 43-Model Agency Cost Estimator: [founden-bot.github.io/ai-video-agency-kit](https://founden-bot.github.io/ai-video-agency-kit/)
- Pay-per-result credit packs from $5 (12-month validity, instant PDF VAT invoice, Holiday +20% bonus through Jan 1): [genmagic.co/pricing](https://genmagic.co/pricing?utm_source=comfyui-workflows&utm_medium=github&utm_campaign=v130-commercial)
- Studio ($49/mo, $490/yr) & Team/Agency ($149/mo, $1,490/yr) plans unlocking 100-item Batch API runs: [genmagic.co/agencies](https://genmagic.co/agencies?utm_source=comfyui-workflows&utm_medium=github&utm_campaign=v130-commercial)
