# SuperSimpleDev YouTube Image Downloader

[![Watch Video](https://i.ytimg.com/vi/G3e-cpL7ofc/hq720.jpg?sqp=-oaymwErCNAFEJQDSFryq4qpAx0IARUAAIhCGAHYAQHiAQoIGBACGAY4AUABuALzGA==&rs=AOn4CLCgdEgE8lHygiLUI-5MOsnIdi0GbA)](https://www.youtube.com/watch?v=G3e-cpL7ofc)

A beginner-friendly Python script that downloads numbered images used in the SuperSimpleDev YouTube HTML and CSS tutorial.

The downloader currently supports two image categories:

- **Video thumbnails** (`.webp`)
- **Channel profile pictures** (`.jpeg`)

It automatically creates the necessary directories and saves downloaded images locally, allowing learners to follow the tutorial without manually downloading each image.

**No third-party Python packages are required.** The script uses Python's built-in `urllib` and `pathlib` libraries.

## Features

- Downloads numbered image sequences automatically.
- Supports multiple image categories.
- Downloads video thumbnails in WebP format.
- Downloads channel profile pictures in JPEG format.
- Saves each category in its own directory.
- Automatically creates output directories.
- Allows configuration of image URL patterns and download ranges.
- Uses a reusable download function that accepts a URL and destination path.
- Validates server responses before saving images.
- Reports successful and failed downloads separately for each category.
- Handles common HTTP, timeout, and network errors.
- Uses Python's standard library without external dependencies.

## Requirements

- Python 3.8 or newer.
- An active internet connection.
- Permission to download the tutorial images.

No additional packages need to be installed.

## 1. Download this project

You can obtain the project in either of the following ways.

### Option A: Download as a ZIP file

1. Open this repository on GitHub.
2. Click the green **Code** button.
3. Select **Download ZIP**.
4. Extract the ZIP file to a folder on your computer.
5. Open a terminal or command prompt in the extracted project folder.

### Option B: Clone using Git

If Git is installed, run:

```bash
git clone https://github.com/devbojack/supersimpledev-youtube-image-downloader-script.git
cd supersimpledev-youtube-image-downloader-script
```

## 2. Run the downloader

Open a terminal in the project folder.

**Windows:**

```powershell
py download-script.py
```

If the `py` command is unavailable, try:

```powershell
python download-script.py
```

**macOS or Linux:**

```bash
python3 download-script.py
```

The script will:

1. Start downloading the configured thumbnails.
2. Download the corresponding channel profile pictures.
3. Create the output directories automatically if they do not already exist.
4. Display the download status in the terminal.
5. Generate a summary showing successful and failed downloads.


## 3. Find your downloaded images

After execution, your project directory will look similar to this:

```text
supersimpledev-youtube-image-downloader-script/
│
├── download-script.py
├── README.md
│
├── thumbnails/
│   ├── thumbnail_1.webp
│   ├── thumbnail_2.webp
│   ├── thumbnail_3.webp
│   └── ...
│
└── channel-profile-pics/
    ├── channel_1.jpeg
    ├── channel_2.jpeg
    ├── channel_3.jpeg
    └── ...
```

The downloaded image files are stored on your computer.

## 4. Troubleshooting

### `python` or `py` is not recognized

Install Python from [python.org](https://www.python.org/downloads/). On Windows, select the option to add Python to PATH during installation.

### HTTP 404 — Not Found

The requested image may not exist. Check the URL pattern and make sure the start and end numbers match the tutorial's image numbering.

### HTTP 403 — Forbidden

The website may restrict automated downloads or require authorization. Check the website's terms and use only access methods permitted by the website and tutorial owner. Do not try to bypass access controls.

### The server response is not identified as an image

The server may have returned a webpage, an error message, or a response with a non-image content type. Open the generated image URL in your browser to check it.

### Some images download while others fail

Some image numbers may be missing or unavailable. Check the failed numbers in the terminal output and verify whether those images exist in the tutorial.

## Responsible use

Use this script only for images you are authorized to access and download. Respect the website's terms of service, copyright, rate limits, and access restrictions. Avoid sending excessive requests. This project does not bypass logins, paywalls, anti-bot protections, or other access controls.

## Contributing

Suggestions and improvements are welcome. If you find a problem, open a GitHub issue and include:

- Your operating system
- Your Python version
- The error message (remove private information, passwords, and tokens)
