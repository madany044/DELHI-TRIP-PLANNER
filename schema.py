"""
Pydantic schema for structured travel plan output from Gemini API.
"""
from pydantic import BaseModel, Field
from typing import List, Optional


class Place(BaseModel):
    name: str = Field(description="Name of the attraction/place")
    category: str = Field(description="Category (heritage, market, park, museum, food, viewpoint, etc.)")
    duration_minutes: Optional[int] = Field(None, description="Suggested visit duration in minutes")
    best_time: Optional[str] = Field(None, description="Best time of day to visit (e.g., morning/late afternoon/night)")
    notes: Optional[str] = Field(None, description="Short note/tip (entry fee, ticket link, must-see spot)")


class DayItinerary(BaseModel):
    day: int = Field(description="Day number in trip")
    summary: Optional[str] = Field(None, description="Short day summary")
    places: List[Place]


class WeatherAdvice(BaseModel):
    forecast_summary: str = Field(description="Short forecast for the dates")
    clothing: List[str] = Field(description="Clothing suggestions")
    aqi_warning: Optional[str] = Field(None, description="Air quality advice, e.g., mask recommendation")


class TravelPlan(BaseModel):
    city: str
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    traveler_count: int
    preferences: List[str]
    estimated_budget_per_person_in_inr: Optional[int] = None
    itinerary: List[DayItinerary]
    logistics: Optional[str] = None
    weather_advice: WeatherAdvice
    sources: Optional[List[str]] = None

