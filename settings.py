# config/settings.py
import os
from dotenv import load_dotenv

load_dotenv()

SLACK_BOT_TOKEN = os.getenv('SLACK_BOT_TOKEN')
SLACK_APP_TOKEN = os.getenv('SLACK_APP_TOKEN')
GOOGLE_MAPS_API_KEY = os.getenv('GOOGLE_MAPS_API_KEY')

# Bot settings
DEFAULT_CHANNEL = '#lunch-crew'
DAILY_RECOMMENDATION_TIME = '11:30'
OFFICE_LOCATION = (37.7939, -122.4043)  # 140 Montgomery St
SEARCH_RADIUS = 800  # meters (~0.5 mile)