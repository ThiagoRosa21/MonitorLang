"""Validação estática e tabela de símbolos."""
from dataclasses import dataclass
from .lexer import ErroCompilacao

NUMERICOS = {'inteiro', 'real'}


@dataclass(frozen=True)
class Simbolo:
    nome: str
    tipo: str
    linha: int


class Semantico:
    def __init__(self):
        self.simbolos = {}

    def erro(self, token, mensagem):
        raise ErroCompilacao('semantico', token, mensagem)

    def buscar(self, token):
        if token.valor not in self.simbolos:
            self.erro(token, f'variavel {token.valor!r} nao declarada')
        return self.simbolos[token.valor]

    def verificar_tipo(self, token, destino, origem):
        if destino != origem and not (destino == 'real' and origem == 'inteiro'):
            self.erro(token, f'tipo incompativel: esperado {destino}, recebido {origem}')

    def analisar(self, comandos):
        for c in comandos:
            no, t = c['no'], c['token']
            if no == 'declaracao':
                if t.valor in self.simbolos:
                    self.erro(t, f'variavel {t.valor!r} ja declarada')
                self.verificar_tipo(t, c['tipo'], self.tipo_expr(c['expr']))
                self.simbolos[t.valor] = Simbolo(t.valor, c['tipo'], t.linha)
            elif no == 'atribuicao':
                destino = self.buscar(t).tipo
                self.verificar_tipo(t, destino, self.tipo_expr(c['expr']))
            elif no == 'mostrar':
                self.tipo_expr(c['expr'])
            elif no == 'se':
                self.verificar_tipo(t, 'logico', self.tipo_expr(c['cond']))
                self.analisar(c['sim'])
                if c['nao'] is not None:
                    self.analisar(c['nao'])
        return self.simbolos

    def tipo_expr(self, e):
        no, t = e['no'], e['token']
        if no == 'literal':
            return e['tipo']
        if no == 'variavel':
            return self.buscar(t).tipo
        if no == 'unario':
            tipo = self.tipo_expr(e['expr'])
            if tipo not in NUMERICOS:
                self.erro(t, 'operador - exige numero')
            return tipo
        a, b = self.tipo_expr(e['esq']), self.tipo_expr(e['dir'])
        op = t.valor
        numeros = a in NUMERICOS and b in NUMERICOS
        if op in ('+', '-', '*', '/'):
            if op == '+' and a == b == 'texto':
                return 'texto'
            if not numeros:
                self.erro(t, f'operacao {op!r} invalida entre {a} e {b}')
            return 'real' if op == '/' or 'real' in (a, b) else 'inteiro'
        if op in ('==', '!=') and (a == b or numeros):
            return 'logico'
        if op in ('>', '<', '>=', '<=') and numeros:
            return 'logico'
        self.erro(t, f'comparacao {op!r} invalida entre {a} e {b}')
