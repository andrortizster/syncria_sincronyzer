import logging
from actions.cities import get_dest_cities_by_name, post_city
from actions.countries import get_dice_countries_by_id, get_dest_countries_by_Name

def check_dice_city(city):
  country = get_dice_countries_by_id(city['countryId'])
  dest_country = get_dest_countries_by_Name(country['name'])
  exist = get_dest_cities_by_name(city['name'], dest_country['id']) if dest_country is not None else None
    
  logging.info(f"Pais asociado: {country['name']}")
  if exist is None:
    body = {
        "name": city['name'],  
        "country_id": dest_country['id'] 
    }
    response = post_city(body)
    if response:  
      logging.info(f"Creada ciudad: {city['name']}")
  else:
    logging.info(f"La ciudad: {city['name']} ya existe en la base de destino.")

def check_fever_city(city):
  exist = get_dest_cities_by_name(city['name'])
    
  if exist is None:
    body = {
        "name": city['name'],  
         
    }
    response = post_city(body)
    if response:  
      logging.info(f"Creada ciudad: {city['name']}")
  else:
    logging.info(f"La ciudad: {city['name']} ya existe en la base de destino.")