# Cinéma Scraper — Les Amis du Cinéma

Application web Flask qui scrape les films et séances depuis
[amis-du-cinema.com](https://www.amis-du-cinema.com/) et les affiche.

## Installation

```bash
git clone https://github.com/TON_USERNAME/cinema-scraper.git
cd cinema-scraper
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Utilisation

Scraper les données :

```bash
python main.py
```

Lancer le site :

```bash
python app.py
```

Ouvrir http://localhost:5000

## Fonctionnalités

- Scraping automatique (BeautifulSoup)
- Stockage JSON
- Affichage Flask + Jinja2
- Recherche par titre
- Filtre par version (VF/VO)
- Tri alphabétique / durée
- Bouton actualiser
- Page détail film

## Technologies

- Python 3
- Flask
- BeautifulSoup4 + lxml
- HTML/CSS