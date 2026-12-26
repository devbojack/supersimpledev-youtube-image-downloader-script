#!/usr/bin/env python3
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

"""
    Download a numbered series of WebP images for 
    supersimple youtube exercise tutorial.

    Download:
    1. Video thumbnails - .webp
    2. Channel profile pictures - .jpeg
"""

# IMAGE URLS
THUMBNAIL_BASE_URL = (
    "https://supersimple.dev/exercises/youtube/thumbnails/thumbnail-{}.webp"
)

CHANNEL_PROFILE_BASE_URL = (
    "https://supersimple.dev/exercises/youtube/channel-profile-pics/channel-{}.jpeg"
)

# Download range
START_NUMBER = 1
END_NUMBER = 12

# Output dirs
THUMBNAIL_OUTPUT_DIR = Path("thumbnails")
CHANNEL_PROFILE_OUTPUT_DIR = Path("channel-profile-pics")


def download_image(url: str, destination: Path) -> bool:
    """
        Downloads an image from a URL and save it to the destination
    """

    request = Request(
        url,
        headers={"User-Agent": "SuperSimpleDev-Downloader/1.0"},
    )

    try:
        with urlopen(request, timeout=50) as response:

            content_type = response.headers.get("Content-Type", "").lower()

            if not content_type.startswith("image/"):
                print(f"Skipped: Not an img - {url}")
                return False

            data = response.read()

        if not data:
            print(f"Skipped Empty response - {url}")
            return False

        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)

        print(f"Downloaded: {destination}")
        return True
    except HTTPError as error:
        print(f"HTTP Error {error.code}: {url}")

    except (URLError, TimeoutError, OSError) as error:
        print(f"Fialed: {error}")

    return False

def get_image_details(number: int, is_thumbnail: bool) -> tuple[str,Path]:
    """
        Determine image URL and destination based on image type
    """

    if is_thumbnail:
        url = THUMBNAIL_BASE_URL.format(number)
        destination = THUMBNAIL_OUTPUT_DIR / f"thumbnail_{number}.webp"
    else:
        url = CHANNEL_PROFILE_BASE_URL.format(number)
        destination = CHANNEL_PROFILE_OUTPUT_DIR / f"channel_{number}.jpeg"

    return url, destination


def download_category(is_thumbnail: bool) -> dict:
    """
        Download all images in a category
    """
    category = "Thumbnails" if is_thumbnail else "Channel Profiles"

    print(f"\nDownload {category}...")
    print("-" * 45)

    results = {
        "successful":0,
        "failed":0,
    }

    for number in range(START_NUMBER, END_NUMBER + 1):
        url, destination = get_image_details(number, is_thumbnail)

        if download_image(url, destination):
            results["successful"] += 1
        else:
            results["failed"] += 1

    return results


def main():
    if START_NUMBER > END_NUMBER:
        raise ValueError("START_NUMBER must be less than or equal to END_NUMBER.")

    thumbnail_results = download_category(is_thumbnail=True)
    profile_results = download_category(is_thumbnail=False)

    print("\n" + "=" * 45)
    print("DOWNLOAD SUMMARY")
    print("=" * 45)

    print("\nThumbnails:")
    print(f"Successful: {thumbnail_results["successful"]}")
    print(f"Failed: {thumbnail_results["failed"]}")

    print("\nChannel Profiles:")
    print(f"Successful: {profile_results["successful"]}")
    print(f"Failed: {profile_results["failed"]}")

    successful = (
        thumbnail_results["successful"] + profile_results["successful"]
    )

    failed = (
        thumbnail_results["failed"] + profile_results["failed"]
    )
    print("\nOverall:")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    print(f"Total: {successful + failed}")


if __name__ == "__main__":
    main()
