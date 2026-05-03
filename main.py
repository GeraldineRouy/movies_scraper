from builtins import id

import requests
from bs4 import BeautifulSoup
import json

from flask.json import tag

url = "https://www.amis-du-cinema.com/films/"
response = requests.get(url)
html = response.text
soup = BeautifulSoup(html, "html.parser")
articles = soup.find_all("article", class_="list-item")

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



# with open(response.text, "r", encoding="utf-8") as f:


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
    desc_url = link["href"] if link and link.get("href") else ""

    film["url"] = desc_url

    # Description du film

    response = requests.get(desc_url)
    html = response.text
    soup = BeautifulSoup(html, "html.parser")
    div_movie_content = soup.find("div", id="single-movie-content")
    movie_article = div_movie_content.select_one("article")
    div_description = movie_article.find("div") if movie_article else None
    film["description"] = div_description.get_text(strip=True)
    films.append(film)
    print("film: ", film["titre"], " - description scrapped")

    # Date de sortie
    div_single_movie_content_top_header = ((div_movie_content
                                           .find("div", id="single-movie-content-top")
                                           .find("div", id="single-movie-content-top-header"))
                                           .find("aside"))
    film["date_sortie"] = div_single_movie_content_top_header.find("div", id="movie-detail-date").get_text(strip=True).replace("Date de sortie :", "", 1)





    print("date de sortie : ", film["date_sortie"], " - date de sortie scrapped")

    # Genres
    film["genres"] = (div_single_movie_content_top_header
                      .find("div", id="movie-detail-genres")
                      .get_text(strip=True))
    print("genres : ", film["genres"], " - genres scrapped")


    # Bande annonce via url pour lecteur YT

    a_tag_href = (div_movie_content
                         .find("div", id="single-movie-content-cta")
                         .find("a", href=True))
    film["bande_annonce_url"] = a_tag_href["href"] if a_tag_href else ""
    print("bande annonce url : ", film["bande_annonce_url"], " - bande annonce url scrapped")



# Sauvegarder en JSON
with open("films.json", "w", encoding="utf-8") as f:
    json.dump(films, f, ensure_ascii=False, indent=2)

print(f"{len(films)} films sauvegardés dans films.json")