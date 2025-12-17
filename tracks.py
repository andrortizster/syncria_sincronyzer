import logging
import os
from datetime import datetime
import sys
from actions.tracks import get_beatport_tracks
from process.tracks import check_beatport_tracks

from config import config

APP_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(APP_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)
log_filename = os.path.join(LOG_DIR, f"tracks_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log")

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

    tracks = get_beatport_tracks()
    if tracks is not None:
        for track in tracks:
            logging.info(f"Name: {track['title']}")
            check_beatport_tracks(track)
    

if __name__ == '__main__':
    main()