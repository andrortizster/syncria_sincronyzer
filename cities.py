import logging
import os
from datetime import datetime
import sys
from actions.cities import get_dice_cities, get_fever_cities
from process.cities import check_dice_city, check_fever_city
from config import config

APP_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(APP_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)
log_filename = os.path.join(LOG_DIR, f"cities_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log")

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
    
    cities = get_dice_cities()

    for city in cities:
        logging.info(f"Name: {city['name']}")
        check_dice_city(city)
    
    cities = get_fever_cities()

    for city in cities:
        logging.info(f"Name: {city['name']}")
        check_fever_city(city)
    

if __name__ == '__main__':
    main()