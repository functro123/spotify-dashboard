import spotipy
from spotipy.oauth2 import SpotifyOAuth
import pandas as pd
import sqlite3
import os
from dotenv import load_dotenv

load_dotenv()

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    scope="user-read-recently-played user-top-read"
))

# Get your 50 most recently played tracks
results = sp.current_user_recently_played(limit=50)
tracks = results['items']

rows = []
for item in tracks:
    track = item['track']
    rows.append({
        'played_at': item['played_at'],
        'track_name': track['name'],
        'artist': track['artists'][0]['name'],
        'album': track['album']['name'],
        'duration_ms': track['duration_ms'],
        'popularity': track['popularity']
    })

df = pd.DataFrame(rows)

# Save to SQLite database
conn = sqlite3.connect('data/spotify.db')
df.to_sql('plays', conn, if_exists='replace', index=False)
conn.close()

print(f"Saved {len(df)} tracks to database")