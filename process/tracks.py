import logging
from urllib.parse import quote
from actions.tracks import get_dest_track_by_title, post_track
from actions.artists_tracks import get_dest_artist_track, post_artist_track 
from actions.artists import get_dest_artist_by_name

def check_beatport_tracks(track):
  escaped_title = quote(track['title'], safe='')
  exist = get_dest_track_by_title(escaped_title)
  
  if exist is None:
    body = {
        "image_url":track["image_url"],
        "title":track["title"],
        "label":track["label"],
        "genre":track["genre"],
        "bpm":track["bpm"],
        "key":track["key"],
        "released":track["released"],
        "price":track["price"],
    }
    response = post_track(body)
    if response:  
      logging.info(f"Creada canción: {track['title']}")
  else:
    logging.info(f"La canción: {track['title']} ya existe en la base de destino.")
  
  if track['artists'] is not None:
    for artist in track['artists']:
      artist_name = quote(artist['artist']['name'], safe='')
      new_artist = get_dest_artist_by_name(artist_name)
      if new_artist is not None:
        artist_id = new_artist['id']
        track = get_dest_track_by_title(escaped_title)
        exist = get_dest_artist_track(artist_id, track['id'])
        
        if exist is None:
          body = {
              "artist_id":artist_id,
              "track_id":track["id"],
          }
          response = post_artist_track(body)
          if response:  
            logging.info(f"Creado relacion del artista: {artist['artist']['name']} con la canción {track['title']}")
        else:
          logging.info(f"El artista: {artist['artist']['name']} ya tiene la canción {track['title']} asignada en la base de destino.")
      
  