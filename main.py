# import requests
# from bs4 import BeautifulSoup

# # url = "https://www.amis-du-cinema.com/films/"
# # response = requests.get(url)

# # with open("page.html", "w", encoding="utf-8") as f:
#     #  f.write(response.text)

# with open("page.html", "r", encoding="utf-8") as f:
#     html = f.read()

# # print(response.status_code)
# # print(response.text)

# soup = BeautifulSoup(html, "html.parser")
# # print(soup.find("h3", class_="movie-subtitle")) # Affichera "Titre de la page"
# movies = soup.find_all("div", class_="movie-infos")
# print(movies)
import requests
from bs4 import BeautifulSoup
import json

with open("page.html", "r", encoding="utf-8") as f:
    html = f.read()

soup = BeautifulSoup(html, "html.parser")
articles = soup.find_all("article", class_="list-item")

films = []

for article in articles:
    film = {}

    # Titre
    titre = article.find("h2", class_="movie-title")
    film["titre"] = titre.get_text(strip=True) if titre else ""

    # Réalisateur
    subtitle = article.find("h3", class_="movie-subtitle")
    film["realisateur"] = subtitle.get_text(strip=True).replace("De ", "", 1) if subtitle else ""

    # Durée
    duree = article.find("span", class_="movie-duration")
    film["duree"] = duree.get_text(strip=True) if duree else ""

    # Public
    certif = article.find("span", class_="movie-certification")
    film["public"] = certif.get_text(strip=True) if certif else ""

    # Versions (VF, VO)
    versions = article.find_all("span", class_="movie-version")
    film["versions"] = [v.get_text(strip=True) for v in versions if v.get_text(strip=True)]

    # Affiche (image)
    img = article.find("img")
    film["affiche_url"] = img["src"] if img and img.get("src") else ""

    # URL du film
    link = article.find("a", class_="btn")
    film["url"] = link["href"] if link and link.get("href") else ""

    films.append(film)

# Sauvegarder en JSON
with open("films.json", "w", encoding="utf-8") as f:
    json.dump(films, f, ensure_ascii=False, indent=2)

print(f"{len(films)} films sauvegardés dans films.json")