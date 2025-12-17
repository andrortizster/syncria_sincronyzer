import requests
import logging
from config import config

def get_beatport_tracks():
    base_url = config.get('api.base_url')
    endpoint = "/beatport-tracks"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)

    try:
        response = requests.get(url, timeout=timeout)

        if response.status_code == 200:
            tracks = response.json()
            return tracks
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
  
      logging.error('Error:', e)
      return None

def get_dest_track_by_title(title):
    base_url = config.get('api.dest_url')
    endpoint = f"/tracks/track?title={title}"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)
    try:
        response = requests.get(url, timeout=timeout)

        if response.status_code == 200:
            track = response.json()
            return track
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
      logging.error('Error:', e)
      return None
    
def post_track(body):
    base_url = config.get('api.dest_url')
    endpoint = "/tracks"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)
    
    try:
        response = requests.post(url, json=body, timeout=timeout)
        if response.status_code == 200:
            track = response.json()
            return track
        else:
            logging.error('Error:', response.status_code)
            return None
    except requests.exceptions.RequestException as e:
      logging.info('Error:', e)
      return None