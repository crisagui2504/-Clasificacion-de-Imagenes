# Proyecto de Clasificacion de Imagenes con CNN

Esta aplicacion usa TensorFlow Serving para desplegar un modelo entrenado con CIFAR-10 y Flask para ofrecer una interfaz web.

La interfaz fue adaptada al documento de "Proyecto de Investigacion de Operaciones", incluyendo:
- objetivo del proyecto de IA;
- actividades A-J (definicion, datos, preprocesamiento, arquitectura, entrenamiento, ajuste, evaluacion y documentacion);
- textos y resultados en espanol.

## Que es, para que sirve y como funciona

- Que es:
  Un modulo de despliegue que une backend Flask + servidor de inferencia TensorFlow Serving.
- Para que sirve:
  Permite usar el modelo CNN desde navegador, cargando imagenes y mostrando probabilidades.
- Como funciona:
  1. `start.sh` inicia Flask y TensorFlow Serving.
  2. `app.py` recibe imagenes y las preprocesa.
  3. `app.py` consulta el endpoint REST `localhost:8501`.
  4. `result.html` renderiza probabilidades por clase.

## Requisitos

- Docker Desktop

## Como ejecutar

1. Abrir una terminal en esta carpeta (`solution/deploy`).
2. Construir la imagen:

```bash
docker build -t image-classification .
```

3. Iniciar el contenedor:

```bash
docker run -p 5005:5000 image-classification
```

4. Abrir la web en:
   `http://localhost:5005`

## Como usar

1. Entrar a `http://localhost:5005`.
2. Seleccionar una o varias imagenes.
3. Hacer clic en `Clasificar`.
4. Revisar probabilidades por clase para cada imagen cargada.
