import requests
import logging
from config import config

def get_ra_areas():
    # Obtener URL desde configuración
    base_url = config.get('api.base_url')
    endpoint = "/ra-areas"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)

    try:
        # Make a GET request to the API endpoint using requests.get()
        response = requests.get(url, timeout=timeout)
        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            cities = response.json()
            return cities
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
  
      # Handle any network-related errors or exceptions
      logging.error('Error:', e)
      return None

def get_dest_area_by_name(url_name):
    base_url = config.get('api.dest_url')
    endpoint = f"/areas/area?url_name={url_name}"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)
    try:
        # Make a GET request to the API endpoint using requests.get()
        response = requests.get(url, timeout=timeout)

        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            area = response.json()
            return area
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
  
      # Handle any network-related errors or exceptions
      logging.error('Error:', e)
      return None
    
def post_area(body):
    # Obtener URL desde configuración
    base_url = config.get('api.dest_url')
    endpoint = "/areas"
    url = f"{base_url}{endpoint}"
    logging.info(body)
    timeout = config.get('api.timeout', 10)
    
    try:
        response = requests.post(url, json=body, timeout=timeout)

        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            areas = response.json()
            return areas
        else:
            logging.info('Error:', response.status_code)
            return None
    except requests.exceptions.RequestException as e:
      logging.info('Error:', e)
      return None