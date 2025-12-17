import logging
import os
from datetime import datetime
import sys
from actions.venues import get_dice_venues, get_ra_venues
from process.venues import check_dice_venue, check_ra_venues
from config import config

APP_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(APP_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)
log_filename = os.path.join(LOG_DIR, f"venues_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log")

logging.basicConfig(
    filename=log_filename,
    level=config.get('logging.level'),
    format=config.get('logging.format'),
    encoding='utf-8',
)

class StreamToLogger:
    def __init__(self, level):
        self.level = level
    def write(self, message):
        message = message.strip()
        if message:
            self.level(message)
    def flush(self):
        pass
    
sys.stdout = StreamToLogger(logging.info)
sys.stderr = StreamToLogger(logging.error)
    
def main():
    
    venues = get_dice_venues()

    for venue in venues:
        logging.info(f"Name: {venue['name']}")
        check_dice_venue(venue)
    
    venues = get_ra_venues()

    for venue in venues:
        logging.info(f"Name: {venue['name']}")
        check_ra_venues(venue)
    
    venues = get_ra_venues()

    for venue in venues:
        logging.info(f"Name: {venue['name']}")
        check_ra_venues(venue)
    

if __name__ == '__main__':
    main()