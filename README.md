# Fragment Gifts Image Scraper

A tiny Python script that fetches and downloads gift images from https://fragment.com/gifts. It parses the page HTML, extracts image links, and saves the files locally into the `images/` directory.

![Preview](images/artisanbrick.webp)

## Features

- Scrapes the Fragment gifts page and collects image URLs (only links that start with `/file/`).
- Downloads images with readable file names derived from the link.
- Saves files into the `images/` folder.
- Prints a summary of how many images were downloaded.

## Requirements

- Python 3.8+ (tested on Windows)
- Dependencies:
  - `requests`
  - `beautifulsoup4`

Install dependencies:

```
pip install requests beautifulsoup4
```

## Quick Start

1. Ensure Python and dependencies are installed.
2. Run the script:

```
python main.py
```

3. When finished, you’ll see a message like:

```
Downloaded N images into 'images' folder
```

Images will be available in the `images/` directory.

## How it works

- The script requests the gifts page with a preconfigured set of headers (including a realistic User-Agent, Referer, and cookies) to pass protection mechanisms.
- It uses BeautifulSoup to parse HTML and extract `img[src]` elements inside `div.tm-main-filters-list`.
- For every image `src` beginning with `/file/`, the script constructs a full URL (`https://fragment.com/...`) and downloads it.
- File name is derived from the URL path, combining a human-friendly gift name and the original extension.

## Configuration

You can adjust behavior by editing variables in `main.py`:

- `url`: Target page (defaults to `https://fragment.com/gifts`).
- `headers`: Request headers, including `user-agent`, `referer`, and `cookie`.
- Output folder: change the string `"images"` wherever it appears to your preferred directory name.

### Important note about cookies and Cloudflare

The script includes a sample `cookie` value (e.g., `cf_clearance`) in headers. These values expire and are specific to your browser session and environment. If you get HTTP 403 errors or the script stops working:

- Open `https://fragment.com/gifts` in your browser and complete any challenge.
- From Developer Tools (Network tab), copy request headers (especially `cookie`, `user-agent`, `referer`).
- Paste updated values into `headers` in `main.py`.

Optionally, consider adding a proxy to `requests.get` calls if your network blocks or rate-limits you.

## Troubleshooting

- 403 Forbidden or empty results: Update your `headers` (cookies, user-agent). Complete the Cloudflare challenge in your browser and reuse those values.
- Timeouts or connection errors: Increase `timeout` in `requests.get(...)` or retry requests.
- Site layout changes: If Fragment updates their HTML structure, selectors like `div.tm-main-filters-list img[src]` may need to be adjusted.
- Duplicate or missing files: The current naming logic uses URL segments; if the site structure changes, filenames may need revisiting.

## Ethical and legal considerations

- Respect the website’s Terms of Service and robots.txt.
- Use this script for personal/educational purposes.
- Avoid high-frequency scraping; add delays, caching, and only download what you need.
- Do not share private cookies or session tokens publicly.

## Project structure

```
.
├── images/            # Downloaded images (created automatically)
└── main.py            # Scraper script
```

## Credits

- Python, Requests, BeautifulSoup
- Fragment (target site) — all content belongs to their respective owners.

## License

This repository does not specify a license. If you plan to distribute or modify, please add a license file (e.g., MIT) and comply with any applicable terms.
