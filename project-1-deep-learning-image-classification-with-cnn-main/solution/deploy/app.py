import json
import os

import numpy as np
import requests
from PIL import Image
from flask import Flask, render_template, request, send_from_directory

# Esta aplicación Flask es la interfaz web del proyecto.
# Sirve para recibir imágenes del usuario, enviarlas al modelo desplegado
# en TensorFlow Serving y mostrar probabilidades de clasificación por clase.
app = Flask(__name__)

# Lista de clases que el modelo puede predecir (CIFAR-10 en español).
class_names = [
    "avion",
    "automovil",
    "pajaro",
    "gato",
    "venado",
    "perro",
    "rana",
    "caballo",
    "barco",
    "camion",
]

# Carpeta local donde se guardan temporalmente las imágenes cargadas.
# Se crea automáticamente si no existe.
UPLOAD_FOLDER = os.path.join(app.root_path, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def preprocess_image(image_path):
    # Convierte la imagen cargada al formato que espera el modelo:
    # 1) tamaño 32x32, 2) arreglo NumPy, 3) normalización [0, 1].
    image = Image.open(image_path)
    image = image.resize((32, 32))
    image = np.array(image) / 255.0
    return image


def get_prediction(image_path):
    # Llama al endpoint REST de TensorFlow Serving para inferencia.
    # Envía una sola imagen dentro de "instances" y devuelve la salida
    # de probabilidades por clase.
    url = "http://localhost:8501/v1/models/cifar10_cnn_model:predict"
    image = preprocess_image(image_path)
    data = json.dumps({"instances": image[None, ...].tolist()})
    headers = {"content-type": "application/json"}
    response = requests.post(url, data=data, headers=headers)
    predictions = json.loads(response.text)["predictions"]
    return predictions


@app.route("/")
def upload_form():
    # Página principal: formulario de carga y contexto del proyecto.
    return render_template("upload.html")


@app.route("/upload", methods=["POST"])
def upload_image():
    # Procesa una o varias imágenes del formulario:
    # las guarda, solicita predicción y construye resultados para la vista.
    if "files[]" not in request.files:
        return "No se recibieron archivos"
    files = request.files.getlist("files[]")
    results = []
    for file in files:
        if file and file.filename != "":
            file_path = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(file_path)
            predictions = get_prediction(file_path)
            results.append((file.filename, predictions))
    return render_template("result.html", results=results, class_names=class_names)


@app.route("/uploads/<filename>")
def send_file(filename):
    # Permite servir las imágenes subidas para mostrarlas en result.html.
    return send_from_directory("uploads", filename)


if __name__ == "__main__":
    # Inicia el servidor Flask escuchando en todas las interfaces.
    app.run(host="0.0.0.0", port=os.getenv("PORT", default=5000))
