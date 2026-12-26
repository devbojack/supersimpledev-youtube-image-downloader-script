import requests
import os


base_url = "https://supersimple.dev/exercises/youtube/thumbnails/thumbnail-{}.webp"
start = 1
end = 12

download_dir = "thumbnails"
os.makedirs(download_dir, exist_ok=True)

for x in range(start, end+1):
    url = base_url.format(x)

    try:
        response = requests.get(url, timeout=15)

        if response.status_code == 200:
            filename = f"thumbnail_{x}.webp"

            filepath = os.path.join(download_dir, filename)

            with open(filepath, "wb") as file:
                file.write(response.content)

            print(f"Downloaded: {filename}")

        else:
            print(f"Skipped image {f}: HTTP {response.status_code}")

    except requests.RequestException as e:
        print(f"Error downloading image {x}: {e}")

print("Download process completed")
