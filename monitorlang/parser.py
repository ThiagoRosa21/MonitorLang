"""Parser descendente recursivo: constrói uma AST de dicionários."""
import json
from .lexer import ErroCompilacao

TIPOS = {'inteiro', 'real', 'texto', 'logico'}


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.i = 0

    @property
    def atual(self):
        return self.tokens[self.i]

    def consumir(self, tipo):
        t = self.atual
        if t.tipo != tipo:
            raise ErroCompilacao('sintatico', t, f'esperado {tipo!r}, encontrado {t.valor or t.tipo!r}')
        self.i += 1
        return t

    def programa(self):
        comandos = []
        while self.atual.tipo != 'EOF':
            comandos.append(self.comando())
        return comandos

    def bloco(self):
        self.consumir('{')
        comandos = []
        while self.atual.tipo != '}':
            if self.atual.tipo == 'EOF':
                self.consumir('}')
            comandos.append(self.comando(no_bloco=True))
        self.consumir('}')
        return comandos

    def comando(self, no_bloco=False):
        t = self.atual
        if t.tipo in TIPOS and not no_bloco:
            self.consumir(t.tipo)
            nome = self.consumir('ID')
            self.consumir('=')
            expr = self.expressao()
            self.consumir(';')
            return dict(no='declaracao', tipo=t.tipo, token=nome, expr=expr)
        if t.tipo == 'ID':
            self.consumir('ID')
            self.consumir('=')
            expr = self.expressao()
            self.consumir(';')
            return dict(no='atribuicao', token=t, expr=expr)
        if t.tipo == 'mostrar':
            self.consumir('mostrar')
            expr = self.expressao()
            self.consumir(';')
            return dict(no='mostrar', token=t, expr=expr)
        if t.tipo == 'se':
            self.consumir('se')
            self.consumir('(')
            cond = self.expressao()
            self.consumir(')')
            sim = self.bloco()
            nao = None
            if self.atual.tipo == 'senao':
                self.consumir('senao')
                nao = self.bloco()
            return dict(no='se', token=t, cond=cond, sim=sim, nao=nao)
        raise ErroCompilacao('sintatico', t, 'comando invalido (declaracoes apenas no nivel principal)')

    def expressao(self):
        esq = self.soma()
        if self.atual.tipo in ('==', '!=', '>', '<', '>=', '<='):
            op = self.consumir(self.atual.tipo)
            esq = dict(no='binario', token=op, esq=esq, dir=self.soma())
        return esq

    def soma(self):
        esq = self.produto()
        while self.atual.tipo in ('+', '-'):
            op = self.consumir(self.atual.tipo)
            esq = dict(no='binario', token=op, esq=esq, dir=self.produto())
        return esq

    def produto(self):
        esq = self.unario()
        while self.atual.tipo in ('*', '/'):
            op = self.consumir(self.atual.tipo)
            esq = dict(no='binario', token=op, esq=esq, dir=self.unario())
        return esq

    def unario(self):
        if self.atual.tipo == '-':
            op = self.consumir('-')
            return dict(no='unario', token=op, expr=self.unario())
        return self.primario()

    def primario(self):
        t = self.atual
        if t.tipo == '(':
            self.consumir('(')
            expr = self.expressao()
            self.consumir(')')
            return expr
        conversores = {'INT': ('inteiro', int), 'REAL': ('real', float),
                       'TEXTO': ('texto', json.loads),
                       'verdadeiro': ('logico', lambda _: True),
                       'falso': ('logico', lambda _: False)}
        if t.tipo in conversores:
            self.consumir(t.tipo)
            tipo, conversor = conversores[t.tipo]
            try:
                valor = conversor(t.valor)
            except ValueError:
                raise ErroCompilacao('sintatico', t, 'literal invalido') from None
            if tipo == 'real' and valor == float('inf'):
                raise ErroCompilacao('sintatico', t, 'literal real fora do limite')
            return dict(no='literal', token=t, tipo=tipo, valor=valor)
        if t.tipo == 'ID':
            self.consumir('ID')
            return dict(no='variavel', token=t)
        raise ErroCompilacao('sintatico', t, 'expressao esperada')
