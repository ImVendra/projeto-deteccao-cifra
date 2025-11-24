import os
import joblib
import numpy as np
import subprocess

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__)))
modelo = joblib.load("model/modelo.pkl")
clf = modelo.named_steps["clf"]
tfidf = modelo.named_steps["tfidf"]


def gerar_dataset():
    print("=== GERANDO DATASET ===")

    try:
        dataset_script = os.path.join(BASE_DIR, "data", "dataset.py")
        subprocess.run(["python", dataset_script], check=True)
    except Exception as e:
        exit()

    print("\n=== DATASET GERADO ===")


def treinar_modelo():
    print("\n=== TREINANDO MODELO ===\n")

    try:
        treino_script = os.path.join(BASE_DIR, "model", "treinar_modelo.py")
        subprocess.run(["python", treino_script], check=True)
    except Exception as e:
        exit()

    print("\n=== MODELO TREINADO ===\n")


def prever(texto):
    vec = tfidf.transform([texto])
    decision = clf.decision_function(vec)

    if len(decision.shape) == 1:
        # Caso binário (não é nosso caso, mas mantemos por segurança)
        decision = np.expand_dims(decision, axis=0)

    idx = np.argmax(decision)
    classe = clf.classes_[idx]

    # Normaliza confiança
    scores = decision[0]
    conf = (scores[idx] - scores.min()) / (scores.max() - scores.min() + 1e-9)
    conf_pct = round(float(conf * 100), 2)

    return classe, conf_pct


print("=== DETECTOR DE CIFRAS ===")
print("Pressione ENTER para sair.\n")

gerar_dataset()
treinar_modelo()

while True:
    txt = input("Digite o texto cifrado: ").strip()
    if txt == "":
        break

    classe, conf = prever(txt)

    print(f">> Cifra detectada: {classe} (confiança: {conf}%)")
    # print(f">> Cifra detectada: {classe}.")

    if conf < 55:
        print(
            "!! Aviso: confiança baixa. Texto pode não estar cifrado ou conter ruído.\n"
        )
    else:
        print()
