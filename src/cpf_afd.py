DIGITOS = "0123456789"
SIGMA = list(DIGITOS) + [".", "-"]                  

POCO = "qE"                                          
Q = ["q%d" % i for i in range(23)] + [POCO]         

INICIAL = "q0"
FINAIS = {"q11", "q22"}

FORMATO = {"q11": "puro (11 digitos)", "q22": "pontuado (DDD.DDD.DDD-DD)"}


def construir_delta():
    delta = {}

    for q in Q:
        for s in SIGMA:
            delta[(q, s)] = POCO

    def por_digito(origem, destino):
        for d in DIGITOS:
            delta[(origem, d)] = destino

    por_digito("q0", "q1")
    por_digito("q1", "q2")
    por_digito("q2", "q3")

    por_digito("q3", "q4")          
    delta[("q3", ".")] = "q12"       

    for i in range(4, 11):
        por_digito("q%d" % i, "q%d" % (i + 1))

    por_digito("q12", "q13")
    por_digito("q13", "q14")
    por_digito("q14", "q15")
    delta[("q15", ".")] = "q16"      
    por_digito("q16", "q17")
    por_digito("q17", "q18")
    por_digito("q18", "q19")
    delta[("q19", "-")] = "q20"     
    por_digito("q20", "q21")
    por_digito("q21", "q22")

    return delta


DELTA = construir_delta()


def executar(palavra):
    
    estado = INICIAL
    caminho = [estado]

    for simbolo in palavra:
        if simbolo not in SIGMA:
            estado = POCO                     
        else:
            estado = DELTA[(estado, simbolo)]
        caminho.append(estado)

    return estado in FINAIS, caminho


def formatar_resultado(palavra, aceita, caminho):
    rotulo = "<vazia>" if palavra == "" else palavra
    if aceita:
        veredito = "ACEITA  - formato " + FORMATO[caminho[-1]]
    else:
        veredito = "REJEITA"
    return "%s\n  %s\n  caminho: %s" % (rotulo, veredito, " -> ".join(caminho))


def imprimir_tabela():
    
    print("%-6s %-6s %-6s %-6s" % ("estado", "D", ".", "-"))
    for q in Q:
        marca = ""
        if q == INICIAL:
            marca += ">"
        if q in FINAIS:
            marca += "*"
        print("%-6s %-6s %-6s %-6s" % (marca + q, DELTA[(q, "0")], DELTA[(q, ".")], DELTA[(q, "-")]))
