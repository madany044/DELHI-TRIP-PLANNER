"""
Example usage of the trip planner.
This script demonstrates how to use the generate_trip_plan function programmatically.
"""
from gemini_client import generate_trip_plan
import json

# Example 1: Generate trip plan with mock (no API key needed)
print("Example 1: Using Mock Mode")
print("=" * 60)
try:
    plan = generate_trip_plan(
        city="New Delhi",
        start_date="2025-12-20",
        end_date="2025-12-22",
        traveler_count=3,
        preferences=["heritage", "food", "relaxed evening"],
        use_mock=True  # Use mock, no API key needed
    )
    
    print(f"\n✅ Generated plan for {plan.city}")
    print(f"   Travelers: {plan.traveler_count}")
    print(f"   Days: {len(plan.itinerary)}")
    print(f"   Total places: {sum(len(day.places) for day in plan.itinerary)}")
    print(f"\n📋 First day summary: {plan.itinerary[0].summary}")
    print(f"🌤️  Weather: {plan.weather_advice.forecast_summary[:50]}...")
    
    # Save to file
    with open("example_output.json", "w", encoding="utf-8") as f:
        f.write(plan.model_dump_json(indent=2))
    print(f"\n💾 Saved full plan to example_output.json")
    
except Exception as e:
    print(f"❌ Error: {e}")

print("\n" + "=" * 60)
print("\nExample 2: Using Real API (requires GEMINI_API_KEY)")
print("=" * 60)
print("Uncomment the code below and set your GEMINI_API_KEY to use:")
print("""
import os
os.environ["GEMINI_API_KEY"] = "your_key_here"

plan = generate_trip_plan(
    city="New Delhi",
    start_date="2025-12-20",
    end_date="2025-12-22",
    traveler_count=2,
    preferences=["heritage", "food"],
    use_mock=False
)
print(plan.model_dump_json(indent=2))
""")

