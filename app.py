from statistics import mean
from flask import Flask ,jsonify, request

app = Flask (__name__)

@app.get("/")
def inicio():
 return "Servicio HERRAMIENTA TIC Funcionando"

@app.post("/procesar")
def procesar():
    datos = request.get_json(silent=True)

    if not isinstance(datos,dict):
        return jsonify(error="Enviar Jason con los Valores."),400

    valores=datos.get("valores")

    if not isinstance(valores, list) or not valores:
        return jsonify(error="El campo valores debe ser una lista con numeros."), 400

    promedio =mean(valores)

    return jsonify (cantidad=len(valores),promedio=promedio),200

if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000)
