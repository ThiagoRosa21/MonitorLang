import io
import unittest
from contextlib import redirect_stdout
from monitorlang import compilar, ErroCompilacao


class TestCompilador(unittest.TestCase):
    def executar(self, fonte):
        _, _, _, codigo = compilar(fonte)
        saida = io.StringIO()
        with redirect_stdout(saida):
            exec(compile(codigo, '<gerado>', 'exec'), {})
        return saida.getvalue()

    def test_sla(self):
        self.assertEqual(self.executar('inteiro t = 1000; real sla = 980 / t * 100; se (sla >= 99) { mostrar "OK"; } senao { mostrar sla; }'), '98.0\n')

    def test_precedencia(self):
        self.assertEqual(self.executar('mostrar 2 + 3 * 4; mostrar (2 + 3) * 4;'), '14\n20\n')

    def test_atribuicao(self):
        self.assertEqual(self.executar('inteiro x = 2; x = x + 5; mostrar x;'), '7\n')

    def test_conversao(self):
        self.assertEqual(self.executar('real x = 2; mostrar x;'), '2.0\n')

    def test_texto_logico(self):
        self.assertEqual(self.executar('texto x = "a" + "b"; logico ok = verdadeiro; se (ok) { mostrar x; }'), 'ab\n')

    def test_lexico(self):
        with self.assertRaisesRegex(ErroCompilacao, 'lexico'):
            compilar('mostrar @;')

    def test_sintatico(self):
        with self.assertRaisesRegex(ErroCompilacao, 'sintatico'):
            compilar('inteiro x = 2')

    def test_tipo(self):
        with self.assertRaisesRegex(ErroCompilacao, 'semantico'):
            compilar('inteiro x = "texto";')

    def test_nao_declarada(self):
        with self.assertRaisesRegex(ErroCompilacao, 'nao declarada'):
            compilar('mostrar x;')

    def test_duplicada(self):
        with self.assertRaisesRegex(ErroCompilacao, 'ja declarada'):
            compilar('inteiro x = 1; inteiro x = 2;')

    def test_condicao_invalida(self):
        with self.assertRaisesRegex(ErroCompilacao, 'semantico'):
            compilar('se (1) {}')

    def test_tabela(self):
        _, _, simbolos, _ = compilar('inteiro total = 1;\nreal sla = total;')
        self.assertEqual(simbolos['sla'].tipo, 'real')
        self.assertEqual(simbolos['sla'].linha, 2)

    def test_blocos_aninhados(self):
        self.assertEqual(self.executar('inteiro x = 0; se (verdadeiro) { se (falso) {} senao { x = -2; } } mostrar x;'), '-2\n')

    def test_nome_python(self):
        self.assertEqual(self.executar('inteiro print = 3; inteiro class = 4; mostrar print + class;'), '7\n')


if __name__ == '__main__':
    unittest.main()
