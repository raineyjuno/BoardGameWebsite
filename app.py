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

cursor.execute('select distinct BOARD_GAME.name from BOARD_GAME, BOARD_GAME_EXPANSION where BOARD_GAME.id==BOARD_GAME_EXPANSION.board_game_id')
boardgameswithexpansions=cursor.fetchall()

cursor.execute('select * from EXPANSION')
expansions=cursor.fetchall()

cursor.execute('select * from BOARD_GAME_EXPANSION')
boardgameexpansions=cursor.fetchall()

cursor.execute('select * from COMPANY')
companies=cursor.fetchall()

minplayers=boardgames[0][2]
maxplayers=boardgames[0][3]
for boardgame in boardgames:
    minplayers=min(minplayers, boardgame[2])
    maxplayers=max(maxplayers, boardgame[3])

minplaytime=boardgames[0][4]
maxplaytime=boardgames[0][5]
for boardgame in boardgames:
    minplaytime=min(minplaytime, boardgame[4])
    maxplaytime=max(maxplaytime, boardgame[5])

minplayerage=boardgames[0][6]
for boardgame in boardgames:
    minplayerage=min(minplayerage, boardgame[6])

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
    return render_template(
        "playercount.html",
        minplayers=minplayers,
        maxplayers=maxplayers)

@app.route('/playercount/submit', methods=['POST'])
def playercountsubmit():
    players=request.form.get("playercount")
    try:
        players=int(players)
    except:
        return render_template(
        "playercount.html",
        minplayers=minplayers,
        maxplayers=maxplayers)
    boardgamesselectedplayercount=[]
    for boardgame in boardgames:
        if boardgame[2]<=players and boardgame[3]>= players:
            boardgamesselectedplayercount.append(boardgame)
    return render_template(
        "playercount.html",
        players=players,
        boardgamesselectedplayercount=boardgamesselectedplayercount)

@app.route("/playtime/")
def playtimesearch():
    return render_template(
        "playtime.html",
        minplaytime=minplaytime,
        maxplaytime=maxplaytime)

@app.route('/playtime/submit', methods=['POST'])
def playtimesubmit():
    minutes=request.form.get("playtime")
    try:
        minutes=int(minutes)
    except:
        return render_template(
        "playtime.html",
        minplaytime=minplaytime,
        maxplaytime=maxplaytime)
    boardgamesselectedplaytime=[]
    for boardgame in boardgames:
        if boardgame[4]<=minutes and boardgame[5]>= minutes:
            boardgamesselectedplaytime.append(boardgame)
    return render_template(
        "playtime.html",
        minutes=minutes,
        boardgamesselectedplaytime=boardgamesselectedplaytime)

@app.route("/playerage/")
def playeragesearch():
    return render_template(
        "playerage.html",
        minplayerage=minplayerage)

@app.route('/playerage/submit', methods=['POST'])
def playeragesubmit():
    age=request.form.get("playerage")
    try:
        age=int(age)
    except:
        return render_template(
        "playerage.html",
        minplayerage=minplayerage)
    boardgamesselectedplayerage=[]
    for boardgame in boardgames:
        if boardgame[6]<=age:
            boardgamesselectedplayerage.append(boardgame)
    return render_template(
        "playerage.html",
        age=age,
        boardgamesselectedplayerage=boardgamesselectedplayerage)

@app.route("/expansions/")
def expansionssearch():
    return render_template(
        "expansions.html",
        boardgames=boardgameswithexpansions)

@app.route('/expansions/submit', methods=['POST'])
def expansionssubmit():
    selected_options = request.form.getlist('checkbox')
    if len(selected_options)==0:
        return render_template(
            "expansions.html",
            boardgames=boardgameswithexpansions)
    expansionsselectedboardgames=[]
    index=0
    indexes=[]
    for option in selected_options:
        expansionsselectedboardgames.append([])
        indexes.append(index)
        for boardgame in boardgames:
            if boardgame[1]==option:
                for boardgameexpansion in boardgameexpansions:
                    if boardgameexpansion[0]==boardgame[0]:
                        expansionsselectedboardgames[index].append(expansions[boardgameexpansion[1]-1])
                index+=1
                continue
    return render_template(
        "expansions.html",
        boardgames=selected_options,
        expansionsselectedboardgames=expansionsselectedboardgames,
        indexes=indexes)

@app.route("/company/")
def companysearch():
    return render_template(
        "company.html",
        companies=companies)

@app.route('/company/submit', methods=['POST'])
def companysubmit():
    selected_options = request.form.getlist('checkbox')
    if len(selected_options)==0:
        return render_template(
            "company.html",
            companies=companies)
    boardgamesselectedcompanies=[]
    index=0
    indexes=[]
    for option in selected_options:
        boardgamesselectedcompanies.append([])
        indexes.append(index)
        for company in companies:
            if company[1]==option:
                for boardgame in boardgames:
                    if boardgame[7]==company[0]:
                        boardgamesselectedcompanies[index].append(boardgame)
                index+=1
                continue
    return render_template(
        "company.html",
        companies=selected_options,
        boardgamesselectedcompanies=boardgamesselectedcompanies,
        indexes=indexes)