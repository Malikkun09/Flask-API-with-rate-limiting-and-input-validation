# Flask API with Rate Limiting and Input Validation

A minimal Flask API with:

- Request rate limiting using Flask-Limiter
- JSON input validation using Marshmallow
- Simple health check endpoint
- Example POST endpoint with structured validation errors

## Endpoints

### `GET /health`
Returns the API health status.

### `POST /api/contact`
Accepts a JSON payload in this format:

```json
{
  "name": "Jane Doe",
  "email": "jane@example.com",
  "message": "I would like to know more about your service.",
  "priority": "normal"
}
```

Validation rules:

- `name`: required string, 2 to 100 characters
- `email`: required valid email address
- `message`: required string, 10 to 1000 characters
- `priority`: optional, one of `low`, `normal`, `high`

Rate limits:

- Global default: `100 per hour`, `20 per minute`
- `POST /api/contact`: `5 per minute`

## Setup

1. Create a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the app:

   ```bash
   python3 app.py
   ```

The API will be available at `http://127.0.0.1:5000`.

## Notes

The project uses in-memory rate-limit storage, which is fine for local development. For production, use a persistent backend such as Redis.
