import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cpf_afd import executar, formatar_resultado, imprimir_tabela


def processar(linhas):
    for linha in linhas:
        palavra = linha.rstrip("\n").rstrip("\r")   # tira so a quebra de linha
        aceita, caminho = executar(palavra)
        print(formatar_resultado(palavra, aceita, caminho))
        print()


def main():
    args = sys.argv[1:]

    if args and args[0] == "--tabela":
        imprimir_tabela()
        return

    if args:
        with open(args[0], encoding="utf-8") as f:
            processar(f)
        return

    print("Validador de formato de CPF (AFD)")
    print("Digite um CPF por linha. Linha vazia = palavra vazia. Ctrl+D (ou Ctrl+Z no Windows) para sair.\n")
    try:
        while True:
            linha = input("> ")
            processar([linha])
    except EOFError:
        print("\nAte mais!")


if __name__ == "__main__":
    main()
