import logging
from urllib.parse import quote
from actions.areas import get_dest_area_by_name, post_area
from actions.artists import get_dest_artist_by_name, post_artist, patch_artist
from actions.countries import get_dest_countries_by_Name, get_ra_countries_by_id
from actions.areas import get_dest_area_by_name 
from actions.biography import get_biography_by_id, post_biography 

def check_dice_artists(artist):
  escaped_artists = quote(artist['name'], safe='')
  exist = get_dest_artist_by_name(escaped_artists)
  if exist is None:
      body = {
          "name": artist['name'],  
          "image": artist['image'],
      }
      response = post_artist(body)
      if response:  
        logging.info(f"Creado artista: {artist['name']}")
  else:
    logging.info(f"El artista: {artist['name']} ya existe en la base de destino.")

def check_beatport_artists(artist):
  escaped_artists = quote(artist['name'], safe='')
  exist = get_dest_artist_by_name(escaped_artists)
  body = {
      "name": artist['name'],  
      "image_url": artist['image_url'],
      "description": artist['description'],
      "url": artist['url']
  }
  if exist is None:
    response = post_artist(body)
    if response:  
      logging.info(f"Creado artista: {artist['name']}")
  else:
    response = patch_artist(body, exist['id'])
    if response:
      logging.info(f"Actualizado el artista: {artist['name']}.")

def check_ra_artists(artist):
  escaped_artists = quote(artist['name'], safe='')
  area = artist['area']['urlName'] if artist['area'] else None
  logging.info(f"Area asociada: {area}")
  biography = artist['biography'] if artist['biography'] else None
  if biography: 
    bio_exist = get_biography(biography['id'])
    if not bio_exist:
      bio_body = {
          "previous_id": biography['id'],  
          "blurb": biography['blurb'],
          "content": biography['content'],
          "discography": biography  
      }
      new_bio = post_biography(bio_body)
      logging.info(f"Biografía creada: {new_bio}")
  
  area_dest = get_dest_area_by_name(area)

  exist = get_dest_artist_by_name(escaped_artists)

  body = {
    "name": artist['name'],  
    "first_name": artist['firstName'],
    "last_name": artist['lastName'],
    "url_safe_name": artist['urlSafeName'],
    "booking_details": artist['bookingDetails'],
    "aliases": artist['aliases'],
    "pronouns": artist['pronouns'],
    "facebook": artist['facebook'],
    "instagram": artist['instagram'],
    "twitter": artist['twitter'], 
    "soundcloud": artist['soundcloud'],
    "discogs": artist['discogs'],
    "bandcamp": artist['bandcamp'],
    "website": artist['website'],
    "status": artist['status'],
    "listing_item_id": artist['listingItemId'],
    "index": artist['index'],
    "image": artist['image'],
    "cover_image": artist['coverImage'],
    "content_url": artist['contentUrl'],
    "follower_count": artist['followerCount'],
    "is_following": artist['isFollowing'],
    "upcoming_events_count": artist['upcomingEventsCount'],
    "view_count": artist['viewCount'],
    "area_id": area_dest['id'] if area_dest else None
  }
  if exist is None:
    response = post_artist(body)
    if response:  
      logging.info(f"Creado artista: {artist['name']}")
  else:
    response = patch_artist(body, exist['id'])
    if response:
      logging.info(f"Actualizado el artista: {artist['name']}.")
  
def check_fever_artists(artist):
  escaped_artists = quote(artist['name'], safe='')
  
  exist = get_dest_artist_by_name(escaped_artists)

  body = {
    "name": artist['name'],  
  }
  if exist is None:
    response = post_artist(body)
    if response:  
      logging.info(f"Creado artista: {artist['name']}")
  else:
    response = patch_artist(body, exist['id'])
    if response:
      logging.info(f"Actualizado el artista: {artist['name']}.")
  
def get_biography(id):
  return get_biography_by_id(id)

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
    