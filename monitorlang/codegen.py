"""Gera código Python a partir da AST validada, sem executar a fonte."""


class Gerador:
    def __init__(self, simbolos):
        self.simbolos = simbolos
        self.linhas = ['# Codigo gerado pelo MonitorLang', '']

    def expressao(self, e):
        no = e['no']
        if no == 'literal':
            return repr(e['valor'])
        if no == 'variavel':
            return 'mon_' + e['token'].valor
        if no == 'unario':
            return '(-' + self.expressao(e['expr']) + ')'
        return f"({self.expressao(e['esq'])} {e['token'].valor} {self.expressao(e['dir'])})"

    def bloco(self, comandos, nivel=0):
        recuo = '    ' * nivel
        if not comandos:
            self.linhas.append(recuo + 'pass')
        for c in comandos:
            no, nome = c['no'], c['token'].valor
            if no in ('declaracao', 'atribuicao'):
                expr = self.expressao(c['expr'])
                if self.simbolos[nome].tipo == 'real':
                    expr = f'float({expr})'
                self.linhas.append(f'{recuo}mon_{nome} = {expr}')
            elif no == 'mostrar':
                self.linhas.append(f"{recuo}print({self.expressao(c['expr'])})")
            elif no == 'se':
                self.linhas.append(f"{recuo}if {self.expressao(c['cond'])}:")
                self.bloco(c['sim'], nivel + 1)
                if c['nao'] is not None:
                    self.linhas.append(recuo + 'else:')
                    self.bloco(c['nao'], nivel + 1)

    def gerar(self, ast):
        self.bloco(ast)
        return '\n'.join(self.linhas) + '\n'
