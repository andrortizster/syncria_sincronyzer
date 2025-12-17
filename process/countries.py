import logging
from actions.countries import post_country, get_dest_countries_by_Name, patch_country
from actions.currencies import get_currency_by_name, post_currency

def check_dice_country(country):
  exist = get_dest_countries_by_Name(country['name'])
  if exist is None:
    body = {
        "name": country['name'],  
    }
    response = post_country(body)
    if response:  
      logging.info(f"Creado pais: {country['name']}")
  else:
    logging.info(f"El pais: {country['name']} ya existe en la base de destino.")  


def check_ra_country(ra_country):
  exist = get_dest_countries_by_Name(ra_country['name'])
  currency = ra_country["currency"]
  logging.info(f"Moneda asociada: {currency["title"]}")
  currency_exist = None
  if currency is not None:
    currency_exist = get_currency_by_name(currency['title'])
    if currency_exist is None:
      logging.info(f"Creando moneda: {currency['title']}")
      
      currency_body = {
        "name": currency['title'],
        "code": currency['code'],
        "symbol": currency['symbol'],
        "exponent": currency['exponent']
      }
      currency_response = post_currency(currency_body)
      if currency_response:
        logging.info(f"Creada moneda: {currency['title']}")
        currency = currency_response
      else:
        currency = None
      
    else:
      logging.info(f"La moneda: {currency['title']} ya existe en la base de destino.")
    
  body = {
    "name": ra_country['name'],
    "urlCode": ra_country['urlCode'],
    "topCountry": ra_country['topCountry'],
    "order": ra_country['order'],
    "ticketEnabled": ra_country['ticketEnabled'],
    "requiresCookieConsent": ra_country['requiresCookieConsent'], 
    "currency_id": currency_exist['id'] if currency_exist else None
  }

  if exist is None:
    response = post_country(body)
    if response:  
      logging.info(f"Creado pais: {ra_country['name']}")
  else:
    response = patch_country(body, exist['id'])
    if response:
      logging.info(f"Actualizado: {exist["name"]}")
