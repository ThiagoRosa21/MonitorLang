"""Transforma texto em tokens, preservando linha e coluna."""
import re
from dataclasses import dataclass


class ErroCompilacao(Exception):
    def __init__(self, etapa, token, mensagem):
        super().__init__(f'Erro {etapa} (linha {token.linha}, coluna {token.coluna}): {mensagem}')


@dataclass(frozen=True)
class Token:
    tipo: str
    valor: str
    linha: int
    coluna: int


PALAVRAS = {'inteiro', 'real', 'texto', 'logico', 'verdadeiro', 'falso',
            'mostrar', 'se', 'senao'}
PADRAO = re.compile('|'.join(f'(?P<{tipo}>{regex})' for tipo, regex in [
    ('COMENTARIO', r'//[^\n]*'), ('ESPACO', r'[ \t\r\n]+'),
    ('TEXTO', r'"(?:[^"\\\n\r]|\\["\\nrt])*"'),
    ('REAL', r'[0-9]+\.[0-9]+'), ('INT', r'[0-9]+'),
    ('ID', r'[A-Za-z_][A-Za-z_0-9]*'),
    ('OP', r'==|!=|>=|<=|[+\-*/=<>;(){}]'), ('INVALIDO', r'.')
]))


def analisar_lexico(fonte):
    tokens = []
    linha = coluna = 1
    for m in PADRAO.finditer(fonte):
        tipo, valor = m.lastgroup, m.group()
        token = Token(tipo, valor, linha, coluna)
        if tipo == 'INVALIDO':
            raise ErroCompilacao('lexico', token, f'caractere invalido: {valor!r}')
        if tipo not in ('ESPACO', 'COMENTARIO'):
            if tipo == 'OP' or (tipo == 'ID' and valor in PALAVRAS):
                token = Token(valor, valor, linha, coluna)
            tokens.append(token)
        if '\n' in valor:
            linha += valor.count('\n')
            coluna = len(valor.rsplit('\n', 1)[1]) + 1
        else:
            coluna += len(valor)
    return tokens + [Token('EOF', '', linha, coluna)]
