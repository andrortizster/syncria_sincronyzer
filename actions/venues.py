import requests
import logging
from config import config

def get_dice_venues():
    base_url = config.get('api.base_url')
    endpoint = "/venues"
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

def get_ra_venues():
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

def get_dest_venue_by_name(venue_name,city_id):
    base_url = config.get('api.dest_url')
    endpoint = f"/venues/venue?name={venue_name}&city_id={city_id}"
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

def get_dest_venue_by_name_and_area(venue_name,area_id):
    base_url = config.get('api.dest_url')
    endpoint = f"/venues/venue?name={venue_name}&area_id={area_id}"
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
    
def post_venue(body):
    base_url = config.get('api.dest_url')
    endpoint = "/venues"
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