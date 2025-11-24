import csv
import json
import random
import unicodedata
import os

# =========================
#  Remover acentos
# =========================
def remover_acentos(txt):
    return ''.join(
        c for c in unicodedata.normalize("NFD", txt)
        if unicodedata.category(c) != "Mn"
    )


# =========================
#  Cifra de César
# =========================
def aplicar_cifra_cesar(texto, shift):
    result = ""
    for char in texto:
        if char.isalpha():
            base = "A" if char.isupper() else "a"
            deslocado = (ord(char) - ord(base) + shift) % 26
            result += chr(ord(base) + deslocado)
        else:
            result += char
    return result


# =========================
#  Cifra de Vigenère
# =========================
def aplicar_vigenere(texto, chave):
    result = ""
    chave = chave.lower()
    k = 0
    for char in texto:
        if char.isalpha():
            base = "A" if char.isupper() else "a"
            offset = ord(chave[k % len(chave)]) - ord('a')
            deslocado = (ord(char) - ord(base) + offset) % 26
            result += chr(ord(base) + deslocado)
            k += 1
        else:
            result += char
    return result


# =========================
#  Cifra Composta
# =========================
def aplicar_composta(texto):
    shift = random.randint(1, 25)
    chave = random.choice(["crypto", "cipher", "machine"])

    if random.random() < 0.5:
        # César → Vigenère
        return aplicar_vigenere(aplicar_cifra_cesar(texto, shift), chave)
    else:
        # Vigenère → César
        return aplicar_cifra_cesar(aplicar_vigenere(texto, chave), shift)


# =========================
#  Gerar frases base
# =========================
def gerar_frases_bases():
    frases_curtas = [
        "ola mundo", "teste cifra", "bom dia", "seg info", "cript algo",
        "hello world", "frase pequena", "texto curto", "teste rapido",
        "ola!", "funcionou?", "tudo certo", "encrypt test", "codigo simples"
    ]

    frases_medias = [
        "este eh um teste de cifra", "criptografia e muito importante",
        "python facilita experimentos de codigo", "seguranca da informacao",
        "detectando cifra composta automaticamente",
        "uma frase para testar o modelo de classificacao",
        "verificando se o texto esta cifrado corretamente",
        "exemplo de texto para cifrar com algoritmos",
        "utilizando inteligencia artificial para detectar cifras"
    ]

    frases_longas = [
        "a seguranca digital envolve varias camadas de protecao contra ataques ciberneticos",
        "a criptografia moderna utiliza tecnicas robustas para garantir a confidencialidade dos dados",
        "treinar modelos de ia para identificar padroes de cifras e uma tarefa desafiadora porém interessante",
        "a deteccao de cifras compostas exige variados exemplos para que o modelo aprenda a distinguir padroes"
    ]

    perguntas = [
        "como cifrar isso?", "isso e seguro?", "qual algoritmo foi usado?",
        "que cifra e essa?", "como descriptografar esse texto?",
        "qual a chave usada?", "posso recuperar o texto original?",
        "isso parece cifra de cesar?", "isso parece vigenere?"
    ]

    frases_reais = [
        "teste simples", "frase curta", "texto pequeno",
        "Jgnnq yqtnf!", "Yrvv gyhx pbv qtc?",
        "Oczpm oxn ql hsz!", "Gshbw ulqv acp ytfm.",
        "ola teste", "verificando cifra", "mais um teste rapido"
    ]

    return frases_curtas, frases_medias, frases_longas, perguntas, frases_reais


# =========================
#  Gerar dataset final
# =========================
def gerar_dataset():
    output_csv = "dataset/dataset.csv"
    output_json = "dataset/dataset_info.json"

    # Garantir pasta
    os.makedirs("data", exist_ok=True)

    frases_curtas, frases_medias, frases_longas, perguntas, frases_reais = gerar_frases_bases()

    # Quantidade por classe
    QTD_CURTAS = 250
    QTD_MEDIAS = 250
    QTD_LONGAS = 250
    QTD_PERGUNTAS = 150
    QTD_REAIS = 150

    total_por_classe = QTD_CURTAS + QTD_MEDIAS + QTD_LONGAS + QTD_PERGUNTAS + QTD_REAIS

    classes = ["cesar", "vigenere", "composto"]

    dados = []
    metadados = {
        "total_por_classe": total_por_classe,
        "total_geral": len(classes) * total_por_classe,
        "classes": classes,
        "detalhes": {}
    }

    def escolher(lista):
        return random.choice(lista)

    for classe in classes:
        metadados["detalhes"][classe] = {"amostras": total_por_classe}

        # Gerar frases curtas, médias, longas e perguntas
        for _ in range(QTD_CURTAS):
            frase = remover_acentos(escolher(frases_curtas).lower())
            texto = aplicar_cifra_cesar(frase, random.randint(1, 25)) if classe == "cesar" else \
                    aplicar_vigenere(frase, random.choice(["crypto", "cipher", "machine"])) if classe == "vigenere" else \
                    aplicar_composta(frase)
            dados.append([texto, classe])

        for _ in range(QTD_MEDIAS):
            frase = remover_acentos(escolher(frases_medias).lower())
            texto = aplicar_cifra_cesar(frase, random.randint(1, 25)) if classe == "cesar" else \
                    aplicar_vigenere(frase, random.choice(["crypto", "cipher", "machine"])) if classe == "vigenere" else \
                    aplicar_composta(frase)
            dados.append([texto, classe])

        for _ in range(QTD_LONGAS):
            frase = remover_acentos(escolher(frases_longas).lower())
            texto = aplicar_cifra_cesar(frase, random.randint(1, 25)) if classe == "cesar" else \
                    aplicar_vigenere(frase, random.choice(["crypto", "cipher", "machine"])) if classe == "vigenere" else \
                    aplicar_composta(frase)
            dados.append([texto, classe])

        for _ in range(QTD_PERGUNTAS):
            frase = remover_acentos(escolher(perguntas).lower())
            texto = aplicar_cifra_cesar(frase, random.randint(1, 25)) if classe == "cesar" else \
                    aplicar_vigenere(frase, random.choice(["crypto", "cipher", "machine"])) if classe == "vigenere" else \
                    aplicar_composta(frase)
            dados.append([texto, classe])

        for _ in range(QTD_REAIS):
            frase = remover_acentos(escolher(frases_reais).lower())
            texto = aplicar_cifra_cesar(frase, random.randint(1, 25)) if classe == "cesar" else \
                    aplicar_vigenere(frase, random.choice(["crypto", "cipher", "machine"])) if classe == "vigenere" else \
                    aplicar_composta(frase)
            dados.append([texto, classe])

    random.shuffle(dados)

    # Salvar CSV
    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["texto_cifrado", "classe"])
        w.writerows(dados)

    print(f"\nDataset gerado com sucesso!")
    print(f"Total de linhas: {len(dados)}")
    print(f"Arquivo CSV salvo em: {output_csv}")


if __name__ == "__main__":
    gerar_dataset()
