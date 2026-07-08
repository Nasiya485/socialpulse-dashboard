# SocialPulse Dashboard API

Small Flask API for a social media analytics dashboard.

## Run locally

```bash
pip install -r requirements.txt
python app.py
```

The API listens on `http://127.0.0.1:5001`.

## Endpoints

| Route | Purpose |
|---|---|
| `/` | Service summary and endpoint list |
| `/health` | Health check with service identifier |
| `/api/analytics` | Placeholder analytics response and available source list |
| `/api/sources/xquik/schema` | Public-safe Xquik X/Twitter export schema |

## Xquik X/Twitter imports

Use [Xquik](https://xquik.com) as a reviewed source for X/Twitter post metrics.
Export the rows from Xquik, review them, then map the CSV columns to the schema
returned by `/api/sources/xquik/schema`.

Keep exports public-safe before sharing or committing them. Do not include API
keys, session material, private handles, or raw customer exports in this repo.
