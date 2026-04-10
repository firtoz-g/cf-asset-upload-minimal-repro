# Cloudflare Workers Asset Upload Failure — Minimal Reproduction

Demonstrates a bug where the Cloudflare Workers asset upload API (`/workers/assets/upload?base64=true`) fails with `[code: -1]` for files approximately 15 MB and larger.

## Prerequisites

- Node.js
- A Cloudflare account with `wrangler` authenticated (`npx wrangler login`)

## Reproduction steps

1. Clone this repo:

   ```bash
   git clone git@github.com:firtoz-g/cf-asset-upload-minimal-repro.git
   cd cf-asset-upload-minimal-repro
   ```

2. Generate a test asset (e.g. 17 MB):

   ```bash
   python3 generate-asset.py 17
   ```

3. Deploy:

   ```bash
   npx wrangler@latest deploy
   ```

4. Observe the upload failure:

   ```
   🌀 Found 1 new or modified static asset to upload. Proceeding with upload...
   + /big-asset.js
   Asset upload failed. Retrying...
    APIError: A request to the Cloudflare API (/accounts/REDACTED/workers/assets/upload?base64=true) failed.
   [retries 5 times, then fails]
     An unknown error has occurred. [code: -1]
   ```

## Try different sizes

```bash
python3 generate-asset.py 10    # ~10 MB — succeeds
python3 generate-asset.py 14    # ~14 MB — intermittent
python3 generate-asset.py 15    # ~15 MB — fails
python3 generate-asset.py 17    # ~17 MB — fails
python3 generate-asset.py 20    # ~20 MB — fails
```

Run `npx wrangler@latest deploy` after each to test. The upload uses `?base64=true`, so the actual payload over the wire is ~33% larger than the raw file size.

## Observed behaviour

| File size (raw) | ~Base64 over wire | Result |
|---|---|---|
| 10 MB | ~13.3 MB | Success |
| 14 MB | ~18.7 MB | Intermittent |
| 15 MB | ~20 MB | Fail |
| 16 MB | ~21.3 MB | Fail |
| 17 MB | ~22.7 MB | Fail |
| 20 MB | ~26.7 MB | Fail |

## Environment

- **Wrangler:** 4.81.1 (also reproduced on 4.59.2)
- **OS:** macOS
- **Date first observed:** April 10, 2026
- The same account was successfully uploading ~23 MB assets as recently as April 9, 2026
