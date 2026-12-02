# ChurrasScript

DSL (linguagem de domínio específico) feita em Python com [Lark](https://github.com/lark-parser/lark) para descrever um churrasco: onde vai ser, a que horas, quem leva o quê e o que é proibido. Foi feita como trabalho da disciplina de Paradigmas de Linguagens de Programação (ADS/IFRN).

## Stack

| Item | Versão |
|---|---|
| Linguagem | Python 3 |
| Parser | Lark 1.3.1 (LALR) |

## Exemplo da linguagem

```
churrasco "Churrasco da Turma" {
    local "Casa de Pedro"
    horario 18:30

    pessoa "Rangel" leva "carne" 2 kg, "refrigerante" 2 l
    pessoa "Joao" leva "gelo" 2 pacote

    proibido "chegar sem nada"
}
```

Unidades aceitas: `kg`, `g`, `l`, `ml`, `unidade`, `pacote`. O horário usa o formato `HH:MM`.

## Como rodar

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python churrasscript.py
```

O script interpreta o exemplo, imprime a árvore sintática e depois mostra três tabelas: dados do evento, itens por participante e proibições.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `churrasscript.py` | Gramática, parser e geração das tabelas |
| `lark-ChurrasScript.txt` | Gramática isolada com um exemplo |
| `ChurrasScript - DSL.pptx` | Slides da apresentação |
| `Trabalho Acadêmico — DSL ChurrasScript.docx` | Trabalho escrito |
