import requests
import logging
from config import config

def get_dice_countries():
    # Obtener URL desde configuración
    base_url = config.get('api.base_url')
    endpoint = "/countries"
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

def get_dice_countries_by_id(id):
    # Obtener URL desde configuración
    base_url = config.get('api.base_url')
    endpoint = f"/countries/{id}"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)

    try:
        # Make a GET request to the API endpoint using requests.get()
        response = requests.get(url, timeout=timeout)

        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            country = response.json()
            return country
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
  
      # Handle any network-related errors or exceptions
      logging.error('Error:', e)
      return None

def get_ra_countries():
    # Obtener URL desde configuración
    base_url = config.get('api.base_url')
    endpoint = "/ra-countries"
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

def get_ra_countries_by_id(id):
    # Obtener URL desde configuración
    base_url = config.get('api.base_url')
    endpoint = f"/ra-countries/{id}"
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

def get_dest_countries_by_Name(name):
    base_url = config.get('api.dest_url')
    endpoint = f"/countries/country?name={name}"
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
    
def post_country(body):
    # Obtener URL desde configuración
    base_url = config.get('api.dest_url')
    endpoint = "/countries"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)
    
    try:
        response = requests.post(url, json=body, timeout=timeout)
        logging.info(response)
        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            countries = response.json()
            return countries
        else:
            logging.error('Error:', response.status_code)
            return None
    except requests.exceptions.RequestException as e:
      logging.info('Error:', e)
      return None
    
def patch_country(body,id):
    # Obtener URL desde configuración
    base_url = config.get('api.dest_url')
    endpoint = f"/countries/{id}"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)
    
    try:
        response = requests.patch(url, json=body, timeout=timeout)
        
        if response.status_code == 200:
            countries = response.json()
            return countries
        else:
            logging.error('Error:', response.status_code)
            return None
    
    except requests.exceptions.RequestException as e:
      logging.info('Error:', e)
      return None