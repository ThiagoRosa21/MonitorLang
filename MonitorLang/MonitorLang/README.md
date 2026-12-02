# MonitorLang

Compilador didático de uma linguagem em português para cálculos e verificações de indicadores de monitoramento. Recebe arquivos `.mon`, valida a linguagem e gera código Python executável em um arquivo `.py` independente do compilador.

## Objetivo

Simplificar a expressão de regras de indicadores, como percentual de sucesso de execuções e disponibilidade de serviços, usando variáveis tipadas, expressões matemáticas, comparações e condicionais. O projeto demonstra as etapas clássicas de compilação. Não coleta métricas automaticamente: os valores são fornecidos no próprio programa.

## Requisitos e execução

Python 3.10 ou superior. Não há dependências externas.

No terminal, na raiz do projeto:

```bash
python main.py exemplos/sla.mon --detalhes
python exemplos/sla.py
```

No Windows, caso `python` não esteja no PATH, use `py` no lugar de `python`.

A opção `--detalhes` mostra tokens, AST, tabela de símbolos e código gerado. Sem ela, o programa apenas informa o resultado da compilação. A opção `-o arquivo.py` permite escolher o nome da saída. Arquivos de saída existentes podem ser sobrescritos em uma compilação bem-sucedida.

## Exemplo

```text
inteiro total = 1000;
inteiro sucesso = 980;
real sla = sucesso / total * 100;
mostrar "SLA calculado:";
mostrar sla;
se (sla >= 99) {
    mostrar "SLA atingido";
} senao {
    mostrar "SLA abaixo da meta";
}
```

Resultado da execução do código gerado:

```text
SLA calculado:
98.0
SLA abaixo da meta
```

## Arquitetura

```text
Fonte .mon → Lexer → Tokens → Parser → AST → Semântico + tabela de símbolos
                                                ↓
                                         Gerador → .py
```

| Componente | Arquivo | Responsabilidade |
|---|---|---|
| Léxico | `monitorlang/lexer.py` | Expressões regulares identificam palavras reservadas, identificadores, literais, operadores e delimitadores; registra linha e coluna. |
| Sintático | `monitorlang/parser.py` | Análise descendente recursiva, construção da AST e precedência de operadores. |
| Semântico | `monitorlang/semantic.py` | Verifica declarações, atribuições, tipos, operações e condições. |
| Tabela de símbolos | `monitorlang/semantic.py` | Dicionário de objetos `Simbolo` com nome, tipo e linha da declaração. |
| Gerador | `monitorlang/codegen.py` | Percorre a AST validada, gera atribuições, expressões, `print`, `if` e `else` em Python. |
| Orquestração | `monitorlang/__init__.py` | Executa as etapas na ordem correta. |
| Interface | `main.py` | Lê a fonte, apresenta diagnósticos e salva a saída. |

## Especificação da linguagem

- Tipos: `inteiro`, `real`, `texto`, `logico`.
- Identificadores: letras ASCII, números e `_`, sem iniciar com número; palavras reservadas não podem ser nomes de variáveis.
- Literais lógicos: `verdadeiro`, `falso`. Números reais usam ponto decimal. Textos usam aspas duplas.
- Declarações obrigatoriamente inicializadas e apenas no nível principal. Um único escopo global, sem redeclaração; declaração precisa preceder o uso.
- Atribuição permite conversão de inteiro para real, mas não de real para inteiro.
- `+`, `-`, `*`, `/` operam sobre números, e `+` também concatena dois textos. Divisão sempre produz real. Menos unário é permitido.
- Comparações `==` e `!=` aceitam tipos iguais ou dois números; `>`, `<`, `>=`, `<=` exigem números. Comparações produzem valores lógicos.
- `se` exige condição lógica. Blocos podem ser aninhados, mas não declaram novas variáveis. `senao` é opcional.
- `mostrar` imprime uma expressão; valores lógicos são impressos como `True`/`False` pelo Python.
- Comentários iniciados por `//` são ignorados.

### Gramática EBNF

```ebnf
programa   = { declaracao | comando } ;
declaracao = tipo, ID, "=", expressao, ";" ;
tipo       = "inteiro" | "real" | "texto" | "logico" ;
comando    = ID, "=", expressao, ";"
           | "mostrar", expressao, ";"
           | "se", "(", expressao, ")", bloco, [ "senao", bloco ] ;
bloco      = "{", { comando }, "}" ;
expressao  = soma, [ comparador, soma ] ;
comparador = "==" | "!=" | ">" | "<" | ">=" | "<=" ;
soma       = produto, { ("+" | "-"), produto } ;
produto    = unario, { ("*" | "/"), unario } ;
unario     = "-", unario | primario ;
primario   = INT | REAL | TEXTO | "verdadeiro" | "falso" | ID
           | "(", expressao, ")" ;
```

## Testes

```bash
python -m unittest discover -s tests -v
```

Também é possível demonstrar os diagnósticos individualmente:

```bash
python main.py exemplos/erro_lexico.mon
python main.py exemplos/erro_sintatico.mon
python main.py exemplos/erro_semantico.mon
python main.py exemplos/variavel_inexistente.mon
```

Um erro interrompe a compilação antes da escrita da saída. Se já houver uma saída de uma compilação anterior, ela permanece intacta. O processo retorna código 1 em caso de erro de compilação.

## Limitações

Projeto educacional, sem laços, funções, entrada interativa, otimizações ou geração de código de máquina. A saída depende do Python para execução. Divisão por zero e outros erros dependentes de valores são erros de execução; a análise semântica verifica tipos e declarações, não todas as propriedades matemáticas dos dados. Valores reais usam ponto flutuante, sujeito a arredondamento. A AST usa dicionários para facilitar a leitura didática.

## Referência

- [Curso de Compiladores — sugestões de projetos](https://github.com/dlucredio/cursocompiladores/tree/master/projetos). Consultado como referência de escopo e propostas de linguagens específicas. O MonitorLang não incorpora código dos projetos listados.

Consulte `ROTEIRO_VIDEO.md` para uma sugestão de apresentação. Revise o código, personalize os exemplos e siga as regras da disciplina sobre uso e declaração de assistência por IA.
