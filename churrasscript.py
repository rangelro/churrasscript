import json

from lark import Lark, Tree

gramatica = r"""
start: churrasco

churrasco: "churrasco" STRING "{" declaracao+ "}"

?declaracao: participante
          | horario
          | local
          | proibicao

participante: "pessoa" STRING "leva" item ("," item)*

item: STRING NUMERO UNIDADE

horario: "horario" HORA

local: "local" STRING

proibicao: "proibido" STRING

NUMERO: /[0-9]+(\.[0-9]+)?/

UNIDADE: "kg"
       | "g"
       | "l"
       | "ml"
       | "unidade"
       | "pacote"

HORA: /([01][0-9]|2[0-3]):[0-5][0-9]/

%import common.ESCAPED_STRING -> STRING
%import common.WS
%ignore WS
"""

parser = Lark(
    gramatica,
    parser="lalr",
    start="start"
)

codigo = """
churrasco "Churrasco da Turma" {
    local "Casa de Pedro"
    horario 18:30

    pessoa "Rangel" leva "carne" 2 kg, "refrigerante" 2 l
    pessoa "Joao" leva "gelo" 2 pacote

    proibido "chegar sem nada"
}
"""

arvore = parser.parse(codigo)

print(arvore.pretty())



#saida em formato de tabela pra gente exemplificar melhor a saida do churrasco

def formatar_tabela(colunas, linhas):
    """Imprime linhas em uma tabela simples, ajustada ao conteúdo."""
    larguras = [len(coluna) for coluna in colunas]
    for linha in linhas:
        larguras = [max(largura, len(str(valor))) for largura, valor in zip(larguras, linha)]

    separador = "+-" + "-+-".join("-" * largura for largura in larguras) + "-+"

    def formatar_linha(linha):
        celulas = [str(valor).ljust(largura) for valor, largura in zip(linha, larguras)]
        return "| " + " | ".join(celulas) + " |"

    print(separador)
    print(formatar_linha(colunas))
    print(separador)
    for linha in linhas:
        print(formatar_linha(linha))
    print(separador)


def texto(token):
    """Remove as aspas de uma string reconhecida pela gramática."""
    return json.loads(str(token))


dados_churrasco = arvore.children[0]
nome_churrasco = texto(dados_churrasco.children[0])
local_churrasco = "Não informado"
horario_churrasco = "Não informado"
itens = []
proibicoes = []

for declaracao in dados_churrasco.children[1:]:
    if not isinstance(declaracao, Tree):
        continue

    if declaracao.data == "local":
        local_churrasco = texto(declaracao.children[0])
    elif declaracao.data == "horario":
        horario_churrasco = str(declaracao.children[0])
    elif declaracao.data == "participante":
        participante = texto(declaracao.children[0])
        for item in declaracao.children[1:]:
            nome_item = texto(item.children[0])
            quantidade = str(item.children[1])
            unidade = str(item.children[2])
            itens.append((participante, nome_item, quantidade, unidade))
    elif declaracao.data == "proibicao":
        proibicoes.append((texto(declaracao.children[0]),))

print("\nDADOS DO CHURRASCO")
formatar_tabela(
    ["Informação", "Detalhe"],
    [
        ("Evento", nome_churrasco),
        ("Local", local_churrasco),
        ("Horário", horario_churrasco),
    ],
)

print("\nITENS POR PARTICIPANTE")
formatar_tabela(["Participante", "Item", "Quantidade", "Unidade"], itens)

print("\nPROIBIÇÕES")
formatar_tabela(["Regra"], proibicoes)
