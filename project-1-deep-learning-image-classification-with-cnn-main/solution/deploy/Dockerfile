# Imagen base que incluye TensorFlow Serving.
# Se usa para exponer el modelo entrenado mediante API REST/gRPC.
FROM tensorflow/serving:latest

# Instalación de Python y pip para ejecutar Flask dentro del mismo contenedor.
RUN apt-get update && apt-get install -y \
    python3-pip \
    python3-dev \
    && apt-get clean

# Dependencias de la aplicación web (Flask, requests, numpy, pillow).
COPY requirements.txt /app/requirements.txt
RUN pip3 install -r /app/requirements.txt

# Copia el modelo exportado en formato SavedModel a la ruta esperada por TF Serving.
COPY /final_cnn_model /models/cifar10_cnn_model/1
# Copia el backend Flask, plantillas HTML y carpeta de subidas.
COPY app.py /app/app.py
COPY templates /app/templates
COPY uploads /app/uploads
# Script de arranque que levanta Flask y TensorFlow Serving juntos.
COPY start.sh /start.sh
RUN chmod +x /start.sh

# Nombre lógico del modelo que usará el servidor de inferencia.
ENV MODEL_NAME=cifar10_cnn_model

# Puerto expuesto por Flask dentro del contenedor.
EXPOSE 5000

# Punto de entrada del contenedor.
ENTRYPOINT ["/bin/bash", "/start.sh"]
