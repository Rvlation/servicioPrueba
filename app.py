
from flask import Flask 

app = Flask (__name__)

@app.route("/")
def inicio():
 return "Servicio HERRAMIENTA TIC Funcionando"

app.run(host="0.0.0.0",
port=5000)
