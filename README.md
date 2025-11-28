# Trip Planner - Delhi (Gemini Structured Outputs Demo)

A simple Python script that uses Google's Gemini API to generate structured travel itineraries for Delhi with weather and AQI advice.

## Features

- ✅ Structured JSON output using Pydantic schemas
- ✅ Day-by-day itinerary with places, durations, and tips
- ✅ Weather forecast and clothing suggestions
- ✅ Air Quality Index (AQI) warnings
- ✅ Mock mode for testing without API key
- ✅ Command-line interface

## Tech Stack

- **Python 3.8+**
- **Google Gemini API** (via `google-genai`)
- **Pydantic** for schema validation

## Setup

### 1. Install Dependencies

```bash
cd trip-planner
pip install -r requirements.txt
```

### 2. Get Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com/apikey)
2. Create a new API key
3. Copy the key

### 3. Set Environment Variable

**Windows (PowerShell):**
```powershell
$env:GEMINI_API_KEY="your_api_key_here"
```

**Windows (CMD):**
```cmd
set GEMINI_API_KEY=your_api_key_here
```

**Linux/Mac:**
```bash
export GEMINI_API_KEY="your_api_key_here"
```

Or create a `.env` file (copy from `env.example`):
```
GEMINI_API_KEY=your_api_key_here
USE_MOCK=false
```

## Usage

### Basic Usage (Delhi, 3 days, 3 travelers)

```bash
python generate_trip.py --city "New Delhi" --start-date 2025-12-20 --end-date 2025-12-22 --travelers 3
```

### With Custom Preferences

```bash
python generate_trip.py --city "New Delhi" --start-date 2025-12-20 --end-date 2025-12-22 --travelers 2 --preferences heritage food nightlife
```

### Using Mock Mode (No API Key Required)

```bash
python generate_trip.py --city "New Delhi" --start-date 2025-12-20 --end-date 2025-12-22 --travelers 3 --mock
```

Or set environment variable:
```bash
$env:USE_MOCK="true"
python generate_trip.py --city "New Delhi" --start-date 2025-12-20 --end-date 2025-12-22 --travelers 3
```

### Save Output to File

```bash
python generate_trip.py --city "New Delhi" --start-date 2025-12-20 --end-date 2025-12-22 --travelers 3 --output trip_plan.json
```

### All Options

```bash
python generate_trip.py --help
```

## Example Output

The script generates a structured JSON with:
- **Itinerary**: Day-by-day plan with places, categories, durations, best times, and notes
- **Weather Advice**: Forecast summary, clothing suggestions, AQI warnings
- **Logistics**: Transport suggestions
- **Budget**: Estimated cost per person

## Project Structure

```
trip-planner/
├── schema.py              # Pydantic models for structured output
├── gemini_client.py       # Gemini API client wrapper + mock
├── generate_trip.py       # Main script
├── sample_response.json   # Sample output (used in mock mode)
├── requirements.txt       # Python dependencies
├── env.example            # Environment variables template
└── README.md              # This file
```

## How It Works

1. **Schema Definition**: Uses Pydantic models to define the expected JSON structure
2. **Prompt Engineering**: Builds a detailed prompt with user preferences
3. **Structured Output**: Gemini API returns JSON matching the schema
4. **Validation**: Pydantic validates the response
5. **Output**: Pretty-prints the itinerary or saves to file

## Key Features Explained

### Structured Outputs
The script uses Gemini's `response_json_schema` feature to ensure the API returns valid, parseable JSON that matches our Pydantic schema exactly.

### Mock Mode
For testing or demos without an API key, set `USE_MOCK=true` or use `--mock` flag. It returns `sample_response.json`.

### Weather & AQI
The prompt instructs Gemini to include weather forecasts and air quality warnings, which are important for Delhi due to pollution concerns.

## Troubleshooting

### "GEMINI_API_KEY not found"
- Make sure you've set the environment variable or created a `.env` file
- Check that the API key is valid

### "google-genai package not installed"
```bash
pip install google-genai
```

### "Failed to validate response"
- The API might have returned invalid JSON
- Check your API key and internet connection
- Try using `--mock` to test with sample data

## Next Steps / Future Improvements

- [ ] Add FastAPI backend for web interface
- [ ] Integrate real-time weather API
- [ ] Add distance/route optimization
- [ ] Export to PDF
- [ ] Add ticket booking links
- [ ] Support multiple cities

## License

MIT

