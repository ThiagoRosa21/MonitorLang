"""Interface de linha de comando."""
import argparse
import json
from dataclasses import asdict
from pathlib import Path
from monitorlang import compilar, ErroCompilacao


def main():
    parser = argparse.ArgumentParser(description='Compilador MonitorLang para Python')
    parser.add_argument('fonte', type=Path)
    parser.add_argument('-o', '--saida', type=Path)
    parser.add_argument('--detalhes', action='store_true')
    args = parser.parse_args()
    destino = args.saida or args.fonte.with_suffix('.py')
    if args.fonte.suffix != '.mon' or destino.suffix != '.py' or args.fonte.resolve() == destino.resolve():
        parser.error('use entrada .mon e uma saida .py diferente')
    try:
        tokens, ast, simbolos, codigo = compilar(args.fonte.read_text(encoding='utf-8'))
        if args.detalhes:
            print('\n=== TOKENS ===')
            for t in tokens:
                print(f'{t.linha}:{t.coluna:<3} {t.tipo:<12} {t.valor!r}')
            print('\n=== AST ===')
            print(json.dumps(ast, default=asdict, ensure_ascii=False, indent=2))
            print('\n=== TABELA DE SIMBOLOS ===')
            print(f'{"Nome":<20} {"Tipo":<12} Linha')
            for s in simbolos.values():
                print(f'{s.nome:<20} {s.tipo:<12} {s.linha}')
            print('\n=== CODIGO GERADO ===\n' + codigo)
        destino.write_text(codigo, encoding='utf-8')
        print(f'Compilacao concluida: {destino}')
        return 0
    except (ErroCompilacao, OSError, UnicodeError) as erro:
        print(erro)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
