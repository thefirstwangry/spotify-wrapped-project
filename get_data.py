# get_data.py

import spotipy
from spotipy.oauth2 import SpotifyOAuth
from config import CLIENT_ID, CLIENT_SECRET, REDIRECT_URI, SCOPE 
# ... (其他 import 保持不變) ...

def authenticate_spotify():
    auth_manager = SpotifyOAuth(
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        redirect_uri=REDIRECT_URI,
        scope=SCOPE,
        cache_path=".spotify_cache",
        open_browser=True 
    )
    
    # 創建 Spotify 實例。如果沒有 token，這行會觸發手動授權流程。
    sp = spotipy.Spotify(auth_manager=auth_manager)
    
    return sp

def get_top_data(sp):
    print("show ur top 10 song plays in current 2 quater years")
    top_tracks = sp.current_user_top_tracks(limit = 50,time_range ='medium_term')

    for i, track in enumerate(top_tracks['items']):
        artist_name =', '.join([artist['name'] for artist in track['artists']])
        print(f"No.{i+1:02d} | 歌曲: {track ['name']} | 藝人: {artist_name} | 專輯: {track['album']['name']}")    

if __name__ == '__main__':
    try:
        # 進行驗證，這會觸發瀏覽器授權
        spotify_client = authenticate_spotify()
        
        # 成功驗證後，獲取數據
        get_top_data(spotify_client)
        
    except Exception as e:
        print(f"程式運行發生錯誤: {e}")