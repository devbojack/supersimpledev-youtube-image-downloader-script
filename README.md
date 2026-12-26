# supersimpledev YouTube WebP Images Downloader

A beginner-friendly Python script that downloads a numbered sequence of WebP images used in supersimpledev YouTube exercise tutorial. 
It saves the images locally so learners can follow the tutorial without downloading each image manually.

**No third-party Python packages are required.** 
The script uses Python's built-in `urllib` library, so you do not need to install `requests`.

## Features

- Downloads numbered image sequences automatically.
- Saves images into a `thumbnails` folder.
- Creates the output folder automatically.
- Lets you configure the image URL pattern and download range.
- Reports successful, missing, and failed downloads.
- Handles common HTTP and network errors.

## Requirements

- Python 3.8 or newer
- An internet connection
- Permission to download the tutorial images

You do not need to run `pip install requests` or install any other Python package.

## 1. Download this project

You can get the project in either of these ways.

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


## 2. Configure the downloader

Open `download-script.py` in a text editor or code editor. Find the configuration section near the top:

```python
BASE_URL = "https://supersimple.dev/exercises/youtube/thumbnails/thumbnail-{}.webp"
START_NUMBER = 1
END_NUMBER = 12
OUTPUT_DIR = Path("thumbnails")
```


## 3. Run the downloader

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

The script will start requesting each image in the configured range and print the result in your terminal.

## 4. Find your downloaded images

When the script finishes, open the `thumbanails` folder. Your project will look similar to this:

```text
webp-tutorial-downloader/
├── download-script.py
└── thumbnails/
    ├── image_1.webp
    ├── image_2.webp
    └── image_3.webp
```

The downloaded image files are stored on your computer. They are not automatically uploaded to GitHub.

## Troubleshooting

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
