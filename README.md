# UC4 — Palavras-chave em Python

**Curso:** Técnico em Desenvolvimento de Sistemas — SENAC  
**Unidade curricular:** UC4 — Desenvolver algoritmos  
**Material de referência:** Slides de exercícios sobre palavras-chave Python  
**Linguagem:** Python 3

## Apresentação

Material didático com 18 atividades distribuídas em seis desafios, cada uma acompanhada de código Python e fluxograma PNG.

## Desafio 01 — `pass`

Preparar estruturas sem implementar sua lógica.

| Nº | Atividade | Código Python | Fluxograma |
|---|---|---|---|
| 01 | Esqueleto de cadastro | [Código](desafio-01-pass/atividade_01.py) | [Fluxograma](desafio-01-pass/fluxograma_atividade_01.png) |
| 02 | Classe de serviço | [Código](desafio-01-pass/atividade_02.py) | [Fluxograma](desafio-01-pass/fluxograma_atividade_02.png) |
| 03 | Fluxo condicional preparado | [Código](desafio-01-pass/atividade_03.py) | [Fluxograma](desafio-01-pass/fluxograma_atividade_03.png) |

[Documentação do desafio](desafio-01-pass/README.md)

## Desafio 02 — `break`

Interromper um laço quando uma condição é satisfeita.

| Nº | Atividade | Código Python | Fluxograma |
|---|---|---|---|
| 01 | Busca em lista | [Código](desafio-02-break/atividade_01.py) | [Fluxograma](desafio-02-break/fluxograma_atividade_01.png) |
| 02 | Validação de senha | [Código](desafio-02-break/atividade_02.py) | [Fluxograma](desafio-02-break/fluxograma_atividade_02.png) |
| 03 | Monitoramento de sensor | [Código](desafio-02-break/atividade_03.py) | [Fluxograma](desafio-02-break/fluxograma_atividade_03.png) |

[Documentação do desafio](desafio-02-break/README.md)

## Desafio 03 — `continue`

Ignorar a iteração atual e avançar para a próxima.

| Nº | Atividade | Código Python | Fluxograma |
|---|---|---|---|
| 01 | Relatório filtrado | [Código](desafio-03-continue/atividade_01.py) | [Fluxograma](desafio-03-continue/fluxograma_atividade_01.png) |
| 02 | Importação com falhas | [Código](desafio-03-continue/atividade_02.py) | [Fluxograma](desafio-03-continue/fluxograma_atividade_02.png) |
| 03 | Fila de atendimento | [Código](desafio-03-continue/atividade_03.py) | [Fluxograma](desafio-03-continue/fluxograma_atividade_03.png) |

[Documentação do desafio](desafio-03-continue/README.md)

## Desafio 04 — `return`

Retornar resultados de funções.

| Nº | Atividade | Código Python | Fluxograma |
|---|---|---|---|
| 01 | Cálculo de desconto | [Código](desafio-04-return/atividade_01.py) | [Fluxograma](desafio-04-return/fluxograma_atividade_01.png) |
| 02 | Validador de CPF | [Código](desafio-04-return/atividade_02.py) | [Fluxograma](desafio-04-return/fluxograma_atividade_02.png) |
| 03 | Média ponderada | [Código](desafio-04-return/atividade_03.py) | [Fluxograma](desafio-04-return/fluxograma_atividade_03.png) |

[Documentação do desafio](desafio-04-return/README.md)

## Desafio 05 — `raise`

Lançar exceções explícitas para sinalizar erros.

| Nº | Atividade | Código Python | Fluxograma |
|---|---|---|---|
| 01 | Validação de saldo | [Código](desafio-05-raise/atividade_01.py) | [Fluxograma](desafio-05-raise/fluxograma_atividade_01.png) |
| 02 | Tipo incorreto | [Código](desafio-05-raise/atividade_02.py) | [Fluxograma](desafio-05-raise/fluxograma_atividade_02.png) |
| 03 | Exceção personalizada | [Código](desafio-05-raise/atividade_03.py) | [Fluxograma](desafio-05-raise/fluxograma_atividade_03.png) |

[Documentação do desafio](desafio-05-raise/README.md)

## Desafio 06 — `try e except`

Tratar exceções específicas durante a execução.

| Nº | Atividade | Código Python | Fluxograma |
|---|---|---|---|
| 01 | Leitura de arquivo | [Código](desafio-06-try-except/atividade_01.py) | [Fluxograma](desafio-06-try-except/fluxograma_atividade_01.png) |
| 02 | Divisão protegida | [Código](desafio-06-try-except/atividade_02.py) | [Fluxograma](desafio-06-try-except/fluxograma_atividade_02.png) |
| 03 | Consumo de API | [Código](desafio-06-try-except/atividade_03.py) | [Fluxograma](desafio-06-try-except/fluxograma_atividade_03.png) |

[Documentação do desafio](desafio-06-try-except/README.md)

## Como executar

Abra a raiz no PyCharm ou use o terminal:

```powershell
python .\desafio-01-pass\atividade_01.py
```

## Organização dos arquivos

```text
UC4_Palavras_Chaves/
├── README.md
├── .gitignore
├── desafio-01-pass/
├── desafio-02-break/
├── desafio-03-continue/
├── desafio-04-return/
├── desafio-05-raise/
└── desafio-06-try-except/
```

## Versionamento no GitHub

Inicialize o Git somente na raiz. Para um repositório existente e sincronizado:

```powershell
git status
git add .
git commit -m "docs: adiciona documentacao dos desafios"
git push
```

O `.gitignore` exclui caches, ambientes virtuais e configurações locais, preservando códigos e fluxogramas.

**Finalidade:** material didático da UC4.
