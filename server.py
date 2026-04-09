# mcp_server/server.py
from mcp.server import Server
from mcp.types import Tool, TextContent
import googlemaps
import random
from datetime import datetime
import json

class LunchMCPServer:
    def __init__(self):
        self.server = Server("lunch-recommender")
        self.gmaps = googlemaps.Client(key='YOUR_GOOGLE_MAPS_API_KEY')
        self.restaurants = self.load_restaurant_data()
        self.setup_tools()
    
    def load_restaurant_data(self):
        """Load your 16 restaurants with coordinates and details"""
        return [
            {
                "name": "SAJJ Mediterranean",
                "address": "485 Pine Street",
                "coords": (37.7929, -122.4033),
                "no_carb_options": "Double protein bowls, skip rice",
                "price_range": "$12-18",
                "distance": "0.4 mi",
                "delivery": ["DoorDash", "Uber Eats"],
                "google_place_id": "ChIJ..." # You'll get this from Google
            },
            {
                "name": "The Bird",
                "address": "115 New Montgomery St",
                "coords": (37.7879, -122.3995),
                "no_carb_options": "Naked Bird, wings",
                "price_range": "$10-15",
                "distance": "0.1 mi",
                "delivery": ["DoorDash", "Uber Eats", "Grubhub"],
                "google_place_id": "ChIJ..."
            },
            # ... add all 16 restaurants
        ]
    
    @tool
    def get_daily_recommendations(self, count: int = 3, dietary_filter: str = "no-carb-high-protein"):
        """Get daily lunch recommendations based on criteria"""
        
        # Filter open restaurants
        open_restaurants = self.filter_open_restaurants()
        
        # Add variety logic (avoid recent suggestions)
        varied_options = self.add_variety_logic(open_restaurants)
        
        # Select recommendations
        selected = random.sample(varied_options, min(count, len(varied_options)))
        
        return {
            "restaurants": selected,
            "date": datetime.now().strftime("%A, %B %d"),
            "criteria": dietary_filter
        }
    
    @tool
    def get_restaurant_live_data(self, place_id: str):
        """Get live data from Google Maps API"""
        try:
            place_details = self.gmaps.place(
                place_id=place_id,
                fields=['rating', 'opening_hours', 'price_level']
            )
            return place_details['result']
        except Exception as e:
            return {"error": str(e)}
    
    @tool
    def get_alternative_recommendations(self, exclude_names: list = []):
        """Get different recommendations when user reacts with 🎲"""
        available = [r for r in self.restaurants if r['name'] not in exclude_names]
        return random.sample(available, min(3, len(available)))
    
    def filter_open_restaurants(self):
        """Check which restaurants are currently open"""
        open_restaurants = []
        for restaurant in self.restaurants:
            # Get live hours from Google Maps
            live_data = self.get_restaurant_live_data(restaurant['google_place_id'])
            if live_data.get('opening_hours', {}).get('open_now', True):
                restaurant['live_rating'] = live_data.get('rating', 4.0)
                open_restaurants.append(restaurant)
        return open_restaurants