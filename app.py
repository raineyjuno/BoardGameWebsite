from flask import Flask
from flask import render_template

import sqlite3

db = sqlite3.connect('boardgames.db')
cursor = db.cursor()
cursor.execute('select BOARD_GAME.name, COMPANY.name from BOARD_GAME, COMPANY where COMPANY.id == BOARD_GAME.company_id')
boardgames=cursor.fetchall()

app = Flask(__name__)

@app.route("/")
def home():
    return render_template(
    "home.html",
    boardgames=boardgames)

@app.route("/gamemechanics/")
def gamemechanics():
    return render_template("gamemechanics.html")

@app.route("/playercount/")
def playercount():
    return render_template("playercount.html")

@app.route("/playtime/")
def playtime():
    return render_template("playtime.html")

@app.route("/playerage/")
def playerage():
    return render_template("playerage.html")

@app.route("/expansions/")
def expansions():
    return render_template("expansions.html")

@app.route("/company/")
def company():
    return render_template("company.html")