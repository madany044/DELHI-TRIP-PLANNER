"""
Main script to generate a trip plan to Delhi using Gemini API.
"""
import argparse
import json
from gemini_client import generate_trip_plan


def main():
    parser = argparse.ArgumentParser(description="Generate a trip plan using Gemini API")
    parser.add_argument("--city", default="New Delhi", help="Destination city (default: New Delhi)")
    parser.add_argument("--start-date", dest="start_date", help="Start date (YYYY-MM-DD)")
    parser.add_argument("--end-date", dest="end_date", help="End date (YYYY-MM-DD)")
    parser.add_argument("--travelers", type=int, default=1, help="Number of travelers (default: 1)")
    parser.add_argument("--preferences", nargs="+", default=["heritage", "food"], 
                       help="Preferences (e.g., heritage food nightlife)")
    parser.add_argument("--mock", action="store_true", help="Use mock generator instead of API")
    parser.add_argument("--output", help="Output file path (default: print to console)")
    
    args = parser.parse_args()
    
    try:
        # Generate trip plan
        travel_plan = generate_trip_plan(
            city=args.city,
            start_date=args.start_date,
            end_date=args.end_date,
            traveler_count=args.travelers,
            preferences=args.preferences,
            use_mock=args.mock
        )
        
        # Output result
        result_json = travel_plan.model_dump_json(indent=2)
        
        if args.output:
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(result_json)
            print(f"✅ Trip plan saved to {args.output}")
        else:
            print("\n" + "="*60)
            print("TRIP PLAN")
            print("="*60)
            print(result_json)
            print("="*60)
            
            # Pretty print summary
            print("\n📋 SUMMARY")
            print(f"City: {travel_plan.city}")
            print(f"Travelers: {travel_plan.traveler_count}")
            print(f"Dates: {travel_plan.start_date or 'Not specified'} to {travel_plan.end_date or 'Not specified'}")
            print(f"Preferences: {', '.join(travel_plan.preferences)}")
            if travel_plan.estimated_budget_per_person_in_inr:
                print(f"Estimated Budget: ₹{travel_plan.estimated_budget_per_person_in_inr} per person")
            
            print("\n🗺️  ITINERARY")
            for day_plan in travel_plan.itinerary:
                print(f"\nDay {day_plan.day}: {day_plan.summary or 'No summary'}")
                for place in day_plan.places:
                    duration = f" ({place.duration_minutes} min)" if place.duration_minutes else ""
                    time = f" - Best time: {place.best_time}" if place.best_time else ""
                    print(f"  • {place.name} [{place.category}]{duration}{time}")
                    if place.notes:
                        print(f"    💡 {place.notes}")
            
            print("\n🌤️  WEATHER ADVICE")
            print(f"Forecast: {travel_plan.weather_advice.forecast_summary}")
            print("Clothing:")
            for item in travel_plan.weather_advice.clothing:
                print(f"  • {item}")
            if travel_plan.weather_advice.aqi_warning:
                print(f"\n⚠️  AQI Warning: {travel_plan.weather_advice.aqi_warning}")
            
            if travel_plan.logistics:
                print("\n🚗 LOGISTICS")
                print(travel_plan.logistics)
    
    except Exception as e:
        print(f"❌ Error: {str(e)}", file=__import__("sys").stderr)
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())

