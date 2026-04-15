#!/bin/bash

# Inicia Flask en segundo plano para atender la interfaz web en el puerto 5000.
python3 /app/app.py &
# Inicia TensorFlow Serving para exponer el modelo en el puerto REST 8501.
# Flask consulta este endpoint para obtener predicciones.
tensorflow_model_server --rest_api_port=8501 --model_name=cifar10_cnn_model --model_base_path=/models/cifar10_cnn_model
