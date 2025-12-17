import requests
import logging
from config import config

def get_dice_artists():
    # Obtener URL desde configuración
    base_url = config.get('api.base_url')
    endpoint = "/artist"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)

    try:
        # Make a GET request to the API endpoint using requests.get()
        response = requests.get(url, timeout=timeout)
        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            artists = response.json()
            return artists
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
  
      # Handle any network-related errors or exceptions
      logging.error('Error:', e)
      return None

def get_beatport_artists(page=1, limit=10):
    # Obtener URL desde configuración
    base_url = config.get('api.base_url')
    endpoint = f"/beatport-artist?page={page}&limit={limit}"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)

    try:
        # Make a GET request to the API endpoint using requests.get()
        response = requests.get(url, timeout=timeout)
        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            artists = response.json()
            return artists
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
  
      # Handle any network-related errors or exceptions
      logging.error('Error:', e)
      return None

def get_ra_artists():
    # Obtener URL desde configuración
    base_url = config.get('api.base_url')
    endpoint = f"/ra-artist"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)

    try:
        # Make a GET request to the API endpoint using requests.get()
        response = requests.get(url, timeout=timeout)
        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            artists = response.json()
            return artists
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
  
      # Handle any network-related errors or exceptions
      logging.error('Error:', e)
      return None

def get_fever_artists():
    # Obtener URL desde configuración
    base_url = config.get('api.base_url')
    endpoint = f"/fever-artists"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)

    try:
        # Make a GET request to the API endpoint using requests.get()
        response = requests.get(url, timeout=timeout)
        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            artists = response.json()
            return artists
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
  
      # Handle any network-related errors or exceptions
      logging.error('Error:', e)
      return None

def get_dest_artist_by_name(name):
    base_url = config.get('api.dest_url')
    endpoint = f"/artists/artist?name={name}"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)
    try:
        # Make a GET request to the API endpoint using requests.get()
        response = requests.get(url, timeout=timeout)

        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            artist = response.json()
            return artist
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
  
      # Handle any network-related errors or exceptions
      logging.error('Error:', e)
      return None
    
def post_artist(body):
    # Obtener URL desde configuración
    base_url = config.get('api.dest_url')
    endpoint = "/artists"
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
    
def patch_artist(body,id):
    # Obtener URL desde configuración
    base_url = config.get('api.dest_url')
    endpoint = f"/artists/{id}"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)
    
    try:
        response = requests.patch(url, json=body, timeout=timeout)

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