#!/usr/bin/env python3
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

"""
    Download a numbered series of WebP images for 
    supersimple youtube exercise tutorial.
"""

BASE_URL = "https://supersimple.dev/exercises/youtube/thumbnails/thumbnail-{}.webp"
START_NUMBER = 1
END_NUMBER = 12
OUTPUT_DIR = Path("thumbnails")


def download_image(number: int) -> bool:
    """
        Downloads one image.
        Return True on success, otherwise False.
    """
    url = BASE_URL.format(number)
    destination = OUTPUT_DIR / f"thumbnail_{number}.webp"

    request = Request(
        url,
        headers={"User-Agent": "Tutorial-WebP-Downloader/1.0"},
    )

    try:
        with urlopen(request, timeout=50) as response:
            content_type = response.headers.get("Content-Type", "").lower()
            data = response.read()

        # This avoids saving an HTML error page with a .webp extension.
        if "image/" not in content_type:
            print(f"Skipped {number}: response was not identified as an image.")
            return False

        if not data:
            print(f"Skipped {number}: the response was empty.")
            return False

        destination.write_bytes(data)
        print(f"Downloaded {number}: {destination}")
        return True

    except HTTPError as error:
        print(f"Skipped {number}: HTTP {error.code}")
    except (URLError, TimeoutError, OSError) as error:
        print(f"Failed {number}: {error}")

    return False


def main() -> None:
    if START_NUMBER > END_NUMBER:
        raise ValueError("START_NUMBER must be less than or equal to END_NUMBER.")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    successful = 0
    failed = 0

    total = END_NUMBER - START_NUMBER + 1
    print(f"Starting download of {total} image(s)...")

    for number in range(START_NUMBER, END_NUMBER + 1):
        if download_image(number):
            successful += 1
        else:
            failed += 1

    print("\nDownload finished.")
    print(f"Successful: {successful}")
    print(f"Skipped/failed: {failed}")
    print(f"Output folder: {OUTPUT_DIR.resolve()}")


if __name__ == "__main__":
    main()
