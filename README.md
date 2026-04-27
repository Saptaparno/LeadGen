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

