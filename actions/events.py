import requests
import logging
from config import config

def get_dice_events(page=1, limit=10):
    base_url = config.get('api.base_url')
    endpoint = f"/events?page={page}&limit={limit}"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)

    try:
        response = requests.get(url, timeout=timeout)

        if response.status_code == 200:
            venues = response.json()
            return venues
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
      logging.error('Error:', e)
      return None

def get_ra_events():
    base_url = config.get('api.base_url')
    endpoint = f"/ra-events"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)

    try:
        response = requests.get(url, timeout=timeout)

        if response.status_code == 200:
            venues = response.json()
            return venues
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
      logging.error('Error:', e)
      return None

def get_fever_events():
    base_url = config.get('api.base_url')
    endpoint = f"/fever-events"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)

    try:
        response = requests.get(url, timeout=timeout)

        if response.status_code == 200:
            venues = response.json()
            return venues
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
  
      logging.error('Error:', e)
      return None

def get_dest_event_by_name(event_name,venue_id):
    base_url = config.get('api.dest_url')
    endpoint = f"/events/event?name={event_name}&venue_id={venue_id}"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)
    try:
        response = requests.get(url, timeout=timeout)

        if response.status_code == 200:
            countries = response.json()
            return countries
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
  
      logging.error('Error:', e)
      return None

def get_dest_event_by_name_venue_area(event_name,venue_id,area_id):
    base_url = config.get('api.dest_url')
    endpoint = f"/events/event?name={event_name}&venue_id={venue_id}&area_id={area_id}"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)
    try:
        response = requests.get(url, timeout=timeout)

        if response.status_code == 200:
            countries = response.json()
            return countries
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
  
      # Handle any network-related errors or exceptions
      logging.error('Error:', e)
      return None

def get_dest_event_artist(artist_id,event_id):
    base_url = config.get('api.dest_url')
    endpoint = f"/event-artists/{artist_id}/{event_id}"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)
    try:
        response = requests.get(url, timeout=timeout)

        if response.status_code == 200:
            countries = response.json()
            return countries
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
  
      logging.error('Error:', e)
      return None

def get_ra_venues():
    # Obtener URL desde configuración
    base_url = config.get('api.base_url')
    endpoint = "/ra-venues"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)

    try:
        response = requests.get(url, timeout=timeout)

        if response.status_code == 200:
            venues = response.json()
            return venues
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
  
      logging.error('Error:', e)
      return None

def get_fever_venues():
    # Obtener URL desde configuración
    base_url = config.get('api.base_url')
    endpoint = "/fever-venues"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)

    try:
        response = requests.get(url, timeout=timeout)

        if response.status_code == 200:
            venues = response.json()
            return venues
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
      logging.error('Error:', e)
      return None

def get_dest_venue_by_name(event_name,venue_id):
    base_url = config.get('api.dest_url')
    endpoint = f"/venues/venue?name={event_name}&venue_id={venue_id}"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)
    try:
        response = requests.get(url, timeout=timeout)

        if response.status_code == 200:
            countries = response.json()
            return countries
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
      logging.error('Error:', e)
      return None

def get_dest_venue_by_name_and_area(event_name,area_id):
    base_url = config.get('api.dest_url')
    endpoint = f"/venues/venue?name={event_name}&area_id={area_id}"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)
    try:
        response = requests.get(url, timeout=timeout)

        if response.status_code == 200:
            countries = response.json()
            return countries
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
  
      logging.error('Error:', e)
      return None
    
def post_event(body):
    base_url = config.get('api.dest_url')
    endpoint = "/events"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)
    
    try:
        response = requests.post(url, json=body, timeout=timeout)
        if response.status_code == 200:
            cities = response.json()
            return cities
        else:
            logging.error('Error:', response.status_code)
            return None
    except requests.exceptions.RequestException as e:
      logging.info('Error:', e)
      return None
    
def post_event_artist(body):
    base_url = config.get('api.dest_url')
    endpoint = "/event-artists"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)
    
    try:
        response = requests.post(url, json=body, timeout=timeout)
        if response.status_code == 200:
            cities = response.json()
            return cities
        else:
            logging.error('Error:', response.status_code)
            return None
    except requests.exceptions.RequestException as e:
      logging.info('Error:', e)
      return None