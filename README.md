# LeadGen (FastAPI + MongoDB)

## Requirements
- Python 3.12+
- MongoDB (Atlas or local)

## Environment variables
Create a `.env` file in the project root:

- **`MONGO_URL`**: Mongo connection string
- **`PLACES_API`**: Google Places API endpoint (example: `https://places.googleapis.com/v1/places:searchText`)
- **`PLACES_API_KEY`**: Google Places API key (used if not found in DB credentials)
- **`FIELDMASK`**: field mask for Places API response
- **`JWT_SECRET`**: secret key used to sign JWT tokens
- **`JWT_ALGORITHM`**: JWT signing algorithm (example: `HS256`)
- **`JWT_EXPIRATION`**: token expiry duration in seconds (example: `86400` for 24 hours)

> The `.env` file is loaded via `python-dotenv` at startup. All environment variables must be present or auth will fail.

## Run locally

Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

Start the API:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

API will be available at `http://localhost:8000`.

## Run with Docker (reload + volume mount)

```bash
docker compose up --build
```

- Code changes are applied instantly via volume mount.
- `.env` changes trigger reload (uvicorn reload includes `.env`).

## API

### POST `/register`
Registers a new user. Fails if username or email already exists.

Request body:
```json
{
  "username": "john",
  "email": "john@example.com",
  "password": "secret123"
}
```

Validation rules:
- `username`: 3–50 characters
- `email`: must be a valid email format
- `password`: 6–128 characters

### POST `/login`
Authenticates a user and returns a JWT token. Accepts either `username` or `email` along with `password`.

Request body:
```json
{
  "email": "john@example.com",
  "password": "secret123"
}
```

Response:
```json
{
  "message": "Login successful",
  "username": "john",
  "email": "john@example.com",
  "token": "<jwt>"
}
```

### POST `/generate-lead`
Generates leads from Google Places and stores them in MongoDB (`generated_leads`).

Example:

```bash
curl -X POST "http://localhost:8000/generate-lead" \
  -H "Content-Type: application/json" \
  -d '{"name":"dentist","location":"San Francisco","sector":"healthcare"}'
```

### GET `/leads`
Returns generated leads with:
- optional text search across `name`, `phone_number`, `address`, `website`
- optional rating range filter (`min_rating`, `max_rating`)
- pagination (`skip`, `limit`)

Examples:

```bash
# default: first 20
curl "http://localhost:8000/leads"

# search
curl "http://localhost:8000/leads?search=clinic"

# rating range
curl "http://localhost:8000/leads?min_rating=4.2&max_rating=4.8"

# search + rating + pagination
curl "http://localhost:8000/leads?search=clinic&min_rating=4.2&skip=20&limit=20"
```

Response shape:

```json
{
  "items": [],
  "total": 0,
  "skip": 0,
  "limit": 20,
  "page": 0,
  "total_pages": 0
}
```

