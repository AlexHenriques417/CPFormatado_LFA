import os
import sys

# Descobre a pasta principal do projeto (duas pastas acima deste arquivo)
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Avisa o Python que também deve procurar módulos dentro da pasta "src"
sys.path.insert(0, os.path.join(RAIZ, "src"))

# Importa a função que roda o autômato (AFD) que valida o CPF
from cpf_afd import executar

# Caminho do arquivo de texto onde ficam os casos de teste
ARQUIVO = os.path.join(RAIZ, "testes", "casos.txt")


def ler_casos():
    # Lista que vai guardar os testes no formato (palavra, resultado esperado)
    casos = []

    with open(ARQUIVO, encoding="utf-8") as f:
        for linha in f:
            # Tira o "enter" do final da linha (Linux e Windows)
            linha = linha.rstrip("\n").rstrip("\r")

            # Pula linhas em branco e linhas de comentário (que começam com #)
            if linha.strip() == "" or linha.startswith("#"):
                continue

            # Procura o ÚLTIMO ponto e vírgula da linha, andando de trás para frente.
            # Fazemos assim porque a própria palavra pode ter ";" dentro dela.
            posicao = len(linha) - 1
            while linha[posicao] != ";":
                posicao -= 1

            # Tudo antes do último ";" é a palavra a ser testada
            palavra = linha[:posicao]
            # Tudo depois é o resultado esperado ("aceita" ou "rejeita")
            esperado = linha[posicao + 1:].strip()

            # No arquivo, "<vazia>" representa a palavra vazia (sem nenhum caractere)
            if palavra == "<vazia>":
                palavra = ""

            casos.append((palavra, esperado))

    return casos


def main():
    # Lê todos os casos de teste do arquivo
    casos = ler_casos()
    acertos = 0  # contador de testes que deram certo

    # Imprime o cabeçalho da tabela de resultados
    print("%-4s %-20s %-10s %-10s %s" % ("n", "palavra", "esperado", "obtido", "bateu?"))
    print("-" * 56)

    # Passa por cada caso, numerando a partir de 1
    for i, (palavra, esperado) in enumerate(casos, start=1):
        # Roda o autômato com a palavra. Só precisamos do primeiro retorno
        # (se aceitou ou não); o segundo valor é ignorado com "_".
        aceita, _ = executar(palavra)

        # Transforma o resultado (True/False) em texto, para comparar com o arquivo
        obtido = "aceita" if aceita else "rejeita"

        # Confere se o que o autômato respondeu é o que se esperava
        bateu = obtido == esperado
        if bateu:
            acertos += 1

        # Para mostrar bonito: palavra vazia vira "<vazia>",
        # e as outras ficam entre colchetes (para enxergar espaços nas pontas)
        mostrar = "<vazia>" if palavra == "" else "[" + palavra + "]"

        # Imprime a linha da tabela com o resultado desse teste
        print("%-4d %-20s %-10s %-10s %s" % (i, mostrar, esperado, obtido, "OK" if bateu else "FALHOU"))

    # Imprime o resumo final
    print("-" * 56)
    print("%d de %d testes bateram." % (acertos, len(casos)))

    # Encerra o programa: código 0 = tudo certo, código 1 = algum teste falhou.
    # Isso é útil para ferramentas automáticas saberem se os testes passaram.
    sys.exit(0 if acertos == len(casos) else 1)


# Só roda o main() se este arquivo for executado diretamente
# (e não quando for importado por outro arquivo)
if __name__ == "__main__":
    main()