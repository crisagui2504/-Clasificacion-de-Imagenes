# Proyecto 1 - Clasificacion de Imagenes con CNN

Esta carpeta contiene los archivos principales del proyecto.

- `project.ipynb`: notebook con entrenamiento y evaluacion del modelo.
- `Report on Deep Learning Image Classification Project.pdf`: reporte del proyecto.
- `deploy/`: archivos para desplegar el modelo con Flask y TensorFlow Serving.
- `samples/`: imagenes de ejemplo para pruebas.

## Que es, para que sirve y como funciona

- Que es:
  La carpeta de trabajo tecnico del proyecto (entrenamiento + evidencias + despliegue).
- Para que sirve:
  Centraliza los archivos necesarios para reproducir y presentar resultados.
- Como funciona:
  1. `project.ipynb` genera el modelo.
  2. El modelo exportado se mueve a `deploy/final_cnn_model`.
  3. `deploy/` levanta una app web para inferencia.
