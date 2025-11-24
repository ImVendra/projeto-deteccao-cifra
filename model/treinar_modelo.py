import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split

print("Carregando dataset...")
df = pd.read_csv("dataset/dataset.csv")

X = df["texto_cifrado"]
y = df["classe"]

# Divisão treino/teste
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Treinando modelo...")

# ============================================
# Modelo com TF-IDF ngram_range (1,3)
# ============================================
pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(
        lowercase=True,
        analyzer="char",
        ngram_range=(1, 3),
        min_df=1
    )),
    ("clf", LinearSVC())
])

pipeline.fit(X_train, y_train)

# print("\n=== CLASSIFICATION REPORT ===")
# y_pred = pipeline.predict(X_test)
# print(classification_report(y_test, y_pred))

# print("\n=== CONFUSION MATRIX ===")
# print(confusion_matrix(y_test, y_pred))

# Salvar modelo
joblib.dump(pipeline, "model/modelo.pkl")
print("\nModelo treinado e salvo em: model/modelo.pkl")
