from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/", methods=["GET"])
def inicio():

    return jsonify({
        "sistema": "TechRepair System",
        "mensaje": "Servicio REST funcionando correctamente"
    })


@app.route("/api/estado", methods=["GET"])
def estado():

    return jsonify({
        "servicio": "TechRepair API",
        "estado": "Activo",
        "tecnologia": "Python y Flask"
    })


if __name__ == "__main__":

    print("================================")
    print("   TECHREPAIR - SERVICIO REST")
    print("================================")

    app.run(host="127.0.0.1", port=5001, debug=False)
