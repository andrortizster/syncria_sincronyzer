import logging
import os
from datetime import datetime
import sys
from actions.events import get_dice_events, get_ra_events, get_fever_events
from process.events import check_dice_events, check_ra_events, check_fever_events
from config import config

APP_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(APP_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)
log_filename = os.path.join(LOG_DIR, f"events_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log")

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
    
    events = get_fever_events()
    if not events:
        logging.error("No se obtuvieron eventos de Fever.")
        return
    
    for event in events:
        logging.info(f"Event name: {event['title']}")
        check_fever_events(event)

if __name__ == '__main__':
    main()