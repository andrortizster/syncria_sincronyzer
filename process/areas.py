import logging
from actions.areas import get_dest_area_by_name, post_area
from actions.countries import get_dest_countries_by_Name, get_ra_countries_by_id

def check_ra_area(area):
  exist = get_dest_area_by_name(area['urlName'])
  country = get_ra_countries_by_id(area['countryId'])

  if country is not None:
    dest_country = get_dest_countries_by_Name(country['name'])
      
    logging.info(f"Pais asociado: {dest_country['name']}")
    
    if exist is None:
      body = {
          "name": area['name'],  
          "url_name": area['urlName'],
          "blurb":area['blurb'],
          "population":area['population'],
          "iana_time_zone":area['ianaTimeZone'],
          "country_id": dest_country['id'],
          "is_country": area['isCountry'],
          "events_count": area['eventsCount'],
          "venues_count": area['venuesCount'],
          "guide_image_url": area['guideImageUrl']
      }
      response = post_area(body)
      if response:  
        logging.info(f"Creada area: {area['urlName']}")
    else:
      logging.info(f"El area: {area['urlName']} ya existe en la base de destino.")
    