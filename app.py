from flask import Flask
from flask import render_template
from flask import request

import sqlite3

db = sqlite3.connect('boardgames.db')
cursor = db.cursor()
cursor.execute('select BOARD_GAME.name, COMPANY.name from BOARD_GAME, COMPANY where COMPANY.id == BOARD_GAME.company_id')
boardgamesandcompanies=cursor.fetchall()
cursor.execute('select * from GAME_MECHANIC')
gamemechanics=cursor.fetchall()
cursor.execute('select * from BOARD_GAME')
boardgames=cursor.fetchall()
cursor.execute('select * from BOARD_GAME_MECHANIC')
boardgamemechanics=cursor.fetchall()

app = Flask(__name__)

@app.route("/")
def home():
    return render_template(
    "home.html",
    boardgamesandcompanies=boardgamesandcompanies)

@app.route("/gamemechanics/")
def gamemechanicssearch():
    return render_template(
        "gamemechanics.html",
        gamemechanics=gamemechanics)

@app.route('/gamemechanics/submit', methods=['POST'])
def gamemechanicssubmit():
    selected_options = request.form.getlist('checkbox')
    if len(selected_options)==0:
        return render_template(
            "gamemechanics.html",
            gamemechanics=gamemechanics)
    boardgamesselectedmechanics=[]
    index=0
    indexes=[]
    for option in selected_options:
        boardgamesselectedmechanics.append([])
        indexes.append(index)
        for gamemechanic in gamemechanics:
            if gamemechanic[1]==option:
                for boardgamemechanic in boardgamemechanics:
                    if boardgamemechanic[1]==gamemechanic[0]:
                        boardgamesselectedmechanics[index].append(boardgames[boardgamemechanic[0]-1])
                index+=1
                continue
    return render_template(
        "gamemechanics.html",
        gamemechanics=selected_options,
        boardgamesselectedmechanics=boardgamesselectedmechanics,
        indexes=indexes)


    

@app.route("/playercount/")
def playercountsearch():
    return render_template("playercount.html")

@app.route("/playtime/")
def playtimesearch():
    return render_template("playtime.html")

@app.route("/playerage/")
def playeragesearch():
    return render_template("playerage.html")

@app.route("/expansions/")
def expansionssearch():
    return render_template("expansions.html")

@app.route("/company/")
def companysearch():
    return render_template("company.html")