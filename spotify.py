# Spotify Track Metadata Fetchee and Visualizer
import spotipy # Spotify API client library
import pandas as pd # Data manipulation library
import matplotlib.pyplot as plt # For visualizing data
from spotipy.oauth2 import SpotifyClientCredentials # For Spotify API authentication
import re # for regular expression operations

# set up Spotify API credentials
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id='38c28v1be81b4e28901873cd20c4ad0e', # Replace with your Spotify API client ID
    client_secret='7032e98a2b5c40738974ddda511f6c94' # Replace with your Spotify API  client secret
))

# Full track URL
track_url ="https://open.spotify.com/track/5yKz9IRNzuWJiwXERpfVY3"

# Extract Track ID from the URL
track_id = re.search(r'track/([a-zA-Z0-9])')

# Fetch track metadata using the Spotify API
track = sp.track(track_id)
print(track)

# Extract relevant metadata
track_data ={
    'Track Name': track['name'],
    'Artist': track['artists'][0]['name'],
    'Album': track['album']['name'],
    'Release Date': track['album']['release_date'],
    'Popularity': track['popularity'],
    'Duration (ms)': track.get('duration_ms', 0) / 6000, # Convert duration from milliseconds to minutes
}
# display the extracked metadata
print(f"\ntrack name: {track_data['Track Name']}")
print(f"Artist: {track_data['Artist']}")
print(f"Album: {track_data['Album']}")
print(f"Release Date: {track_data['Release Date']}")
print(f"Popularity: {track_data['Popularity']}")
print(f"Duration (min:): {track_data['Duration (ms)']:.2f}")


#cconvert metadata to dataframe
df = pd.DataFrame([track_data])
print("\nTrack Metadata DataFrame:")        
print(df)

#save metadata to CSV
df.to_csv('track_metadata.csv', index=False)
