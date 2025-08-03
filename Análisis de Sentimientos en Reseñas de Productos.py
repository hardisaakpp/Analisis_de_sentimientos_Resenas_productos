import pandas as pd
import matplotlib.pyplot as plt
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
from textblob import TextBlob
import string
import os

# Establecer la ruta de los datos de NLTK
nltk.data.path.append('/Users/isaacortiz/Desktop/ai/analisisDeSentimientos/nltk_data')


# Verificar y descargar el paquete 'punkt' si no está presente
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

# Verificar y descargar el paquete 'vader_lexicon' si no está presente
try:
    nltk.data.find('sentiment/vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon')

# Función para preprocesar el texto
def preprocess_text(text):
    text = text.lower()  # Convertir a minúsculas
    text = text.translate(str.maketrans('', '', string.punctuation))  # Eliminar puntuación
    tokens = nltk.word_tokenize(text)  # Tokenizar
    return " ".join(tokens)

# Leer las reseñas desde un archivo externo
with open("reseñas.txt", "r", encoding="utf-8") as file:
    reseñas = file.readlines()

# Inicializar el analizador de sentimientos de Vader
sia = SentimentIntensityAnalyzer()

def analyze_sentiment(review):
    """Analiza el sentimiento de una reseña y la clasifica."""
    analysis = TextBlob(review)
    vader_score = sia.polarity_scores(review)["compound"]

    if vader_score >= 0.05:
        return "Positiva"
    elif vader_score <= -0.05:
        return "Negativa"
    else:
        return "Neutral"

# Procesar y analizar las reseñas
processed_reviews = [preprocess_text(review) for review in reseñas]
sentiments = [analyze_sentiment(review) for review in processed_reviews]

# Crear un DataFrame y guardar los resultados en un archivo CSV
df = pd.DataFrame({"Reseña": reseñas, "Sentimiento": sentiments})
df.to_csv("resultados.csv", index=False, encoding="utf-8")

# Visualizar los resultados
sentiment_counts = df["Sentimiento"].value_counts()
plt.figure(figsize=(6, 4))
sentiment_counts.plot(kind="bar", color=["green", "gray", "red"])
plt.title("Distribución de Sentimientos")
plt.xlabel("Sentimiento")
plt.ylabel("Cantidad de Reseñas")
plt.xticks(rotation=0)
plt.savefig("sentimientos.png")
plt.show()