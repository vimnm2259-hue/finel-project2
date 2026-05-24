import requests
import json

shows = {
    "show1.jpg": "Stranger Things",
    "show2.jpg": "The Boys",
    "show3.jpg": "Breaking Bad",
    "show4.jpg": "Loki",
    "show5.jpg": "Money Heist"
}

for filename, query in shows.items():
    print(f"Searching for {query}...")
    try:
        res = requests.get(f"https://api.tvmaze.com/singlesearch/shows?q={requests.utils.quote(query)}")
        if res.status_code == 200:
            data = res.json()
            img_url = data.get("image", {}).get("original") or data.get("image", {}).get("medium")
            if img_url:
                print(f"Downloading from {img_url}")
                img_data = requests.get(img_url).content
                with open(f"images/{filename}", "wb") as f:
                    f.write(img_data)
                print(f"Successfully saved {filename}")
            else:
                print(f"No image found for {query}")
        else:
            print(f"API returned {res.status_code} for {query}")
    except Exception as e:
        print(f"Error for {query}: {e}")

