# bot.py
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
import schedule
import time
import random
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class LunchBot:
    def __init__(self):
        self.client = WebClient(token=os.getenv('SLACK_BOT_TOKEN'))
        self.channel = os.getenv('SLACK_CHANNEL', '#lunch-crew')
        self.restaurants = self.load_restaurants()
    
    def load_restaurants(self):
        """Your 25 restaurants - original 16 minus Per Diem (15) plus 10 new ones"""
        return [
            {
                "name": "SAJJ Mediterranean",
                "emoji": "🥙",
                "address": "485 Pine Street, San Francisco",
                "options": "Double protein bowls, skip rice",
                "price": "$12-18",
                "distance": "0.4 mi",
                "delivery": ["DoorDash", "Uber Eats"],
                "protein": "40-50g"
            },
            {
                "name": "The Bird",
                "emoji": "🍗",
                "address": "115 New Montgomery St, San Francisco",
                "options": "Naked Bird, wings",
                "price": "$10-15",
                "distance": "0.1 mi",
                "delivery": ["All platforms"],
                "protein": "35-40g"
            },
            {
                "name": "Sababa",
                "emoji": "🥗",
                "address": "Financial District, San Francisco",
                "options": "Citrus chicken salad, no pita",
                "price": "$15-20",
                "distance": "0.3 mi",
                "delivery": ["DoorDash"],
                "protein": "30-35g"
            },
            {
                "name": "Simmer & Steamer",
                "emoji": "🍚",
                "address": "222 Battery St, San Francisco",
                "options": "Korean beef/chicken, no rice",
                "price": "$10-16",
                "distance": "0.3 mi",
                "delivery": ["DoorDash", "Uber Eats"],
                "protein": "30-40g"
            },
            {
                "name": "MIXT",
                "emoji": "🥗",
                "address": "120 Sansome Street, San Francisco",
                "options": "Steak salads, grilled chicken",
                "price": "$14-20",
                "distance": "0.4 mi",
                "delivery": ["All platforms"],
                "protein": "35-45g"
            },
            {
                "name": "Sweetgreen",
                "emoji": "🥬",
                "address": "Financial District, San Francisco",
                "options": "Caramelized steak, blackened chicken",
                "price": "$15-22",
                "distance": "0.2-0.5 mi",
                "delivery": ["Uber Eats", "DoorDash"],
                "protein": "40-50g"
            },
            {
                "name": "Poke Bar",
                "emoji": "🐟",
                "address": "Financial District, San Francisco",
                "options": "Double fish, skip rice",
                "price": "$12-18",
                "distance": "0.3 mi",
                "delivery": ["DoorDash"],
                "protein": "40-50g"
            },
            {
                "name": "Super Duper Burgers",
                "emoji": "🍔",
                "address": "Financial District, San Francisco",
                "options": "Bunless burgers, extra patties",
                "price": "$8-15",
                "distance": "0.3-0.6 mi",
                "delivery": ["All platforms"],
                "protein": "30-40g"
            },
            {
                "name": "Healthyish Republic",
                "emoji": "🥙",
                "address": "SoMa, San Francisco",
                "options": "Keto bowls, custom salads",
                "price": "$14-22",
                "distance": "0.5 mi",
                "delivery": ["DoorDash", "Uber Eats"],
                "protein": "35-45g"
            },
            {
                "name": "Sushirrito",
                "emoji": "🍣",
                "address": "Financial District, San Francisco",
                "options": "Fish bowls, skip rice",
                "price": "$14-20",
                "distance": "0.2-0.4 mi",
                "delivery": ["All platforms"],
                "protein": "35-40g"
            },
            {
                "name": "Bamboo Asia FIDI",
                "emoji": "🍜",
                "address": "Financial District, San Francisco",
                "options": "Custom protein bowls",
                "price": "$12-18",
                "distance": "0.2 mi",
                "delivery": ["DoorDash"],
                "protein": "30-40g"
            },
            {
                "name": "Working Girls' Cafe",
                "emoji": "☕",
                "address": "Financial District, San Francisco",
                "options": "Gourmet salads with protein",
                "price": "$12-18",
                "distance": "0.1-0.3 mi",
                "delivery": ["DoorDash"],
                "protein": "25-35g"
            },
            {
                "name": "Cafe Venue",
                "emoji": "🥗",
                "address": "218 Montgomery Street, San Francisco",
                "options": "Chop chop salads, made to order",
                "price": "$10-16",
                "distance": "0.2 mi",
                "delivery": ["Check availability"],
                "protein": "25-30g"
            },
            {
                "name": "Hillstone",
                "emoji": "🍤",
                "address": "San Francisco",
                "options": "Shrimp cocktail, grilled proteins",
                "price": "$18-28",
                "distance": "0.8 mi",
                "delivery": ["Check availability"],
                "protein": "40-50g"
            },
            {
                "name": "Rooster & Rice",
                "emoji": "🐓",
                "address": "Financial District, San Francisco",
                "options": "Poached chicken, skip rice",
                "price": "$12-18",
                "distance": "0.3 mi",
                "delivery": ["DoorDash"],
                "protein": "35-40g"
            },
            # ===== 10 NEW ADDITIONS =====
            {
                "name": "Oasis Grill",
                "emoji": "🥙",
                "address": "91 Drumm Street, San Francisco",
                "options": "Beef/chicken shawarma, skip lavash",
                "price": "$12-18",
                "distance": "0.3 mi",
                "delivery": ["DoorDash", "Uber Eats"],
                "protein": "35-45g"
            },
            {
                "name": "Barcha",
                "emoji": "🍢",
                "address": "28 Fremont Street, San Francisco",
                "options": "Chicken/beef/lamb skewers",
                "price": "$14-20",
                "distance": "0.2 mi",
                "delivery": ["Check availability"],
                "protein": "40-50g"
            },
            {
                "name": "Ben's Fast Food",
                "emoji": "🥙",
                "address": "SoMa Food Court, San Francisco",
                "options": "Chicken/pork garden bowls, no grains",
                "price": "$12-18",
                "distance": "0.4 mi",
                "delivery": ["Uber Eats", "DoorDash"],
                "protein": "35-45g"
            },
            {
                "name": "Kitava",
                "emoji": "🥗",
                "address": "San Francisco/Oakland",
                "options": "100% gluten-free, paleo bowls",
                "price": "$14-20",
                "distance": "varies",
                "delivery": ["DoorDash"],
                "protein": "30-40g"
            },
            {
                "name": "Oke Poke",
                "emoji": "🐟",
                "address": "Financial District, San Francisco",
                "options": "Fresh poke, skip rice base",
                "price": "$13-19",
                "distance": "0.3 mi",
                "delivery": ["DoorDash", "Uber Eats"],
                "protein": "40-50g"
            },
            {
                "name": "HI City",
                "emoji": "🍜",
                "address": "Financial District, San Francisco",
                "options": "Customizable protein bowls",
                "price": "$12-18",
                "distance": "0.3 mi",
                "delivery": ["DoorDash"],
                "protein": "30-40g"
            },
            {
                "name": "Sisterita",
                "emoji": "🍳",
                "address": "Financial District, San Francisco",
                "options": "Protein-focused brunch/lunch",
                "price": "$15-22",
                "distance": "0.4 mi",
                "delivery": ["Check availability"],
                "protein": "30-40g"
            },
            {
                "name": "Hog Island Oyster",
                "emoji": "🦪",
                "address": "Ferry Building, San Francisco",
                "options": "Oysters, grilled fish",
                "price": "$16-26",
                "distance": "0.6 mi",
                "delivery": ["Limited"],
                "protein": "30-40g"
            },
            {
                "name": "Kokkari Estiatorio",
                "emoji": "🇬🇷",
                "address": "200 Jackson Street, San Francisco",
                "options": "Greek grilled meats, salads",
                "price": "$18-28",
                "distance": "0.4 mi",
                "delivery": ["Check availability"],
                "protein": "40-50g"
            },
            {
                "name": "Sumac",
                "emoji": "🍖",
                "address": "Financial District, San Francisco",
                "options": "Mediterranean grilled proteins",
                "price": "$14-22",
                "distance": "0.3 mi",
                "delivery": ["DoorDash"],
                "protein": "35-45g"
            }
        ]
    
    def format_message(self, restaurants):
        """Format message for Slack"""
        today = datetime.now().strftime("%A, %B %d")
        
        blocks = [
            {
                "type": "header",
                "text": {
                    "type": "plain_text",
                    "text": "🍽️ Today's No-Carb High-Protein Lunch Options",
                    "emoji": True
                }
            },
            {
                "type": "context",
                "elements": [{
                    "type": "mrkdwn",
                    "text": f"📅 {today} | 📍 Near 140 Montgomery St | 💪 High Protein"
                }]
            },
            {"type": "divider"}
        ]
        
        for i, r in enumerate(restaurants, 1):
            # Create Google Maps link
            maps_url = f"https://maps.google.com/?q={r['address'].replace(' ', '+')}"
            
            blocks.append({
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"*{r['emoji']} Option {i}: {r['name']}* ({r['distance']} walk)\n"
                           f"• {r['options']}\n"
                           f"• 💵 {r['price']} | 💪 {r['protein']} protein\n"
                           f"• 🚚 {', '.join(r['delivery'])}\n"
                           f"• <{maps_url}|📍 Get directions>"
                }
            })
            
            if i < len(restaurants):
                blocks.append({"type": "divider"})
        
        blocks.append({
            "type": "context",
            "elements": [{
                "type": "mrkdwn",
                "text": "💡 *Pro tip:* When ordering, ask for 'no rice/no bread' and double protein!"
            }]
        })
        
        return blocks
    
    def send_recommendation(self):
        """Send lunch recommendation to Slack"""
        try:
            # Pick 3 random restaurants
            selected = random.sample(self.restaurants, 3)
            blocks = self.format_message(selected)
            
            response = self.client.chat_postMessage(
                channel=self.channel,
                text="Today's lunch recommendations (no-carb, high-protein)",
                blocks=blocks
            )
            
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"✅ [{timestamp}] Message sent successfully to {self.channel}")
            print(f"   Recommended: {', '.join([r['name'] for r in selected])}")
            return True
            
        except SlackApiError as e:
            print(f"❌ Error sending message: {e.response['error']}")
            return False
    
    def test_connection(self):
        """Test Slack connection"""
        try:
            response = self.client.auth_test()
            print(f"✅ Connected to Slack!")
            print(f"   Workspace: {response['team']}")
            print(f"   Bot: {response['user']}")
            return True
        except SlackApiError as e:
            print(f"❌ Connection failed: {e.response['error']}")
            return False
    
    def start_scheduled(self):
        """Start the scheduled bot"""
        print("🤖 Lunch Bot Starting...")
        print(f"📍 Monitoring channel: {self.channel}")
        print(f"🍽️  Restaurant pool: {len(self.restaurants)} options")
        
        # Test connection first
        if not self.test_connection():
            print("❌ Cannot start - Slack connection failed")
            return
        
        # Schedule for weekdays at 11:30 AM
        schedule.every().monday.at("11:30").do(self.send_recommendation)
        schedule.every().tuesday.at("11:30").do(self.send_recommendation)
        schedule.every().wednesday.at("11:30").do(self.send_recommendation)
        schedule.every().thursday.at("11:30").do(self.send_recommendation)
        schedule.every().friday.at("11:30").do(self.send_recommendation)
        
        print("📅 Scheduled for 11:30 AM on weekdays")
        print("⏰ Bot is running... (Press Ctrl+C to stop)\n")
        
        # Run scheduler loop
        try:
            while True:
                schedule.run_pending()
                time.sleep(60)
        except KeyboardInterrupt:
            print("\n👋 Lunch Bot stopped")

def main():
    """Main entry point"""
    import sys
    
    bot = LunchBot()
    
    # Check command line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] == "test":
            print("🧪 Testing bot...")
            bot.test_connection()
            print("\n📤 Sending test message...")
            bot.send_recommendation()
        elif sys.argv[1] == "now":
            print("📤 Sending recommendation now...")
            bot.send_recommendation()
        else:
            print("Usage:")
            print("  python bot.py          # Start scheduled bot")
            print("  python bot.py test     # Test connection & send message")
            print("  python bot.py now      # Send recommendation immediately")
    else:
        # Start scheduled mode
        bot.start_scheduled()

if __name__ == "__main__":
    main()