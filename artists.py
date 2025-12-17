import logging
import os
from datetime import datetime
import sys
from actions.areas import get_ra_areas
from actions.artists import get_dice_artists, get_beatport_artists, get_ra_artists, get_fever_artists    
from process.artists import check_dice_artists, check_beatport_artists, check_ra_artists, check_fever_artists
from config import config

APP_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(APP_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)
log_filename = os.path.join(LOG_DIR, f"artists_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log")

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
    
    artists = get_dice_artists()

    for artist in artists:
        logging.info(f"Astist name: {artist['name']}")     
        check_dice_artists(artist)

    logging.info("Proceso de artistas de dice completado. Iniciando procesado de artistas de beatport.") 
    
    artists = get_beatport_artists(page=1)
    if not artists:
        logging.error("No se obtuvieron artistas de Beatport (página 1).")
        return

    logging.info(f"Total artistas obtenidos de Beatport: {artists.get('meta', {}).get('total')}")
    total_pages = artists.get('meta', {}).get('totalPages', 1)

    for artist in artists.get('data', []):
        logging.info(f"Artist name: {artist.get('name')}")
        check_beatport_artists(artist)

    if total_pages and total_pages > 1:
        for page in range(2, total_pages + 1):
            logging.info(f"Obteniendo página {page} de {total_pages}")
            page_artists = get_beatport_artists(page=page)
            if not page_artists:
                logging.warning(f"No se obtuvieron datos para la página {page}")
                continue
            for artist in page_artists.get('data', []):
                logging.info(f"Artist name: {artist.get('name')}")
                check_beatport_artists(artist)
    
    logging.info("Proceso de artistas de beatport completado. Iniciando procesado de artistas de ra.")

    artists = get_ra_artists()
    for artist in artists:
        logging.info(f"Artist name: {artist.get('name')}")
        check_ra_artists(artist)

    logging.info("Proceso de artistas de ra completado. Iniciando procesado de artistas de fever.")

    artists = get_fever_artists()
    for artist in artists:
        logging.info(f"Artist name: {artist.get('name')}")
        check_fever_artists(artist)

    logging.info("Proceso de artistas de fever completado.")



if __name__ == '__main__':
    main()