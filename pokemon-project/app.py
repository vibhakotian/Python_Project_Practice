from flask import Flask,render_template,request
from comparison import compare_pokemon
from pokemon import get_pokemon

app=Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search",methods=["POST"])
def search():
    name=request.form.get('pokemon_name')
    pokemon=get_pokemon(name)
    if pokemon is None:
        return render_template("error.html")
    return render_template("pokemon.html",pokemon=pokemon)

@app.route("/compare",methods=["GET","POST"])
def compare():
    if request.method=="GET":
        return render_template("compare.html")
    elif request.method=="POST":
        pokemon1=request.form.get('pokemon1')
        pokemon2=request.form.get('pokemon2')
        data1=get_pokemon(pokemon1)
        data2=get_pokemon(pokemon2)
        if data1 is None or data2 is None :
            return render_template('error.html')
        else:
            result=compare_pokemon(data1,data2)
            return render_template("compare.html",result=result)

    

if __name__=="__main__":
    app.run(debug=True)