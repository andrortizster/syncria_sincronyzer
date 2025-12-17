import requests
import logging
from config import config

def get_biography_by_id(id):
    # Obtener URL desde configuración
    base_url = config.get('api.dest_url')
    endpoint = f"/ra-biography/{id}"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)

    try:
        # Make a GET request to the API endpoint using requests.get()
        response = requests.get(url, timeout=timeout)

        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            biography = response.json()
            return True
        else:
            logging.error('Error:', response.status_code)
            return False
        
    except requests.exceptions.RequestException as e:
  
      # Handle any network-related errors or exceptions
      logging.error('Error:', e)
      return None

def post_biography(body):
    base_url = config.get('api.dest_url')
    endpoint = "/biography"
    url = f"{base_url}{endpoint}"
    logging.info(body)
    timeout = config.get('api.timeout', 10)
    
    try:
        response = requests.post(url, json=body, timeout=timeout)

        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            artist = response.json()
            return artist
        else:
            logging.info('Error:', response.status_code)
            return None
    except requests.exceptions.RequestException as e:
      logging.info('Error:', e)
      return None