# OpenLearn AI

**Open intelligence. Education without barriers.**

An independent early-stage prototype led by Samer Tallauze, Amman, Jordan. The goal is to explore accessible, privacy-first learning for Arabic- and English-speaking communities using open technologies. This is a proof of concept, not a production LMS, validated learning intervention, or child-safety-certified product.

## Try the MVP

Open `index.html` directly for the self-contained core learning experience. For service-worker caching and experimental AI, serve the directory from localhost or HTTPS:

```sh
python -m http.server 8000
```

Visit `http://localhost:8000/`. No build process, API key, account or paid backend is required for the core experience.

## Implemented

- Three learning paths, six original bilingual lessons and twelve quiz questions.
- English/Arabic interface and lesson text, including right-to-left layout.
- Immediate quiz feedback; full marks complete a lesson. Best scores and language preferences are stored locally, with progress export and reset.
- A rule-based offline study helper retrieves explanations from bundled lessons. It is not a generative model.
- Opt-in experimental generative tutoring via WebLLM and Qwen2.5-0.5B-Instruct-q4f16_1-MLC. Model loading and inference have an explicit fallback to the study helper.
- Core app assets cached by a service worker after the first successful visit on HTTPS or localhost. Offline behavior depends on browser storage and caching permissions.
- Responsive interface, keyboard focus states, semantic controls, progress indicators and reduced-motion support. A formal accessibility audit has not yet been performed.

## Optional local generative AI

Go to **AI tutor > Enable local AI**. This imports WebLLM 0.2.89 from jsDelivr's ESM CDN and downloads the model artifacts from the upstream runtime's configured hosts. A compatible WebGPU browser, sufficient memory, storage and internet access for the initial download are required. Prompts are passed to the local model runtime, not to an application inference server. The model can generate incorrect or inappropriate responses; this feature is experimental and should not be used unsupervised by children. No claims are made about model accuracy, Arabic quality, or speed on low-resource devices. The core app works without enabling it.

References:
- WebLLM: https://github.com/mlc-ai/web-llm
- Model configuration: https://github.com/mlc-ai/web-llm/blob/main/src/config.ts
- Upstream model: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct

## Public deployment (GitHub Pages)

- Public source: https://github.com/samertall/openlearn-ai
- Intended demo: https://samertall.github.io/openlearn-ai/ (requires GitHub Pages activation and verification).

To enable Pages, open the repository's **Settings > Pages**, select **Deploy from a branch**, then `main` and `/(root)`, and save. After deployment, verify the site in a private window and test the language switch, lesson quiz and helper.

For local development, clone this repository and serve it with `python -m http.server 8000`. No build step is required.

## Privacy and security

No application server, tracking scripts or account system. Best scores and language preference are persisted in localStorage; chat messages are kept in memory only. Optional AI imports third-party code and downloads model files; hosting/CDN providers may log ordinary network metadata. Avoid sensitive personal information. Clearing browser site data removes local progress and cached files. A security review of dependencies and child safety controls is required before real-world deployment with minors.

## Source structure

- `index.html` — all UI, styles, translation strings, lesson content, quiz logic, local persistence, and optional WebLLM integration.
- `sw.js` — core offline caching.
- `manifest.webmanifest` and `icon.svg` — web app metadata and original icon.
- `tests/smoke.py` — browser smoke checks using Playwright and Chromium.
- `LICENSE` — MIT license for the original source and bundled lesson text, for the original project; external model/runtime licenses are separate.

## Roadmap

1. Refine Arabic content with educator review, validate the experience with adult test users and benchmark low-resource devices.
2. Add educator authoring, structured content files and import/export; improve accessibility and offline updates.
3. Evaluate local-model quality and safety; add stronger guardrails and independent privacy/security reviews.
4. Release documented contribution and governance processes, and pursue partner-led pilots only after appropriate approvals.

## Project lead

Samer Tallauze — Product Design & Engineering, Amman, Jordan. https://samertall.com/

No school partnership, deployed service, funding award, active community or learning outcome is claimed by this initial prototype.

## Verification status

See `QA.md` for verified core UI flows and remaining checks. The restricted build environment permitted injected-HTML browser tests with a localStorage test double, but blocked local HTTP navigation. Service-worker caching, actual persistent storage, file export, and generative inference have not been verified end to end. The source repository is public. GitHub Pages deployment and live browser verification remain pending.
