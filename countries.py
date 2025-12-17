import logging
import os
from datetime import datetime
import sys
from actions.countries import get_dice_countries, get_ra_countries
from config import config
from process.countries import check_dice_country, check_ra_country

APP_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(APP_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)
log_filename = os.path.join(LOG_DIR, f"countries_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log")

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

    countries = get_dice_countries()
    ra_countries = get_ra_countries()

    for country in countries:
        logging.info(f"Name: {country['name']}")
        check_dice_country(country)

    for ra_country in ra_countries:
        logging.info(f"Country: {ra_country['name']}")
        check_ra_country(ra_country)
    

if __name__ == '__main__':
    main()