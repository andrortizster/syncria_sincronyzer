import requests
import logging
from config import config

def get_ra_currencies():
    # Obtener URL desde configuración
    base_url = config.get('api.base_url')
    endpoint = "/ra-currencies"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)

    try:
        # Make a GET request to the API endpoint using requests.get()
        response = requests.get(url, timeout=timeout)

        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            currencies = response.json()
            return currencies
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:
  
      # Handle any network-related errors or exceptions
      logging.error('Error:', e)
      return None

def get_currency_by_name(name):
    # Obtener URL desde configuración
    base_url = config.get('api.dest_url')
    endpoint = f"/currencies/currency?name={name}"
    url = f"{base_url}{endpoint}"
    timeout = config.get('api.timeout', 10)

    try:
        # Make a GET request to the API endpoint using requests.get()
        response = requests.get(url, timeout=timeout)

        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            currencies = response.json()
            return currencies
        else:
            logging.error('Error:', response.status_code)
            return None
        
    except requests.exceptions.RequestException as e:  
      # Handle any network-related errors or exceptions
      logging.error('Error:', e)
      return None
    
def post_currency(body):
  # Obtener URL desde configuración
  base_url = config.get('api.dest_url')
  endpoint = "/currencies"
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