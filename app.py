from flask import Flask, render_template, request, redirect, url_for
import json
import subprocess

app = Flask(__name__)

def load_films():
    with open("films.json", "r", encoding="utf-8") as f:
        return json.load(f)

@app.route("/")
def index():
    films = load_films()

    # Recherche par titre
    q = request.args.get("q", "").strip()
    if q:
        films = [f for f in films if q.lower() in f["titre"].lower()]

    # Filtre par version
    version = request.args.get("version", "").strip()
    if version:
        films = [f for f in films if version in f.get("versions", [])]

    # Tri
    tri = request.args.get("tri", "titre")
    if tri == "titre":
        films.sort(key=lambda f: f["titre"].lower())
    elif tri == "duree":
        films.sort(key=lambda f: f.get("duree", ""))

    return render_template("index.html", films=films, query=q, version=version, tri=tri)

@app.route("/film/<slug>")
def film_detail(slug):
    films = load_films()
    film = None
    for f in films:
        if f["url"].rstrip("/").split("/")[-1] == slug:
            film = f
            break
    if not film:
        return render_template("404.html"), 404
    return render_template("film.html", film=film)

@app.route("/actualiser")
def actualiser():
    subprocess.run(["python", "main.py"])
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)