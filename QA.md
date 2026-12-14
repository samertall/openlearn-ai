# QA status — MVP 0.1.0

## Verified in this environment

Chromium/Playwright with the self-contained HTML injected into a browser page, using an in-memory localStorage test double because file and localhost navigation are blocked by the environment's browser policy.

- Home, library, lesson, tutor, progress and language navigation.
- Required quiz answers, incorrect/correct scoring, immediate feedback and completion count.
- Progress serialization and reset against the storage test double.
- Rule-based English and Arabic study helper responses; input displayed as escaped text rather than HTML.
- Arabic RTL and desktop/mobile layouts at 1440px and 390px.
- Friendly fallback when WebGPU is unavailable.
- No uncaught page errors during these checks.

## Not verified end to end

- Real-origin localStorage persistence across browser reloads; browser download/export behavior.
- Actual service-worker registration, caching and offline reload.
- External WebLLM CDN import, model artifact downloads, real GPU inference and Arabic model output.
- Public GitHub Pages deployment, performance on low-resource devices, formal accessibility audit, educational efficacy, or child-safety/security review.

Run `tests/smoke.py` from a normal local environment with Playwright and Chromium installed to test the core app over HTTP. Test the optional model manually on a supported WebGPU browser after deploying. `tests/injected_smoke.py` reproduces the partial verification described above.
