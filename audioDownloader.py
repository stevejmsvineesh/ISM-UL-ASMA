import requests
import os
import re

urls = [
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/1.%20ar-rahman.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/2.%20ar-raheem.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/3.%20al-malik.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/4.%20al-qaddus.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/5.%20as-salam.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/6.%20al-mumin.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/7.%20al-muhaymin.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/8.%20al-aziz.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/9.%20al-jabbar.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/10.%20al-mutakabbir.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/11.%20al-khaliq.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/12.%20al-bari.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/13.%20al-musawwir.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/14.%20al-ghaffar.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/15.%20al-qahhar.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/16.%20al-wahhab.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/17.%20ar-razzaq.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/18.%20al-fattah.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/19.%20al-alim.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/20.%20al-qabid.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/21.%20al-basit.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/22.%20al-khafid.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/23.%20ar-rafi.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/24.%20al-muizz.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/25.%20al-mudhill.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/26.%20as-sami.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/27.%20al-basir.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/28.%20al-hakam.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/29.%20al-adl.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/30.%20al-latif.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/31.%20al-khabir.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/32.%20al-halim.mp3",
    "https://quranaudio.myislam.org/audio/99%20names%20of%20Allah/audio/33.%20al-azeem.mp3"
]

os.makedirs("downloads", exist_ok=True)

for url in urls:
    match = re.search(r'/audio/(\d+)\.', url)
    if not match:
        continue

    number = match.group(1)
    filename = f"downloads/{number}.mp3"

    try:
        response = requests.get(url, timeout=15)
        if response.status_code == 200:
            with open(filename, "wb") as f:
                f.write(response.content)
            print(f"Downloaded: {filename}")
        else:
            print(f"Failed ({response.status_code}): {url}")
    except Exception as e:
        print(f"Error downloading {url}: {e}")
