from .lexer import analisar_lexico, ErroCompilacao
from .parser import Parser
from .semantic import Semantico
from .codegen import Gerador


def compilar(fonte):
    tokens = analisar_lexico(fonte)
    ast = Parser(tokens).programa()
    simbolos = Semantico().analisar(ast)
    codigo = Gerador(simbolos).gerar(ast)
    return tokens, ast, simbolos, codigo
