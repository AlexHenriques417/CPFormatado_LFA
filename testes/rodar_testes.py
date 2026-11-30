import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "src"))
from cpf_afd import executar

ARQUIVO = os.path.join(RAIZ, "testes", "casos.txt")


def ler_casos():
    casos = []
    with open(ARQUIVO, encoding="utf-8") as f:
        for linha in f:
            linha = linha.rstrip("\n").rstrip("\r")
            if linha.strip() == "" or linha.startswith("#"):
                continue
            
            posicao = len(linha) - 1
            while linha[posicao] != ";":
                posicao -= 1
            palavra = linha[:posicao]
            esperado = linha[posicao + 1:].strip()
            if palavra == "<vazia>":
                palavra = ""
            casos.append((palavra, esperado))
    return casos


def main():
    casos = ler_casos()
    acertos = 0

    print("%-4s %-20s %-10s %-10s %s" % ("n", "palavra", "esperado", "obtido", "bateu?"))
    print("-" * 56)

    for i, (palavra, esperado) in enumerate(casos, start=1):
        aceita, _ = executar(palavra)
        obtido = "aceita" if aceita else "rejeita"
        bateu = obtido == esperado
        if bateu:
            acertos += 1
        mostrar = "<vazia>" if palavra == "" else "[" + palavra + "]"
        print("%-4d %-20s %-10s %-10s %s" % (i, mostrar, esperado, obtido, "OK" if bateu else "FALHOU"))

    print("-" * 56)
    print("%d de %d testes bateram." % (acertos, len(casos)))
    sys.exit(0 if acertos == len(casos) else 1)


if __name__ == "__main__":
    main()
