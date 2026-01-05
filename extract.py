import requests
from dotenv import load_dotenv
import os

class Extract:

    def __init__(self):
        load_dotenv()

    def retrieve_spotify_token(self) -> str:
        client_id = os.getenv("SPOTIFYCLIENTID")
        client_secret = os.getenv("SPOTIFYCLIENTSECRET")
        url = "https://accounts.spotify.com/api/token"
        headers = {
            "Content-Type": "application/x-www-form-urlencoded"
        }
        payload = {
            "grant_type": "client_credentials",
            "client_id": client_id,
            "client_secret": client_secret
        }

        try:
            response = requests.post(url, headers=headers, data=payload)
            token = response.json().get("access_token")
            return str(token)
        except Exception as e:
            raise Exception(f"Failed to retrieve Spotify token: {str(e)}")

    def generate_data(self):
        spotify_token = self.retrieve_spotify_token()
