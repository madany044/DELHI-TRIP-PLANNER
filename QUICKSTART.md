# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Set Your API Key (or use mock mode)
```powershell
# Windows PowerShell
$env:GEMINI_API_KEY="your_api_key_here"
```

Or use mock mode (no API key needed):
```powershell
$env:USE_MOCK="true"
```

### Step 3: Run the Script
```bash
# Basic usage
python generate_trip.py --city "New Delhi" --start-date 2025-12-20 --end-date 2025-12-22 --travelers 3

# With mock mode (no API key)
python generate_trip.py --city "New Delhi" --start-date 2025-12-20 --end-date 2025-12-22 --travelers 3 --mock

# Save to file
python generate_trip.py --city "New Delhi" --start-date 2025-12-20 --end-date 2025-12-22 --travelers 3 --output my_trip.json
```

## 📝 What You Get

The script generates a structured JSON with:
- ✅ Day-by-day itinerary
- ✅ Places with categories, durations, best times
- ✅ Weather forecast and clothing suggestions
- ✅ Air Quality Index (AQI) warnings
- ✅ Transport/logistics suggestions
- ✅ Estimated budget

## 🎯 Example Output Structure

```json
{
  "city": "New Delhi",
  "traveler_count": 3,
  "itinerary": [
    {
      "day": 1,
      "summary": "Old Delhi heritage + food walk",
      "places": [...]
    }
  ],
  "weather_advice": {
    "forecast_summary": "...",
    "clothing": [...],
    "aqi_warning": "..."
  }
}
```

## 🔧 Troubleshooting

**"GEMINI_API_KEY not found"**
- Set the environment variable or use `--mock` flag

**"google-genai package not installed"**
- Run: `pip install google-genai`

**Want to test without API key?**
- Use `--mock` flag or set `USE_MOCK=true`

## 📚 Files Overview

- `generate_trip.py` - Main script (run this!)
- `schema.py` - Data models (Pydantic)
- `gemini_client.py` - API client + mock
- `sample_response.json` - Example output
- `example_usage.py` - Programmatic usage example

