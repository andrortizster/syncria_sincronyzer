import logging
from urllib.parse import quote
from actions.cities import get_dice_city_by_id,get_dest_cities_by_name
from actions.countries import get_dice_countries_by_id, get_dest_countries_by_Name
from actions.venues import get_dest_venue_by_name, post_venue, get_dest_venue_by_name_and_area
from actions.areas import get_dest_area_by_name

def check_dice_venue(venue):
  city = get_dice_city_by_id(venue['city_id'])
  country = get_dice_countries_by_id(city['countryId'])
  dest_country = get_dest_countries_by_Name(country['name'])
  dest_city = get_dest_cities_by_name(city['name'],dest_country['id']) if city is not None else None
  escaped_venue = quote(venue['name'], safe='')
  exist = get_dest_venue_by_name(escaped_venue,dest_city['id']) if dest_city is not None else None
  logging.info(f"Ciudad asociada: {city['name']}")
    
  if exist is None:
    body = {
        "name": venue['name'],  
        "city_id": dest_city['id'] 
    }
    response = post_venue(body)
    if response:  
      logging.info(f"Creado venue: {venue['name']}")
  else:
    logging.info(f"El venue: {venue['name']} ya existe en la base de destino.")
    
def check_ra_venues(venue):
  escaped_venue = quote(venue['name'], safe='')
  logging.info(f"Area del venue: {venue['area']['urlName']}")
  dest_area = get_dest_area_by_name(venue['area']['urlName']) if venue['area'] else None 
  exist = get_dest_venue_by_name_and_area(escaped_venue,dest_area['id']) if dest_area is not None else None

  if exist is None:
    body = {
        "name": venue['name'],  
        "area_id":dest_area['id'],
        "live":venue['live'], 
        "capacity":venue['capacity'],
        "address":venue['address'],
        "phone":venue['phone'],
        "ra_says":venue['raSays'],
        "tba":venue['tba'],
        "is_closed":venue['isClosed'],
        "website":venue['website'],
        "photo":venue['photo'],
        "content_url":venue['contentUrl'],
        "logo_url":venue['logoUrl'],
        "is_following":venue['isFollowing'],
        "follower_count":venue['followerCount'],
        "event_count_this_year":venue['eventCountThisYear'],
    }
    response = post_venue(body)
    if response:  
      logging.info(f"Creado venue: {venue['name']}")
  else:
    logging.info(f"El venue: {venue['name']} ya existe en la base de destino.")