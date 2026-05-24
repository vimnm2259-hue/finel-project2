import requests
import re
import json
import os

def download_poster(query, filename):
    print(f"Searching for {query}...")
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    
    # DuckDuckGo HTML search to extract the vqd token
    res = requests.get(f"https://html.duckduckgo.com/html/?q={requests.utils.quote(query)}", headers=headers)
    vqd_match = re.search(r'vqd=([\d-]+)', res.text)
    
    if not vqd_match:
        print(f"Could not find vqd for {query}")
        return
        
    vqd = vqd_match.group(1)
    
    params = (
        ('l', 'us-en'),
        ('o', 'json'),
        ('q', query),
        ('vqd', vqd),
        ('f', ',,,'),
        ('p', '1'),
        ('v7exp', 'a')
    )
    
    try:
        res = requests.get('https://duckduckgo.com/i.js', params=params, headers=headers)
        data = res.json()
        
        for result in data.get('results', []):
            img_url = result.get('image')
            if img_url:
                print(f"Downloading from {img_url}")
                img_data = requests.get(img_url, headers=headers, timeout=10).content
                with open(f"images/{filename}", "wb") as f:
                    f.write(img_data)
                print(f"Successfully saved {filename}")
                return
    except Exception as e:
        print(f"Error for {query}: {e}")

movies = {
    "movie1.jpg": "Avengers Endgame movie poster",
    "movie2.jpg": "Joker movie poster 2019",
    "movie3.jpg": "Inception movie poster",
    "movie4.jpg": "Interstellar movie poster",
    "movie5.jpg": "The Matrix movie poster",
    "show1.jpg": "Stranger Things series poster",
    "show2.jpg": "The Boys series poster",
    "show3.jpg": "Breaking Bad series poster",
    "show4.jpg": "Loki series poster",
    "show5.jpg": "Money Heist series poster",
}

for filename, query in movies.items():
    download_poster(query, filename)
