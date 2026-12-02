# Roteiro de vídeo — MonitorLang

Duração sugerida: 5 a 7 minutos. Use o roteiro como guia, não como texto para leitura obrigatória. Abra o projeto no VS Code e mantenha o terminal disponível.

## 1. Objetivo (0:00–0:45)

Apresente a proposta: o MonitorLang é uma linguagem simplificada em português que permite escrever cálculos e condições de monitoramento, como taxa de sucesso e disponibilidade. Explique que a entrada é `.mon` e a saída é código Python, caracterizando compilação fonte para fonte.

## 2. Código-fonte e léxico (0:45–1:35)

Abra `exemplos/sla.mon` e `monitorlang/lexer.py`. Mostre os padrões de tokens e como o léxico distingue `inteiro`, `ID`, `=`, `INT`, `;`. Explique que caracteres inválidos são rejeitados e que cada token guarda a localização no arquivo.

## 3. Analisador sintático (1:35–2:25)

Abra `monitorlang/parser.py`. Mostre os métodos `comando`, `expressao`, `soma` e `produto`. Explique que a análise descendente recursiva aplica a gramática e gera a AST; multiplicação e divisão têm precedência sobre soma e subtração. Um ponto e vírgula ausente é erro sintático.

## 4. Semântico e tabela de símbolos (2:25–3:25)

Abra `monitorlang/semantic.py`. Mostre a classe `Simbolo` e o dicionário `self.simbolos`. Explique que a declaração registra nome, tipo e linha, que as referências exigem uma declaração prévia, e que `verificar_tipo` impede incompatibilidades. Condições precisam ser lógicas e inteiros podem ser convertidos para reais, não o contrário.

## 5. Geração de código (3:25–4:15)

Abra `monitorlang/codegen.py`. Mostre como `mostrar` se transforma em `print`, `se` em `if` e `senao` em `else`. O prefixo `mon_` evita colisão de nomes com palavras reservadas e funções do Python. Explique que o gerador só recebe a AST após as verificações.

## 6. Demonstração (4:15–5:45)

Execute:

```bash
python main.py exemplos/sla.mon --detalhes
python exemplos/sla.py
python main.py exemplos/erro_lexico.mon
python main.py exemplos/erro_sintatico.mon
python main.py exemplos/erro_semantico.mon
python -m unittest discover -s tests -v
```

Mostre a tabela de símbolos, o arquivo Python criado, o SLA de 98%, a condição abaixo da meta e os três tipos de diagnóstico. Se quiser demonstrar a outra ramificação, altere `sucesso` para 995, recompile e execute.

## 7. Encerramento (5:45–6:15)

Resuma o fluxo da fonte até o código gerado. Explique que o projeto tem escopo didático, sem laços, funções ou coleta automática de métricas. Indique o README e os testes no repositório.

## Antes de entregar

- Confira se o repositório contém o código e os exemplos, e se o professor consegue acessá-lo.
- Execute os testes na sua máquina.
- Grave a demonstração real e explique as funções com suas palavras.
- Verifique a política de uso de IA e declare a assistência quando exigido.
- Entregue o vídeo e o link do repositório.
