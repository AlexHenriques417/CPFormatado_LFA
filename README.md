# CPFormatado LFA

Validador de **CPF formatado** feito com um **Autômato Finito Determinístico (AFD)** em Python.
Trabalho prático de Linguagens Formais e Autômatos (Tema 2) — Prof. Dr. Leonardo Angelo, 2026.2,
Ciência da Computação, UNIPÊ.

**Integrantes:** Alex Henriques Inacio · Caique dos Santos Brito · Davi Nogueira da Silva · Daniel Costa Carvalho Martins · Lucas Gabriel da Silva Ferreira

---

## Sumário
- [O problema](#o-problema)
- [O que é aceito](#o-que-é-aceito)
- [Como rodar](#como-rodar)
- [Exemplos de execução do AFD](#exemplos-de-execução-do-afd)
- [Como o autômato funciona](#como-o-autômato-funciona)
- [Expressão regular equivalente](#expressão-regular-equivalente)
- [Testes](#testes)
- [Estrutura do projeto](#estrutura-do-projeto)
- [Limitações e como estender](#limitações-e-como-estender)
---

## O problema

O problema consiste em desenvolver um programa capaz de reconhecer CPFs escritos em formatos específicos, utilizando um **Autômato Finito Determinístico (AFD)**.

O sistema recebe uma cadeia de caracteres e determina se ela pertence à linguagem definida para o CPF formatado. São aceitos dois formatos: com pontuação, seguindo o padrão `DDD.DDD.DDD-DD`, e sem pontuação, contendo exatamente onze dígitos consecutivos.

O reconhecimento é realizado por meio da leitura individual de cada símbolo da entrada, utilizando uma função de transição que determina o próximo estado do autômato.

O projeto não realiza a validação matemática dos dígitos verificadores do CPF. Seu objetivo é exclusivamente verificar se a entrada corresponde a um dos formatos estabelecidos no enunciado do trabalho.

O autômato foi implementado em Python, com estados, alfabeto, função de transição, estado inicial e estados finais explicitamente definidos.

## O que é aceito

Alfabeto: `Σ = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, ., -}`

| Formato | Regra | Exemplo |
|---|---|---|
| Pontuado | 3 dígitos `.` 3 dígitos `.` 3 dígitos `-` 2 dígitos | `123.456.789-09` |
| Puro | exatamente 11 dígitos | `12345678909` |

Qualquer outra coisa é rejeitada: formatos misturados (`123.456.78909`), dígito a mais ou a menos,
letras, espaços e a palavra vazia.
Só o **formato** é validado; os dígitos verificadores não são conferidos
(a discussão sobre isso está no relatório, seção 7.2).

## Como rodar

**Requisito:** Python 3.6+. Nenhuma biblioteca externa.

Execute a partir da pasta raiz do projeto (a que contém este README):

```bash
python3 src/main.py                 # modo interativo (um CPF por linha)
python3 src/main.py arquivo.txt     # lê CPFs de um arquivo, um por linha
python3 src/main.py --tabela        # imprime a tabela de transição do AFD
python3 testes/rodar_testes.py      # roda todos os testes de uma vez
```

No Windows, use `python` no lugar de `python3` se for o caso.
No modo interativo, linha vazia = palavra vazia, e `Ctrl+D` (Linux/macOS) ou `Ctrl+Z` (Windows) sai.

## Exemplos de execução do AFD

Foram utilizados 20 exemplos próprios para demonstrar o funcionamento do autômato, sendo 10 palavras aceitas e 10 rejeitadas.

### 1. Tabela de exemplos e caminhos percorridos

**Palavras aceitas**

| Entrada | Resultado | Caminho percorrido |
|---|---|---|
| `00000000000` | ACEITA | `q0 → q1 → q2 → q3 → q4 → q5 → q6 → q7 → q8 → q9 → q10 → q11` |
| `99999999999` | ACEITA | `q0 → q1 → q2 → q3 → q4 → q5 → q6 → q7 → q8 → q9 → q10 → q11` |
| `000.000.000-00` | ACEITA | `q0 → q1 → q2 → q3 → q12 → q13 → q14 → q15 → q16 → q17 → q18 → q19 → q20 → q21 → q22` |
| `999.999.999-99` | ACEITA | `q0 → q1 → q2 → q3 → q12 → q13 → q14 → q15 → q16 → q17 → q18 → q19 → q20 → q21 → q22` |
| `012.345.678-90` | ACEITA | `q0 → q1 → q2 → q3 → q12 → q13 → q14 → q15 → q16 → q17 → q18 → q19 → q20 → q21 → q22` |
| `01234567890` | ACEITA | `q0 → q1 → q2 → q3 → q4 → q5 → q6 → q7 → q8 → q9 → q10 → q11` |
| `111.444.777-35` | ACEITA | `q0 → q1 → q2 → q3 → q12 → q13 → q14 → q15 → q16 → q17 → q18 → q19 → q20 → q21 → q22` |
| `52998224725` | ACEITA | `q0 → q1 → q2 → q3 → q4 → q5 → q6 → q7 → q8 → q9 → q10 → q11` |
| `529.982.247-25` | ACEITA | `q0 → q1 → q2 → q3 → q12 → q13 → q14 → q15 → q16 → q17 → q18 → q19 → q20 → q21 → q22` |
| `100.200.300-40` | ACEITA | `q0 → q1 → q2 → q3 → q12 → q13 → q14 → q15 → q16 → q17 → q18 → q19 → q20 → q21 → q22` |

**Palavras rejeitadas**

| Entrada | Resultado | Caminho percorrido |
|---|---|---|
| Palavra vazia (`ε`) | REJEITA | `q0` |
| `123` | REJEITA | `q0 → q1 → q2 → q3` |
| `123456789012` | REJEITA | `q0 → q1 → q2 → q3 → q4 → q5 → q6 → q7 → q8 → q9 → q10 → q11 → qE` |
| `1234567890a` | REJEITA | `q0 → q1 → q2 → q3 → q4 → q5 → q6 → q7 → q8 → q9 → q10 → qE` |
| `123.456.789.09` | REJEITA | `q0 → q1 → q2 → q3 → q12 → q13 → q14 → q15 → q16 → q17 → q18 → q19 → qE → qE → qE` |
| `123..456.789-09` | REJEITA | `q0 → q1 → q2 → q3 → q12 → qE → qE → qE → qE → qE → qE → qE → qE → qE → qE → qE` |
| `123.456.789-` | REJEITA | `q0 → q1 → q2 → q3 → q12 → q13 → q14 → q15 → q16 → q17 → q18 → q19 → q20` |
| `abc.def.ghi-jk` | REJEITA | `q0 → qE → qE → qE → qE → qE → qE → qE → qE → qE → qE → qE → qE → qE → qE` |
| `12.345.678-909` | REJEITA | `q0 → q1 → q2 → qE → qE → qE → qE → qE → qE → qE → qE → qE → qE → qE → qE` |
| `123.456.789-09 ` | REJEITA | `q0 → q1 → q2 → q3 → q12 → q13 → q14 → q15 → q16 → q17 → q18 → q19 → q20 → q21 → q22 → qE` |

### 2. Estados em que as palavras rejeitadas terminam

Uma palavra é rejeitada quando, após a leitura de todos os seus símbolos, o autômato termina em um estado que não pertence ao conjunto de estados finais `{q11, q22}`.

| Estado em que a execução termina | Exemplo(s) | Por que não é aceito? |
|---|---|---|
| `q0` | Palavra vazia (`ε`) | Nenhum símbolo foi informado. O autômato permaneceu no estado inicial. |
| `q3` | `123` | Foram informados apenas três dígitos. A entrada não completou nenhum dos formatos de CPF. |
| `q20` | `123.456.789-` | O formato pontuado foi iniciado corretamente, mas faltaram os dois últimos dígitos. |
| `qE` | `123456789012`, `1234567890a`, `123.456.789.09`, `123..456.789-09`, `abc.def.ghi-jk`, `12.345.678-909`, `123.456.789-09 ` | O autômato encontrou um símbolo ou uma sequência incompatível com a estrutura esperada e foi direcionado ao estado poço. |

### 3. Explicação dos estados não finais

- **`q0`:** estado inicial. Também é o estado em que o autômato permanece quando recebe a palavra vazia.
- **`q3`:** representa o recebimento dos três primeiros dígitos. A entrada ainda não completou um CPF.
- **`q4` até `q10`:** representam o progresso da leitura do formato puro. Não são estados finais, pois ainda faltam dígitos.
- **`q12` até `q21`:** representam o progresso da leitura do formato pontuado. A palavra só será aceita ao alcançar `q22`.
- **`qE`:** estado poço. Depois de alcançado, qualquer símbolo seguinte mantém o autômato nesse estado.

**Observação:** `q11` e `q22` são os únicos estados de aceitação. Uma entrada pode passar por `q11` ou `q22` e ainda ser rejeitada se houver símbolos adicionais, como acontece em `123456789012` e `123.456.789-09 `.

Os exemplos demonstram a validação da **estrutura e da formatação** do CPF. O autômato não verifica se os dígitos verificadores correspondem matematicamente ao CPF.

## Como o autômato funciona

M = (Q, Σ, δ, q0, F), com 24 estados:

| Estados | Significado |
|---|---|
| `q0` a `q3` | lidos 0 a 3 dígitos (prefixo comum aos dois formatos) |
| `q3` | bifurcação: dígito segue para o formato puro, ponto segue para o pontuado |
| `q4` a `q11` | formato puro, `qn` = n dígitos lidos; `q11` é **final** |
| `q12` a `q22` | formato pontuado, do primeiro ponto até o último dígito; `q22` é **final** |
| `qE` | **poço** (erro): entrada inválida, nunca mais sai |

- Estado inicial: `q0`. Estados finais: `F = {q11, q22}`.
- O diagrama está em [`docs/diagrama.png`](docs/diagrama.png) e a definição completa (tabela de δ, modelagem
  de cada estado e ER equivalente) está em [`docs/relatorio.pdf`](docs/relatorio.pdf).
- No código (`src/cpf_afd.py`), tudo é explícito: `Q`, `SIGMA`, `INICIAL`, `FINAIS` e o dicionário `DELTA`, com
  uma entrada para cada par (estado, símbolo). Símbolo fora de Σ vai para `qE`.
- O reconhecimento é feito símbolo a símbolo, **sem** `re`, `split`, `isdigit` ou qualquer função pronta de validação.

## Expressão regular equivalente

Na notação utilizada na disciplina, a expressão regular equivalente ao AFD é:

```text
D = (0+1+2+3+4+5+6+7+8+9)

ER = DDD ( DDDDDDDD + "."DDD"."DDD"-"DD )
```

Onde:

- `D` representa qualquer dígito entre 0 e 9.
- `+` representa união entre alternativas.
- A justaposição representa concatenação.
- Os símbolos `"."` e `"-"` representam literalmente ponto e hífen.

A expressão representa duas possibilidades:

1. **Formato puro:** onze dígitos consecutivos.
2. **Formato pontuado:** três dígitos, ponto, três dígitos, ponto, três dígitos, hífen e dois dígitos.

O prefixo `DDD` é compartilhado pelas duas alternativas, assim como acontece no AFD, que realiza a bifurcação no estado `q3`.

A expressão regular e o autômato reconhecem exatamente a mesma linguagem, demonstrando a equivalência entre essas duas representações.

**Observação:** essa expressão é apresentada para fins teóricos. A implementação não utiliza bibliotecas de expressões regulares, realizando o reconhecimento exclusivamente pelo AFD, conforme as regras do trabalho.

## Testes

`testes/casos.txt` tem **27 palavras**: as 7 obrigatórias do enunciado e 20 próprias
(10 aceitas e 10 rejeitadas, cobrindo as bordas: palavra vazia, um símbolo a mais ou a menos,
letra no meio, pontuação no lugar errado, espaço no final).

O script mostra, para cada palavra, o esperado, o obtido e se bateu:

```text
n    palavra              esperado   obtido     bateu?
--------------------------------------------------------
1    [123.456.789-09]     aceita     aceita     OK
2    [12345678909]        aceita     aceita     OK
...
27 de 27 testes bateram.
```

O código de saída é 0 se todos passarem e 1 se algum falhar.
Para adicionar um teste, acrescente uma linha `palavra;aceita` ou `palavra;rejeita` em `testes/casos.txt`
(use `<vazia>` para a palavra vazia).

## Estrutura do projeto

O projeto está organizado em três diretórios principais: `src/`, que contém a implementação do autômato; `testes/`, que reúne os casos de teste e o script de execução; e `docs/`, que armazena o relatório, os diagramas e a expressão regular.

```text
CPFormatado_LFA/
├── README.md
├── src/
│   ├── cpf_afd.py
│   └── main.py
├── testes/
│   ├── casos.txt
│   └── rodar_testes.py
└── docs/
    ├── diagrama.dot
    ├── diagrama.png
    ├── expressao_regular.dot
    ├── expressao_regular.png
    ├── expressao_regular.txt
    └── relatorio.pdf
```

**Descrição dos arquivos:**

- `README.md`: documentação do projeto, instruções de execução e exemplos.
- `src/cpf_afd.py`: implementação do Autômato Finito Determinístico, incluindo estados, alfabeto e função de transição.
- `src/main.py`: programa principal responsável por receber as entradas e apresentar os resultados.
- `testes/casos.txt`: arquivo com as palavras de teste e seus resultados esperados.
- `testes/rodar_testes.py`: script responsável por executar os testes automaticamente.
- `docs/diagrama.dot`: arquivo-fonte do diagrama do AFD, criado com Graphviz.
- `docs/diagrama.png`: representação visual do diagrama do AFD.
- `docs/expressao_regular.dot`: arquivo-fonte do diagrama da expressão regular.
- `docs/expressao_regular.png`: representação visual da expressão regular.
- `docs/expressao_regular.txt`: expressão regular equivalente ao autômato.
- `docs/relatorio.pdf`: relatório acadêmico com a documentação e a modelagem formal do projeto.

## Limitações e como estender

- **Só o formato**: `111.111.111-11` é aceito, embora não seja um CPF real.
- **Sem limpeza de entrada**: espaço antes ou depois do CPF leva ao poço de propósito.
- **Dígitos verificadores**: seriam possíveis com um AFD (basta guardar dois restos módulo 11), mas ele teria
  mais de mil estados e precisaria ser gerado por código. Detalhes na seção 7.2 do relatório.
- **Novo formato**: o ajuste é local. Exemplo: para aceitar também `123.456.789.09`, só `q19` muda e passa a
  ir para `q20` também com o ponto (uma linha a mais em `construir_delta`).