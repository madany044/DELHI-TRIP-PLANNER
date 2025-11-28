"""
Gemini API client wrapper with mock option for testing.
"""
import os
import json
from typing import Dict, Any
from schema import TravelPlan


def call_gemini(prompt: str, schema_json: Dict[str, Any], api_key: str = None) -> str:
    """
    Call Gemini API with structured output schema.
    
    Args:
        prompt: The prompt to send to Gemini
        schema_json: JSON schema from Pydantic model
        api_key: Gemini API key (if None, reads from GEMINI_API_KEY env var)
    
    Returns:
        JSON string response from Gemini
    """
    if api_key is None:
        api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found. Set it in environment or pass as argument.")
    
    try:
        from google import genai
        
        client = genai.Client(api_key=api_key)
        
        response = client.models.generate_content(
            model="gemini-2.0-flash-exp",  # or "gemini-2.5-flash" if available
            contents=prompt,
            config={
                "response_mime_type": "application/json",
                "response_json_schema": schema_json,
            },
        )
        
        return response.text
    
    except ImportError:
        raise ImportError("google-genai package not installed. Run: pip install google-genai")
    except Exception as e:
        raise Exception(f"Error calling Gemini API: {str(e)}")


def mock_generate(prompt: str, schema_json: Dict[str, Any]) -> str:
    """
    Mock function that returns sample_response.json for testing without API key.
    
    Args:
        prompt: The prompt (ignored in mock)
        schema_json: JSON schema (ignored in mock)
    
    Returns:
        JSON string from sample_response.json
    """
    import os
    current_dir = os.path.dirname(os.path.abspath(__file__))
    sample_file = os.path.join(current_dir, "sample_response.json")
    
    if not os.path.exists(sample_file):
        raise FileNotFoundError(f"sample_response.json not found at {sample_file}")
    
    with open(sample_file, "r", encoding="utf-8") as f:
        return f.read()


def generate_trip_plan(
    city: str,
    start_date: str = None,
    end_date: str = None,
    traveler_count: int = 1,
    preferences: list = None,
    use_mock: bool = None
) -> TravelPlan:
    """
    Generate a travel plan using Gemini API or mock.
    
    Args:
        city: Destination city (e.g., "New Delhi")
        start_date: Start date in YYYY-MM-DD format
        end_date: End date in YYYY-MM-DD format
        traveler_count: Number of travelers
        preferences: List of preferences (e.g., ["heritage", "food", "nightlife"])
        use_mock: If True, use mock. If None, checks USE_MOCK env var.
    
    Returns:
        TravelPlan Pydantic model instance
    """
    if preferences is None:
        preferences = ["heritage", "food"]
    
    if use_mock is None:
        use_mock = os.getenv("USE_MOCK", "false").lower() == "true"
    
    # Build prompt
    preferences_str = ", ".join(preferences) if preferences else "general sightseeing"
    date_info = ""
    if start_date and end_date:
        date_info = f" from {start_date} to {end_date}"
    elif start_date:
        date_info = f" starting on {start_date}"
    
    prompt = f"""You are a travel assistant. Output exactly one JSON object matching the schema I am sending. 

User: I have a holiday in {city}{date_info}. 
I'm traveling with {traveler_count} {'friend' if traveler_count == 2 else 'friends' if traveler_count > 2 else 'person'} (total {traveler_count} {'people' if traveler_count > 1 else 'person'}). 
I like: {preferences_str}.

Plan a day-by-day itinerary (sensible travel order), estimated duration for attractions, transport suggestions, and a short weather + air quality advisory for those dates with clothing suggestions. 

Return JSON matching the provided schema. Use short notes and realistic durations. If unsure, leave optional fields null. Do not output any extra text."""
    
    # Get schema JSON
    schema_json = TravelPlan.model_json_schema()
    
    # Generate response
    if use_mock:
        print("Using mock generator (no API call)...")
        response_text = mock_generate(prompt, schema_json)
    else:
        print("Calling Gemini API...")
        response_text = call_gemini(prompt, schema_json)
    
    # Validate and parse
    try:
        travel_plan = TravelPlan.model_validate_json(response_text)
        return travel_plan
    except Exception as e:
        raise ValueError(f"Failed to validate response: {str(e)}\nResponse: {response_text}")

