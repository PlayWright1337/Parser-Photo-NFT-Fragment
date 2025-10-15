import requests
from bs4 import BeautifulSoup
import os
url = "https://fragment.com/gifts"
headers = {
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "accept-encoding": "gzip, deflate",
    "accept-language": "ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7",
    "cookie": "stel_ssid=de3f6856f884b1b284_13781730345253242778; stel_dt=-180; cf_chl_rc_ni=1; cf_clearance=nUsHI3Wp9kQh3JtL5HAjXmvUfcTyLPgXtxgwOcodcwk-1758934880-1.2.1.1-yCw1UHmAKMRFA8xseyaMXWV3DrrnwQ8h.uDUXVqk57lDIkDKej9qM8vbvpWcFHOt8PWR5p8ZGzlhhs2b420ZzXsL3AalOZMl7U9jjDdV136k6EbG0s3.sYb76sErmm7emwI4M0XsREJdaEsws3pnAurxQI5k0AuOHZGMOrm50_uNDDCm1KN4n.mnOuiM4xxX4mSUNjmZLIOAdUjTWP05APK54DvQ5pJjsuvXMhYbB4k",
    "priority": "u=1, i",
    "referer": "https://fragment.com/",
    "sec-ch-ua": '"Chromium";v="140", "Not=A?Brand";v="24", "Google Chrome";v="140"',
    "sec-ch-ua-arch": "x86",
    "sec-ch-ua-bitness": "64",
    "sec-ch-ua-full-version": "140.0.7339.186",
    "sec-ch-ua-full-version-list": '"Chromium";v="140.0.7339.186", "Not=A?Brand";v="24.0.0.0", "Google Chrome";v="140.0.7339.186"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-model": "",
    "sec-ch-ua-platform": "Windows",
    "sec-ch-ua-platform-version": "19.0.0",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
}

response = requests.get(url, headers=headers, timeout=15)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

links = []
for img in soup.select("div.tm-main-filters-list img[src]"):
    src = img["src"].strip()
    if src.startswith("/file/"):
        links.append(f"https://fragment.com{src}")

os.makedirs("images", exist_ok=True)

for link in links:
    parts = link.split('/')
    try:
        gift_name = parts[-2] 
        ext = os.path.splitext(parts[-1])[1]
        filename = f"{gift_name}{ext}"
    except IndexError:
        filename = os.path.basename(link)

    filepath = os.path.join("images", filename)
    if not os.path.exists(filepath):
        img_data = requests.get(link, headers=headers, timeout=15).content
        with open(filepath, "wb") as f:
            f.write(img_data)

print(f"Downloaded {len(links)} images into 'images' folder")
