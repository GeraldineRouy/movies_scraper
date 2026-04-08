import requests
from bs4 import BeautifulSoup

BASE_URL = "https://www.amis-du-cinema.com"
HEADERS = {"User-Agent": "Mozilla/5.0"}

def get_soup(url):
    resp = requests.get(url, headers=HEADERS, timeout=15)
    resp.raise_for_status()
    return BeautifulSoup(resp.text, "lxml")

# Test
soup = get_soup(BASE_URL)
print(soup.title.text)

