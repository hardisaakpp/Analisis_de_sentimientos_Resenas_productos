# Análisis de Sentimientos en Reseñas de Productos

Este proyecto realiza un análisis de sentimientos sobre reseñas de productos utilizando técnicas de procesamiento de lenguaje natural.

## Características

- Análisis de sentimientos utilizando NLTK y TextBlob
- Preprocesamiento de texto (tokenización, eliminación de puntuación)
- Clasificación de reseñas en positivas, negativas o neutrales
- Generación de resultados en formato CSV
- Visualización de la distribución de sentimientos

## Requisitos

- Python 3.x
- NLTK
- TextBlob
- pandas
- matplotlib

## Instalación

1. Clonar el repositorio:
```bash
git clone [URL_DEL_REPOSITORIO]
```

2. Instalar las dependencias:
```bash
pip install nltk textblob pandas matplotlib
```

3. Descargar los recursos necesarios de NLTK:
```python
import nltk
nltk.download('punkt')
nltk.download('vader_lexicon')
```

## Uso

1. Coloca tus reseñas en el archivo `reseñas.txt`, una por línea
2. Ejecuta el script:
```bash
python "Análisis de Sentimientos en Reseñas de Productos.py"
```

## Resultados

El programa generará:
- Un archivo CSV con las reseñas y sus sentimientos (`resultados.csv`)
- Una visualización gráfica de la distribución de sentimientos (`sentimientos.png`)
