import requests
import logging
from config import config

def get_dice_cities():
    # Obtener URL desde configuración
    base_url = config.get('api.base_url')
    endpoint = "/cities"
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

def get_fever_cities():
    # Obtener URL desde configuración
    base_url = config.get('api.base_url')
    endpoint = "/fever-cities"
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

def get_dice_city_by_id(id):
    # Obtener URL desde configuración
    base_url = config.get('api.base_url')
    endpoint = f"/cities/{id}"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)

    try:
        # Make a GET request to the API endpoint using requests.get()
        response = requests.get(url, timeout=timeout)

        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            city = response.json()
            return city
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
  
      # Handle any network-related errors or exceptions
      logging.error('Error:', e)
      return None

def get_fever_city_by_id(id):
    # Obtener URL desde configuración
    base_url = config.get('api.base_url')
    endpoint = f"/fever-cities/{id}"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)

    try:
        # Make a GET request to the API endpoint using requests.get()
        response = requests.get(url, timeout=timeout)

        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            city = response.json()
            return city
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
  
      # Handle any network-related errors or exceptions
      logging.error('Error:', e)
      return None

def get_dest_cities_by_name(city_name, country_id=None):
    base_url = config.get('api.dest_url')
    endpoint = f"/cities/city?name={city_name}&country_id={country_id}" if country_id is not None else f"/cities/city?name={city_name}"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)
    try:
        # Make a GET request to the API endpoint using requests.get()
        response = requests.get(url, timeout=timeout)

        # Check if the request was successful (status code 200)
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
    
def post_city(body):
    # Obtener URL desde configuración
    base_url = config.get('api.dest_url')
    endpoint = "/cities"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)
    
    try:
        response = requests.post(url, json=body, timeout=timeout)

        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            cities = response.json()
            return cities
        else:
            logging.error('Error:', response.status_code)
            return None
    except requests.exceptions.RequestException as e:
      logging.info('Error:', e)
      return None