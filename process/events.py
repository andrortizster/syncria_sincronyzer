import logging
from urllib.parse import quote
from actions.cities import get_dice_city_by_id,get_dest_cities_by_name,get_fever_city_by_id
from actions.countries import get_dice_countries_by_id, get_dest_countries_by_Name
from actions.venues import get_dest_venue_by_name, post_venue, get_dest_venue_by_name_and_area
from actions.areas import get_dest_area_by_name
from actions.events import get_dest_event_by_name,post_event, get_dest_event_artist, post_event_artist,get_dest_event_by_name_venue_area
from actions.artists import get_dest_artist_by_name

def check_dice_events(event):
  city = event['venues']['cities']['name']
  country_id = event['venues']['cities']['countryId']
  country = get_dice_countries_by_id(country_id)
  dest_country = get_dest_countries_by_Name(country['name'])  
  logging.info(f"Ciudad asociada:{city}")
  escaped_venue = quote(event['venues']['name'], safe='')
  logging.info(f"Venue asociado:{escaped_venue}")
  dest_city = get_dest_cities_by_name(city,dest_country['id'])
  venue = get_dest_venue_by_name(escaped_venue,dest_city['id'])
  escaped_event = quote(event['name'], safe='')
  exist = None
  exist = get_dest_event_by_name(escaped_event,venue['id']) 
   
  if exist is None:
    body = {
      "name":event['name'],
      "date":event['date'],
      "venue_id":venue['id'],
      "price":event['price'],
      "link":event['link'],
      "image":event['image'],
      "tag":event['tag'],
      "description":event['description']
    }
    response = post_event(body)
    exist = response
    if response:  
      logging.info(f"Creado evento: {event['name']}")

  else:
    logging.info(f"El evento: {event['name']} de la ciudad {city} ya existe en la base de destino.")
  
  logging.info('Procesando artistas del evento')

  for artist in event['artists']:
      if len(artist['artist']["name"])>0:
        logging.info(f"Artista: {artist['artist']["name"]}") 
        escaped_artist = quote(artist['artist']["name"], safe='')
        dest_artist = get_dest_artist_by_name(escaped_artist)
        logging.info(dest_artist)
        if dest_artist:  
          event_artist = get_dest_event_artist(dest_artist['id'],exist['id'])
          if event_artist is None:
            body = {
              "artist_id":dest_artist['id'],
              "event_id":exist['id']
            }
            post_event_artist(body)
          else:
            logging.info('La relación del artista con el evento ya se encuentra en la bd de destino')
        else:
          logging.info('El artista no se encuentra en la bd de destino')

def check_ra_events(event):
  area = event['area']
  dest_area = get_dest_area_by_name(area['urlName'])
  logging.info(f"Area del evento: {area['urlName']} con id {dest_area['id']} en la base de destino.") 
  venue = event['venue']
  escaped_venue = quote(venue['name'], safe='')
  logging.info(f"Venue del evento: {venue['name']}") 
  dest_venue = get_dest_venue_by_name_and_area(escaped_venue, dest_area['id'])
  escaped_title = quote(event['title'], safe='')
  exist = get_dest_event_by_name_venue_area(escaped_title,dest_venue['id'],dest_area['id'])
   
  
  if exist is None:
    body = {
      "name":event['title'],
      "title":event['title'],
      "date":event['date'],
      "start_time":event['startTime'],
      "end_time":event['endTime'],
      "time":event['time'],
      "cost":event['cost'],
      "is_festival":event['isFestival'],
      "date_updated":event['dateUpdated'],
      "content":event['content'],
      "minimum_age":event['minimumAge'],
      "is_ticketed":event['isTicketed'],
      "hide_from_listings":event['hideFromListings'],
      "index":event['index'],
      "live":event['live'],
      "new_event_form":event['newEventForm'],
      "date_posted":event['datePosted'],
      "date_created":event['dateCreated'],
      "submission_source":event['submissionSource'],
      "ticket_fee_type":event['ticketFeeType'],
      "approval_status":event['approvalStatus'],
      "visibility":event['visibility'],
      "ticketing_system":event['ticketingSystem'],
      "flyer_front":event['flyerFront'],
      "flyer_back":event['flyerBack'],
      "embargo_date":event['embargoDate'],
      "listing_item_id":event['listingItemId'],
      "auto_approved":event['autoApproved'],
      "venue_id":dest_venue['id'],
      "area_id":dest_area['id']
    }
    response = post_event(body)
    exist = response
    if response:  
      logging.info(f"Creado evento: {event['name']}")

  else:
    logging.info(f"El evento: {event['title']} del area {dest_area['url_name']} ya existe en la base de destino.")
  
  logging.info('Procesando artistas del evento')

  for artist in event['artists']:
    if len(artist['artist']["name"])>0 and exist is not None:
      logging.info(exist)
      logging.info(f"Artista: {artist['artist']["name"]}") 
      escaped_artist = quote(artist['artist']["name"], safe='')
      dest_artist = get_dest_artist_by_name(escaped_artist)
      logging.info(dest_artist)
      if dest_artist:  
        event_artist = get_dest_event_artist(dest_artist['id'],exist['id'])
        if event_artist is None:
          body = {
            "artist_id":dest_artist['id'],
            "event_id":exist['id']
          }
          post_event_artist(body)
        else:
          logging.info('La relación del artista con el evento ya se encuentra en la bd de destino')
      else:
        logging.info('El artista no se encuentra en la bd de destino')  

def check_fever_events(event):
  city = get_fever_city_by_id(event['venue']['cityId'])
  dest_city = get_dest_cities_by_name(city['name'])
  venue = event['venue']
  escaped_venue = quote(venue['name'], safe='')
  logging.info(f"Venue del evento: {venue['name']}") 
  dest_venue = get_dest_venue_by_name(escaped_venue, dest_city['id'])
  escaped_title = quote(event['title'], safe='')
  exist = get_dest_event_by_name(escaped_title,dest_venue['id'])
   
  
  if exist is None:
    body = {
      "name":event['title'],
      "title":event['title'],
      "venue_id":event['venueId'],
      "image_url":event['image_url'],
      "event_url":event['event_url'],
      "rating":event['rating'],
      "reviews_count":event['reviews_count'],
      "date_range":event['date_range'],
      "original_price":event['original_price'],
      "discounted_price":event['discounted_price'],
      "discount_label":event['discount_label'],
      "duration":event['duration'],
      "accesibility":event['accesibility'],
      "age_requirements":event['age_requirements'],
    }
    response = post_event(body)
    exist = response
    if response:  
      logging.info(f"Creado evento: {event['name']}")

  else:
    logging.info(f"El evento: {event['title']} del area {dest_area['url_name']} ya existe en la base de destino.")
  
  logging.info('Procesando artistas del evento')

  for artist in event['artists']:
    if len(artist['artist']["name"])>0 and exist is not None:
      logging.info(exist)
      logging.info(f"Artista: {artist['artist']["name"]}") 
      escaped_artist = quote(artist['artist']["name"], safe='')
      dest_artist = get_dest_artist_by_name(escaped_artist)
      logging.info(dest_artist)
      if dest_artist:  
        event_artist = get_dest_event_artist(dest_artist['id'],exist['id'])
        if event_artist is None:
          body = {
            "artist_id":dest_artist['id'],
            "event_id":exist['id']
          }
          post_event_artist(body)
        else:
          logging.info('La relación del artista con el evento ya se encuentra en la bd de destino')
      else:
        logging.info('El artista no se encuentra en la bd de destino')  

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