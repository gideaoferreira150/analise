import csv
import random

# Gera 100 comentários aleatórios para análise de sentimentos
def gerar_comentarios(qtd=100):
    positivos = [
        "Adorei o produto, recomendo demais!",
        "Excelente atendimento, voltarei a comprar!",
        "Tudo perfeito, entrega rápida e produto de qualidade.",
        "Muito satisfeito, superou minhas expectativas!",
        "Maravilhoso! Funcionou melhor do que eu esperava."
    ]

    negativos = [
        "Péssimo produto, não recomendo a ninguém.",
        "Demorou muito para chegar e veio com defeito.",
        "Atendimento horrível, me senti desrespeitado.",
        "Não gostei, joguei meu dinheiro fora.",
        "Produto de baixa qualidade, decepcionante."
    ]

    neutros = [
        "O produto é ok, nada de especial.",
        "Cumpre o que promete, mas esperava mais.",
        "Entrega dentro do prazo, sem problemas.",
        "Preço razoável pelo que oferece.",
        "Serviço normal, sem surpresas."
    ]

    comentarios = []

    for _ in range(qtd):
        tipo = random.choice(["positivo", "negativo", "neutro"])
        if tipo == "positivo":
            comentario = random.choice(positivos)
        elif tipo == "negativo":
            comentario = random.choice(negativos)
        else:
            comentario = random.choice(neutros)

        comentarios.append({"sentimento": tipo, "comentario": comentario})

    return comentarios


def salvar_csv(caminho_arquivo="comentarios_gerados.csv", qtd=100):
    comentarios = gerar_comentarios(qtd)

    with open(caminho_arquivo, mode="w", newline="", encoding="utf-8") as arquivo_csv:
        escritor = csv.DictWriter(arquivo_csv, fieldnames=["sentimento", "comentario"])
        escritor.writeheader()
        escritor.writerows(comentarios)

    print(f"✅ {qtd} comentários gerados e salvos em '{caminho_arquivo}'.")


if __name__ == "__main__":
    salvar_csv()
