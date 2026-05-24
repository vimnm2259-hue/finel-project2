import requests
import json

movies = {
    "movie1.jpg": "Avengers:_Endgame",
    "movie2.jpg": "Joker_(2019_film)",
    "movie3.jpg": "Inception",
    "movie4.jpg": "Interstellar_(film)",
    "movie5.jpg": "The_Matrix"
}

for filename, title in movies.items():
    print(f"Searching Wikipedia for {title}...")
    try:
        res = requests.get(f"https://en.wikipedia.org/api/rest_v1/page/summary/{title}")
        if res.status_code == 200:
            data = res.json()
            img_url = data.get("originalimage", {}).get("source") or data.get("thumbnail", {}).get("source")
            if img_url:
                print(f"Downloading from {img_url}")
                img_data = requests.get(img_url).content
                with open(f"images/{filename}", "wb") as f:
                    f.write(img_data)
                print(f"Successfully saved {filename}")
            else:
                print(f"No image found for {title}")
        else:
            print(f"API returned {res.status_code} for {title}")
    except Exception as e:
        print(f"Error for {title}: {e}")

