# Endpoints: Launch Map

## GET /options  (already done)

`{"orbits": [...], "launch_sites": [...]}`

## POST /predict  (step 5)

Request: one mission.

```json
{"payload_mass_kg": 5500, "orbit": "GTO", "launch_site": "CCAFS SLC 40", "block": 5,
 "reused": true, "flights": 3, "grid_fins": true, "legs": true}
```

Answer (200):

```json
{"lands": true, "probability": 0.87, "certainty": "high", "price_usd_million": 73.0,
 "price_basis": "p x reused price + (1 - p) x other price", "price_note": null}
```

- Wrong input: status 422, `{"error": "invalid_input", "fields": {"payload_mass_kg": "must be a number above 0"}}`
- `predict` raises `FileNotFoundError`: status 503, `{"error": "no_model", "message": "No model is trained yet."}`
- No price file: `price_usd_million` is `null` and `price_note` says why.

## GET /metrics  (step 5)

The content of `models/metrics.json`. If the file does not exist: `{"note": "No model has been trained yet."}`

# Step 6: your dashboard

## GET /sites

One entry for each launch site. Read the table with `load_launches(clean_path)`.

```json
{"sites": [{"name": "KSC LC 39A", "latitude": 28.61, "longitude": -80.6, "launches": 22, "landed": 17}]}
```

## GET /launches?site=...&orbit=...

Both filters are optional. Without them, every launch.

```json
{"launches": [{"date": "2020-11-05", "site": "CCAFS SLC 40", "orbit": "MEO", "payload_mass_kg": 3681.0,
               "landed": 1, "latitude": 28.56, "longitude": -80.57}]}
```

JSON needs plain Python numbers: wrap pandas results in `int()` or `float()`.
