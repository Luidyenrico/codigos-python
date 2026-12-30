# Roteiro básico de Python

Um passo a passo prático, do primeiro `print()` até rodar uma API assíncrona com FastAPI, JWT, WebSockets, HTTPS, Docker e Kubernetes.

---

## Como usar este roteiro

- **Cada fase tem:** o que aprender, por que importa, código de exemplo e um exercício.
- **Regra de ouro:** não avance sem ter escrito código. Ler não é aprender.


### Visão geral das fases

| # | Fase | Tema central | Tempo estimado |
|---|------|--------------|----------------|
| 0 | Ambiente | Instalação, venv, editor, Git | 2 a 3 dias |
| 1 | Fundamentos | Sintaxe, tipos, operadores | 1 semana |
| 2 | Controle de fluxo | `if`, `for`, `while`, `match` | 1 semana |
| 3 | Estruturas de dados | list, dict, set, tuple, comprehensions | 1 semana |
| 4 | Funções | args, `lambda`, closures, decorators | 1 a 2 semanas |
| 5 | Orientação a objetos | classes, dataclasses, protocolos | 1 a 2 semanas |
| 6 | Módulos e pacotes | imports, `pyproject.toml`, publicação | 4 dias |
| 7 | Erros e logging | exceções, `try/except`, `logging` | 4 dias |
| 8 | Tipagem estática | `typing`, `mypy`, generics | 1 semana |
| 9 | Iteradores e generators | `yield`, `itertools`, streams | 1 semana |
| 10 | I/O e arquivos | `pathlib`, JSON, CSV, context managers | 4 dias |
| 11 | Testes | `pytest`, fixtures, mocks, cobertura | 1 semana |
| 12 | Concorrência | threads, GIL, multiprocessing | 1 a 2 semanas |
| 13 | Assincronismo | `async`/`await`, `asyncio` | 2 semanas |
| 14 | HTTP e REST | conceitos + primeira API FastAPI | 1 semana |
| 15 | FastAPI avançado | Pydantic, DI, middleware, JWT | 2 a 3 semanas |
| 16 | Streaming e WebSockets | SSE, `StreamingResponse`, WS | 1 semana |
| 17 | HTTPS e TLS | certificados, proxy reverso | 4 dias |
| 18 | Banco de dados | SQLAlchemy async, Alembic | 2 semanas |
| 19 | Docker | imagens, multi-stage, Compose | 1 semana |'
| 20 | Kubernetes | manifests, client Python, operators | 2 a 3 semanas |
| 21 | Produção | observabilidade, CI/CD, segurança | 1 a 2 semanas |
| 22 | Projeto final | integração de tudo | 3 a 4 semanas |

---

## Fase 0 — Preparando o ambiente

Antes de escrever qualquer linha, monte um ambiente.

### O que instalar

1. **Python 3.12+** — use o `pyenv` (Linux/macOS) ou o instalador oficial no Windows. Nunca use o Python do sistema para seus projetos no Linux.
2. **Editor** — VS Code com as extensões *Python* e *Pylance*, ou PyCharm.
3. **Git** — controle de versão desde o primeiro dia.
4. **`uv`** — gerenciador de pacotes e ambientes moderno, muito mais rápido que `pip`. (`pip` continua valendo aprender.)

### Ambientes virtuais

Um ambiente virtual isola as dependências de cada projeto. Sem isso, seus projetos vão quebrar uns aos outros.

```bash
# Alternativa 1: módulo venv, integrante da biblioteca padrão do Python
python -m venv .venv
source .venv/bin/activate      # Ativação do ambiente em sistemas Linux e macOS
.venv\Scripts\activate         # Ativação do ambiente no Windows (PowerShell ou Prompt de Comando)
pip install requests

# Alternativa 2: uv, que resolve dependências e ambiente virtual em um único fluxo
uv init meu-projeto
cd meu-projeto
uv add requests
uv run python main.py
```

### Comandos essenciais

```bash
python --version
python main.py              # Executa o arquivo informado como programa principal
python -m http.server 8000  # Executa um módulo instalado como se fosse um programa
python                      # Abre o interpretador interativo (REPL), útil para experimentação
pip freeze > requirements.txt
pip install -r requirements.txt
```

> **Exercício:** crie um repositório Git, um venv, instale `requests`, escreva um script que baixa `https://api.github.com/users/torvalds` e imprime o nome do usuário. Faça o commit.

---

## Fase 1 — Fundamentos da linguagem

### Tipos primitivos

```python
inteiro   = 42
decimal   = 3.14
texto     = "Olá, mundo"
booleano  = True
nada      = None
complexo  = 2 + 3j
```

Python é **dinamicamente tipado** (a variável não tem tipo fixo) mas **fortemente tipado** (`"1" + 1` dá erro). Todo valor é um objeto.

### Operadores

```python
# Operadores aritméticos
7 / 2      # Resultado 3.5 — a divisão comum sempre produz um valor de ponto flutuante
7 // 2     # Resultado 3 — divisão inteira, com arredondamento para baixo (função piso)
7 % 2      # Resultado 1 — resto da divisão inteira
2 ** 10    # Resultado 1024 — operador de exponenciação

# Operadores de comparação e operadores lógicos
a, b = 5, 10
a < b and b < 20      # Retorna True; a avaliação ocorre da esquerda para a direita, com curto-circuito
not (a == b)          # Retorna True; o operador nega o resultado da comparação
a is None             # Compara identidade: verifica se ambos os nomes referenciam o mesmo objeto
a == None             # Compara valor; no caso de None, recomenda-se sempre o operador is

# Operador de atribuição em expressão, conhecido como walrus (:=): atribui o valor a uma
# variável e, simultaneamente, o disponibiliza para a expressão que o contém
if (n := len("python")) > 3:
    print(f"Tamanho {n}")
```

### Strings

Domine f-strings: é o que você vai usar 95% do tempo.

```python
nome, idade = "Ana", 30

f"{nome} tem {idade} anos"
f"{3.14159:.2f}"          # Produz '3.14' — limita a representação a duas casas decimais
f"{1234567:,}"            # Produz '1,234,567' — insere o separador de milhar
f"{nome=}"                # Exibe a expressão acompanhada de seu valor; recurso destinado à depuração
f"{'x':>10}"              # Alinha o conteúdo à direita em um campo de dez colunas

# Métodos de uso frequente no tratamento de textos
"  texto  ".strip()               # Remove os espaços em branco das extremidades, resultando em 'texto'
"a,b,c".split(",")                # Divide a string pelo separador informado: ['a', 'b', 'c']
"-".join(["a", "b", "c"])         # Concatena os elementos intercalando o separador: 'a-b-c'
"Python".lower().startswith("py") # Encadeamento de métodos; a expressão completa retorna True
"abc".replace("a", "z")           # Substitui todas as ocorrências encontradas, produzindo 'zbc'
```

Strings são **imutáveis**: todo método retorna uma nova string.

### Conversões e entrada

```python
int("42")
float("3.14")
str(42)
list("abc")        # Converte a string em uma lista de caracteres: ['a', 'b', 'c']
bool("")           # Retorna False, pois a string vazia é avaliada como falsa

nome = input("Seu nome: ")
```

**Valores "falsy"** em Python: `False`, `None`, `0`, `0.0`, `""`, `[]`, `{}`, `()`, `set()`. Todo o resto é verdadeiro.

> **Exercício:** faça uma calculadora de IMC que lê peso e altura do teclado, calcula e classifica o resultado com uma mensagem formatada com duas casas decimais.

---

## Fase 2 — Estruturas de controle e repetição

### Condicionais

```python
nota = 7.5

if nota >= 9:
    conceito = "A"
elif nota >= 7:
    conceito = "B"
else:
    conceito = "C"

# Expressão condicional, equivalente ao operador ternário de outras linguagens
status = "aprovado" if nota >= 6 else "reprovado"
```

### `for` — o laço mais usado

Em Python, `for` itera sobre **elementos**, não sobre índices.

```python
for fruta in ["maçã", "uva", "pera"]:
    print(fruta)

for i in range(5):            # Percorre a sequência 0, 1, 2, 3 e 4; o limite superior é exclusivo
    print(i)

for i in range(2, 11, 2):     # Argumentos: início, limite exclusivo e passo — produz 2, 4, 6, 8 e 10
    print(i)

# A função enumerate deve ser empregada sempre que o índice for necessário,
# em substituição ao acesso manual por meio de range(len(sequência))
for indice, fruta in enumerate(["maçã", "uva"], start=1):
    print(f"{indice}. {fruta}")

# A função zip percorre duas ou mais sequências simultaneamente e encerra
# a iteração assim que a menor delas se esgota
nomes = ["Ana", "Bruno"]
idades = [30, 25]
for nome, idade in zip(nomes, idades):
    print(f"{nome}: {idade}")

# Iteração sobre dicionários: o método items() fornece pares de chave e valor
precos = {"café": 5.0, "chá": 4.0}
for produto, preco in precos.items():
    print(produto, preco)
```

### `while` — quando não sabe quantas vezes

```python
tentativas = 0
while tentativas < 3:
    senha = input("Senha: ")
    if senha == "1234":
        print("Acesso liberado")
        break
    tentativas += 1
else:
    # A cláusula else de um laço é executada apenas quando não houve interrupção por break
    print("Bloqueado após 3 tentativas")
```

### `break`, `continue` e o `else` de laço

```python
for n in range(2, 20):
    for divisor in range(2, n):
        if n % divisor == 0:
            break              # Divisor encontrado: o número não é primo e o laço interno é interrompido
    else:
        print(f"{n} é primo")  # Executado somente quando o laço interno se encerrou sem break
```

O `for/else` é uma particularidade de Python que confunde iniciantes: o `else` roda quando o laço termina **naturalmente**.

### `match` (Python 3.10+)

Muito mais poderoso que um `switch` — faz *pattern matching* estrutural.

```python
def processar(evento: dict) -> str:
    match evento:
        case {"tipo": "click", "x": x, "y": y}:
            return f"Clique em ({x}, {y})"
        case {"tipo": "tecla", "valor": str(v)} if v.isalpha():
            return f"Letra {v}"
        case {"tipo": tipo}:
            return f"Evento desconhecido: {tipo}"
        case _:
            return "Formato inválido"
```

> **Exercício:** implemente o FizzBuzz de 1 a 100, depois uma versão que valida um número primo, e por fim um menu interativo com `while` + `match`.

---

## Fase 3 — Estruturas de dados

### As quatro estruturas nativas

```python
# Lista: coleção ordenada e mutável, que admite elementos repetidos
numeros = [3, 1, 4, 1, 5]
numeros.append(9)
numeros.insert(0, 0)
numeros.sort()
numeros[1:4]        # Fatiamento do índice 1 ao 3, pois o limite superior é exclusivo: [1, 1, 3]
numeros[::-1]       # Fatiamento com passo negativo, que devolve uma cópia invertida
numeros[-1]         # Índices negativos são contados a partir do final da sequência

# Tupla: coleção ordenada e imutável, indicada para dados que não devem ser alterados
ponto = (10, 20)
x, y = ponto        # Desempacotamento: distribui os elementos entre as variáveis correspondentes
primeiro, *resto = [1, 2, 3, 4]   # O asterisco captura os elementos remanescentes em uma lista

# Dicionário: mapeamento de chaves para valores, que preserva a ordem de inserção
usuario = {"nome": "Ana", "idade": 30}
usuario["email"] = "ana@ex.com"
usuario.get("telefone", "não informado")   # Devolve o valor padrão quando a chave está ausente, sem levantar KeyError
usuario.setdefault("ativo", True)
{**usuario, "idade": 31}                   # Mesclagem por desempacotamento; a última ocorrência da chave prevalece
usuario | {"idade": 31}                    # Mesclagem pelo operador de união (disponível a partir do Python 3.9)

# Conjunto: coleção não ordenada, sem elementos repetidos, com as operações da teoria dos conjuntos
a, b = {1, 2, 3}, {3, 4}
a | b       # União: elementos presentes em ao menos um dos conjuntos — {1, 2, 3, 4}
a & b       # Interseção: elementos presentes simultaneamente em ambos — {3}
a - b       # Diferença: elementos de a que não ocorrem em b — {1, 2}
```

### Comprehensions

A forma idiomática de transformar coleções. Aprenda bem — aparece em todo código Python.

```python
# Compreensão de lista: constrói uma nova lista a partir de um iterável, com filtro opcional
quadrados = [n**2 for n in range(10)]
pares = [n for n in range(20) if n % 2 == 0]
matriz_plana = [item for linha in matriz for item in linha]

# Compreensão de dicionário: aplica transformações às chaves, aos valores ou a ambos
precos = {"café": 5.0, "chá": 4.0}
com_desconto = {k: v * 0.9 for k, v in precos.items()}
invertido = {v: k for k, v in precos.items()}

# Compreensão de conjunto: elimina duplicatas durante a própria construção
letras_unicas = {c for c in "abracadabra"}

# Expressão geradora (detalhada na Fase 9): produz os itens sob demanda,
# sem materializar a coleção completa na memória
soma = sum(n**2 for n in range(1_000_000))
```

Regra prática: se a comprehension passa de uma linha longa ou tem dois `if` e dois `for`, escreva um `for` normal. Legibilidade vence.

### Módulo `collections`

```python
from collections import defaultdict, Counter, deque, namedtuple

# defaultdict: instancia o valor padrão automaticamente no primeiro acesso a uma chave inexistente
grupos = defaultdict(list)
grupos["frutas"].append("uva")     # A lista é criada de forma automática, o que dispensa a inicialização prévia

# Counter: contabiliza a frequência de ocorrência dos elementos de um iterável
Counter("abracadabra").most_common(2)   # Devolve os dois elementos mais frequentes: [('a', 5), ('b', 2)]

# deque: fila com inserção e remoção em tempo constante nas duas extremidades
fila = deque([1, 2, 3])
fila.appendleft(0)
fila.popleft()
```

### Cópia rasa vs. profunda

Pegadinha clássica:

```python
import copy

a = [[1, 2], [3, 4]]
b = a               # Não há cópia: os dois nomes passam a referenciar o mesmo objeto
c = a.copy()        # Cópia rasa: a lista externa é nova, porém as listas internas continuam compartilhadas
d = copy.deepcopy(a)  # Cópia profunda: replica recursivamente toda a estrutura, sem compartilhamento
```

> **Exercício:** dado um arquivo de texto, conte a frequência das palavras e retorne o top 10, ignorando maiúsculas e pontuação. Faça uma versão com `dict` puro e outra com `Counter`.

---

## Fase 4 — Funções, lambdas e decorators

### Definição e parâmetros

```python
def saudacao(nome: str, saudacao: str = "Olá") -> str:
    """Retorna uma saudação formatada."""
    return f"{saudacao}, {nome}!"

saudacao("Ana")                       # Passagem de argumento por posição
saudacao(nome="Ana", saudacao="Oi")   # Passagem por nome, o que torna a ordem irrelevante
```

### `*args` e `**kwargs`

```python
def relatorio(titulo, *itens, **opcoes):
    print(titulo)
    for item in itens:              # O parâmetro itens recebe uma tupla com os argumentos posicionais excedentes
        print("-", item)
    print(opcoes)                   # O parâmetro opcoes recebe um dicionário com os argumentos nomeados excedentes

relatorio("Compras", "pão", "leite", formato="pdf", enviar=True)
```

Parâmetros somente-posicionais e somente-nomeados:

```python
def f(a, b, /, c, *, d):
    # A barra e o asterisco delimitam a forma de passagem admitida: a e b são
    # exclusivamente posicionais, c aceita ambas as formas e d é exclusivamente nomeado
    ...
```

### A armadilha do argumento mutável

```python
# Implementação incorreta: o valor padrão é avaliado uma única vez, no momento da definição
# da função, de modo que a mesma lista persiste entre chamadas sucessivas
def adicionar(item, lista=[]):
    lista.append(item)
    return lista

# Implementação correta: None atua como sentinela e uma nova lista é criada a cada chamada
def adicionar(item, lista=None):
    if lista is None:
        lista = []
    lista.append(item)
    return lista
```

### Funções lambda

Uma `lambda` é uma função anônima de uma única expressão. Serve para quando você precisa de uma função pequena e descartável.

```python
dobro = lambda x: x * 2          # Sintaticamente válido, porém desaconselhado: para funções nomeadas, utilize def

# A aplicação legítima da lambda ocorre quando ela é passada como argumento a outra função
pessoas = [{"nome": "Ana", "idade": 30}, {"nome": "Bruno", "idade": 25}]

sorted(pessoas, key=lambda p: p["idade"])            # O parâmetro key define o critério de ordenação
sorted(pessoas, key=lambda p: (-p["idade"], p["nome"]))  # Tupla como chave: ordena por idade decrescente e, em caso de empate, por nome

list(map(lambda x: x**2, [1, 2, 3]))                 # Aplica a função a cada elemento do iterável: [1, 4, 9]
list(filter(lambda x: x % 2 == 0, range(10)))        # Preserva apenas os elementos que satisfazem a condição

from functools import reduce
reduce(lambda acc, x: acc + x, [1, 2, 3, 4], 0)      # Reduz a sequência a um único valor, partindo do acumulador inicial 0

max(pessoas, key=lambda p: p["idade"])
```

**Quando NÃO usar lambda:** se você está atribuindo a lambda a um nome (`f = lambda x: ...`), use `def`. Se a lógica não cabe confortavelmente em uma expressão, use `def`. `map`/`filter` com lambda muitas vezes fica mais legível como comprehension:

```python
list(map(lambda x: x**2, nums))    # Construção correta, porém menos legível
[x**2 for x in nums]               # Forma idiomática, preferível na maioria dos casos
```

### Closures

Uma função que "lembra" o escopo onde foi criada.

```python
def contador():
    total = 0
    def incrementar():
        nonlocal total       # Declara que a atribuição afeta a variável do escopo externo,
                             # em vez de criar uma nova variável local à função interna
        total += 1
        return total
    return incrementar

c = contador()
c(); c(); c()    # As chamadas sucessivas devolvem, respectivamente, 1, 2 e 3
```

### Decorators

Um decorator é uma função que recebe outra função e devolve uma versão modificada. É a base do FastAPI, do pytest, do Flask — você vai encontrar em todo lugar.

```python
import functools
import time

def cronometrar(func):
    @functools.wraps(func)          # Preserva nome, docstring e demais metadados da função original
    def wrapper(*args, **kwargs):
        inicio = time.perf_counter()
        resultado = func(*args, **kwargs)
        print(f"{func.__name__} levou {time.perf_counter() - inicio:.4f}s")
        return resultado
    return wrapper

@cronometrar
def processar(n):
    return sum(range(n))
```

Decorator com parâmetros (mais uma camada de aninhamento):

```python
def repetir(vezes: int):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(vezes):
                resultado = func(*args, **kwargs)
            return resultado
        return wrapper
    return decorator

@repetir(vezes=3)
def cumprimentar():
    print("oi")
```

### `functools` úteis

```python
from functools import lru_cache, cache, partial

@cache                       # Memoização sem limite de tamanho (disponível a partir do Python 3.9)
def fib(n):
    return n if n < 2 else fib(n-1) + fib(n-2)

@lru_cache(maxsize=128)      # Memoização com descarte dos itens utilizados menos recentemente
def consulta_cara(param): ...

dobrar = partial(lambda x, y: x * y, 2)   # Fixa o primeiro argumento e devolve uma nova função
dobrar(5)   # Devolve 10, uma vez que o primeiro argumento já se encontra fixado em 2
```

> **Exercício:** escreva um decorator `@retry(tentativas=3, espera=1)` que reexecuta a função quando ela levanta exceção, com pausa entre as tentativas. Depois escreva `@validar_tipos` que confere os tipos dos argumentos contra as anotações da função.

---

## Fase 5 — Orientação a objetos

### Classes

```python
class ContaBancaria:
    taxa_juros = 0.01                    # Atributo de classe: valor único, compartilhado por todas as instâncias

    def __init__(self, titular: str, saldo: float = 0.0):
        self.titular = titular           # Atributo de instância: possui valor próprio em cada objeto
        self._saldo = saldo              # O prefixo com underscore sinaliza, por convenção, uso interno

    def depositar(self, valor: float) -> None:
        if valor <= 0:
            raise ValueError("Valor deve ser positivo")
        self._saldo += valor

    @property
    def saldo(self) -> float:            # Método de leitura exposto na interface como se fosse um atributo
        return self._saldo

    @saldo.setter
    def saldo(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("Saldo negativo")
        self._saldo = valor

    @classmethod
    def de_dict(cls, dados: dict) -> "ContaBancaria":
        return cls(dados["titular"], dados["saldo"])   # Construtor alternativo: recebe a própria classe no parâmetro cls

    @staticmethod
    def validar_cpf(cpf: str) -> bool:   # Método estático: não recebe self nem cls, pois independe do estado
        return len(cpf) == 11

    def __repr__(self) -> str:           # Representação inequívoca, destinada a desenvolvedores e à depuração
        return f"ContaBancaria({self.titular!r}, {self._saldo})"

    def __str__(self) -> str:            # Representação legível, destinada à apresentação ao usuário final
        return f"{self.titular}: R$ {self._saldo:.2f}"
```

### Herança e composição

```python
class ContaPoupanca(ContaBancaria):
    def __init__(self, titular, saldo=0.0, rendimento=0.005):
        super().__init__(titular, saldo)
        self.rendimento = rendimento

    def render(self) -> None:
        self._saldo *= (1 + self.rendimento)
```

**Prefira composição a herança.** Herança acopla fortemente; composição (ter um objeto como atributo) é mais flexível na maioria dos casos.

### Dunder methods (métodos mágicos)

São eles que fazem seus objetos se comportarem como tipos nativos.

```python
class Vetor:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, outro):    return Vetor(self.x + outro.x, self.y + outro.y)
    def __eq__(self, outro):     return (self.x, self.y) == (outro.x, outro.y)
    def __hash__(self):          return hash((self.x, self.y))
    def __len__(self):           return 2
    def __getitem__(self, i):    return (self.x, self.y)[i]
    def __iter__(self):          yield self.x; yield self.y
    def __bool__(self):          return bool(self.x or self.y)
    def __call__(self, fator):   return Vetor(self.x * fator, self.y * fator)

v = Vetor(1, 2) + Vetor(3, 4)
a, b = v            # O desempacotamento é possível porque a classe implementa __iter__
```

### Dataclasses

Para classes que são basicamente contêineres de dados, `@dataclass` elimina o boilerplate.

```python
from dataclasses import dataclass, field

@dataclass(frozen=True, slots=True)     # frozen torna as instâncias imutáveis; slots reduz o consumo de memória
class Produto:
    nome: str
    preco: float
    tags: list[str] = field(default_factory=list)   # default_factory evita que a mesma lista seja compartilhada entre instâncias

    @property
    def preco_com_imposto(self) -> float:
        return self.preco * 1.2
```

`@dataclass` gera `__init__`, `__repr__` e `__eq__` automaticamente.

### Enums

```python
from enum import Enum, auto

class Status(str, Enum):     # A herança de str facilita a serialização em JSON e a comparação direta com strings
    PENDENTE = "pendente"
    ATIVO = "ativo"
    CANCELADO = "cancelado"

Status.ATIVO.value    # Acessa o valor associado ao membro da enumeração: 'ativo'
Status("ativo")       # Recupera o membro correspondente ao valor informado
```

### ABCs e Protocols

```python
from abc import ABC, abstractmethod
from typing import Protocol

# Classe base abstrata: a herança é explícita e a subclasse é obrigada a implementar os métodos abstratos
class Repositorio(ABC):
    @abstractmethod
    def salvar(self, item: dict) -> None: ...

# Protocolo: tipagem estrutural, em que qualquer classe que possua o método é considerada compatível
class Serializavel(Protocol):
    def to_dict(self) -> dict: ...

def exportar(obj: Serializavel) -> str:
    import json
    return json.dumps(obj.to_dict())
```

`Protocol` é frequentemente a escolha melhor: desacopla sem exigir herança.

### Context managers

```python
from contextlib import contextmanager

class Conexao:
    def __enter__(self):
        print("abrindo")
        return self
    def __exit__(self, exc_type, exc_val, tb):
        print("fechando")
        return False    # Retornar False propaga a exceção; retornar True a suprimiria silenciosamente

with Conexao() as c:
    ...

# Versão equivalente com o decorator contextmanager, sintaticamente mais concisa
@contextmanager
def transacao(db):
    db.begin()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
```

> **Exercício:** modele um sistema de biblioteca com `Livro`, `Membro` e `Emprestimo`. Use `@dataclass`, um `Enum` para o status, um `Protocol` para a interface do repositório e um context manager para a "transação" de empréstimo.

---

## Fase 6 — Módulos, pacotes e projetos

### Imports

```python
import math
from math import sqrt, pi
from math import sqrt as raiz
from . import utils          # Importação relativa, válida apenas no interior de um pacote
from .models import Usuario
```

Evite `from modulo import *` — polui o namespace e esconde a origem dos nomes.

### Estrutura de projeto recomendada

```
meu-projeto/
├── pyproject.toml
├── README.md
├── .gitignore
├── .env.example
├── src/
│   └── meu_pacote/
│       ├── __init__.py
│       ├── main.py
│       ├── models/
│       │   └── __init__.py
│       └── services/
│           └── __init__.py
└── tests/
    ├── conftest.py
    └── test_main.py
```

O layout `src/` evita que você importe acidentalmente o código do diretório de trabalho em vez do pacote instalado.

### `pyproject.toml`

```toml
[project]
name = "meu-pacote"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = [
    "fastapi>=0.115",
    "uvicorn[standard]>=0.32",
]

[project.optional-dependencies]
dev = ["pytest", "ruff", "mypy"]

[project.scripts]
minha-cli = "meu_pacote.main:app"

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.ruff]
line-length = 100

[tool.mypy]
strict = true
```

### `if __name__ == "__main__"`

```python
def main():
    print("rodando")

if __name__ == "__main__":
    main()   # Executado somente quando o arquivo é invocado diretamente, e não quando importado
```

### Variáveis de ambiente

```python
import os
from pathlib import Path

DEBUG = os.getenv("DEBUG", "false").lower() == "true"
SECRET = os.environ["SECRET_KEY"]   # Acesso direto: levanta KeyError caso a variável não esteja definida, o que é desejável

# Com pydantic-settings, abordagem recomendada e detalhada na Fase 15
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    secret_key: str
    debug: bool = False
    database_url: str

    model_config = {"env_file": ".env"}

settings = Settings()
```

Nunca versione o `.env`. Versione o `.env.example`.

> **Exercício:** transforme seus scripts anteriores em um pacote instalável com `pyproject.toml`, layout `src/` e um entry point de linha de comando.

---

## Fase 7 — Erros, exceções e logging

### Tratamento de exceções

```python
try:
    valor = int(input("Número: "))
    resultado = 10 / valor
except ValueError as e:
    print(f"Entrada inválida: {e}")
except ZeroDivisionError:
    print("Divisão por zero")
except (TypeError, KeyError) as e:
    print(f"Erro: {e}")
else:
    print(f"Deu certo: {resultado}")    # Bloco executado apenas quando nenhuma exceção foi levantada
finally:
    print("Sempre executa")             # Bloco de finalização: executado em qualquer cenário, inclusive após return
```

### Exceções customizadas

```python
class AppError(Exception):
    """Base de todas as exceções da aplicação."""

class SaldoInsuficienteError(AppError):
    def __init__(self, saldo: float, solicitado: float):
        self.saldo = saldo
        self.solicitado = solicitado
        super().__init__(f"Saldo {saldo} insuficiente para {solicitado}")
```

Ter uma exceção base da aplicação permite capturar tudo que é seu com um único `except AppError`.

### Encadeamento e boas práticas

```python
try:
    conectar()
except ConnectionError as e:
    raise AppError("Falha ao inicializar") from e   # A cláusula from preserva a exceção original na cadeia de causas

# A construção a seguir deve ser evitada em qualquer circunstância:
try:
    ...
except:              # Captura inclusive KeyboardInterrupt e SystemExit, impedindo a interrupção do programa
    pass             # Descarta o erro silenciosamente, ocultando falhas que exigiriam correção

# Caso a captura ampla seja realmente necessária, seja explícito e registre a ocorrência:
except Exception:
    logger.exception("Erro inesperado")
    raise
```

### Logging

Substitua `print()` por `logging` assim que o projeto sair de brincadeira.

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)

logger.debug("detalhe para desenvolvimento")
logger.info("evento normal")
logger.warning("algo estranho, mas seguiu")
logger.error("falhou uma operação")
logger.critical("aplicação em risco")

try:
    1 / 0
except ZeroDivisionError:
    logger.exception("erro ao dividir")   # Registra no nível ERROR e anexa automaticamente o traceback completo
```

Log estruturado (JSON) é o padrão em produção — facilita busca e agregação:

```python
import structlog
log = structlog.get_logger()
log.info("pedido_criado", pedido_id=42, valor=99.9, usuario="ana")
```

> **Exercício:** adicione uma hierarquia de exceções ao seu sistema de biblioteca e substitua todos os `print` por logging configurado com nível vindo de variável de ambiente.

---

## Fase 8 — Tipagem estática

Python não exige tipos, mas anotá-los deixa o código mais legível, permite detectar bugs antes de rodar e é **obrigatório na prática** para usar FastAPI e Pydantic bem.

```python
from typing import Optional, Any, Callable, TypeVar, Generic, Literal, TypedDict
from collections.abc import Iterable, Sequence, Iterator, Awaitable

def somar(a: int, b: int) -> int:
    return a + b

nomes: list[str] = []
mapa: dict[str, int] = {}
par: tuple[int, str] = (1, "a")
qualquer_tamanho: tuple[int, ...] = (1, 2, 3)

# União de tipos: a sintaxe moderna emprega o operador |, em substituição a Optional e Union
def buscar(id: int) -> Usuario | None: ...
idade: int | float = 30

# Callable: descreve os tipos dos parâmetros e do retorno de uma função recebida como argumento
def aplicar(f: Callable[[int, int], int], a: int, b: int) -> int:
    return f(a, b)

# Literal: restringe o parâmetro a um conjunto fechado de valores admissíveis
def alinhar(texto: str, modo: Literal["esq", "dir", "centro"]) -> str: ...

# TypedDict: descreve o formato esperado de um dicionário, com chaves e tipos conhecidos
class UsuarioDict(TypedDict):
    nome: str
    idade: int

# TypeVar e Generic: permitem escrever código genérico que preserva a informação de tipo
T = TypeVar("T")

def primeiro(itens: Sequence[T]) -> T | None:
    return itens[0] if itens else None

class Caixa(Generic[T]):
    def __init__(self, item: T) -> None:
        self.item = item
    def abrir(self) -> T:
        return self.item

# Alias de tipo, com a sintaxe introduzida no Python 3.12
type UserId = int
type JSON = dict[str, "JSON"] | list["JSON"] | str | int | float | bool | None
```

### Ferramentas

```bash
pip install mypy ruff
mypy src/            # Verificação estática de tipos, executada sem rodar o programa
ruff check src/      # Análise estática de estilo e de erros comuns
ruff format src/     # Formatação automática do código, em substituição ao black
```

Dica: use `Iterable`/`Sequence` nos **parâmetros** (aceita mais coisas) e tipos concretos como `list` no **retorno**.

> **Exercício:** anote todo o código das fases anteriores e faça `mypy --strict` passar sem erros.

---

## Fase 9 — Iteradores, generators e streams

Esta fase é a base conceitual do processamento de streams e do assincronismo. Não pule.

### Iterável vs. iterador

```python
lista = [1, 2, 3]           # Objeto iterável: é capaz de fornecer um iterador quando solicitado
it = iter(lista)            # Iterador: implementa __next__ e se esgota após o último elemento
next(it)                    # Devolve 1 e avança a posição interna do iterador
next(it)                    # Devolve 2; esgotada a sequência, a chamada levanta StopIteration
```

Iterador manual:

```python
class Contador:
    def __init__(self, limite):
        self.limite, self.atual = limite, 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.atual >= self.limite:
            raise StopIteration
        self.atual += 1
        return self.atual
```

### Generators com `yield`

Um generator faz o mesmo trabalho com uma fração do código. A função **pausa** no `yield` e retoma de onde parou na próxima chamada.

```python
def contador(limite):
    atual = 0
    while atual < limite:
        yield atual
        atual += 1

for n in contador(5):
    print(n)
```

**A grande vantagem é memória.** Um generator produz um item por vez, sem materializar a coleção inteira:

```python
# Abordagem custosa: a compreensão materializa dez milhões de elementos, consumindo cerca de 800 MB
soma = sum([n**2 for n in range(10_000_000)])

# Abordagem eficiente: a expressão geradora produz um item por vez, com consumo de memória constante
soma = sum(n**2 for n in range(10_000_000))
```

### Lendo arquivos gigantes em stream

O caso de uso clássico: processar um arquivo de 50 GB em uma máquina com 8 GB de RAM.

```python
def ler_linhas(caminho: str):
    with open(caminho, encoding="utf-8") as f:
        for linha in f:              # O objeto de arquivo já é um iterador de linhas, lidas sob demanda
            yield linha.rstrip("\n")

def apenas_erros(linhas):
    for linha in linhas:
        if "ERROR" in linha:
            yield linha

def parsear(linhas):
    import json
    for linha in linhas:
        yield json.loads(linha)

# Composição do pipeline: nenhuma leitura ocorre neste ponto, pois os generators
# permanecem inertes até que o laço abaixo comece a consumi-los
pipeline = parsear(apenas_erros(ler_linhas("app.log")))
for registro in pipeline:
    print(registro["mensagem"])
```

### `yield from` — delegação

```python
def achatar(itens):
    for item in itens:
        if isinstance(item, list):
            yield from achatar(item)   # Delega a produção dos valores ao sub-generator recursivo
        else:
            yield item

list(achatar([1, [2, [3, [4]]], 5]))   # Achata a estrutura aninhada em um único nível: [1, 2, 3, 4, 5]
```

### Generators bidirecionais: `send()`, `throw()`, `close()`

```python
def acumulador():
    total = 0
    while True:
        valor = yield total     # A expressão yield devolve total ao chamador e recebe o valor enviado por send()
        if valor is None:
            break
        total += valor

acc = acumulador()
next(acc)          # Avança a execução até a primeira suspensão em yield, etapa obrigatória antes de send()
acc.send(10)       # Envia 10 ao generator e recebe o total atualizado: 10
acc.send(5)        # Envia 5 e recebe o novo total acumulado: 15
acc.close()
```

### Valor de retorno de um generator

```python
def processar(itens):
    contagem = 0
    for item in itens:
        contagem += 1
        yield item * 2
    return contagem          # O valor de retorno é anexado à exceção StopIteration levantada ao final

gen = processar([1, 2, 3])
list(gen)                    # Consome o generator e coleta os valores produzidos: [2, 4, 6]
# Em outro generator, o valor de retorno é obtido com: total = yield from processar(itens)
```

### `itertools` — o canivete suíço

```python
import itertools as it

it.count(10, 2)                  # Sequência infinita iniciada em 10, com incremento de 2
it.cycle("abc")                  # Repete indefinidamente os elementos do iterável informado
it.repeat("x", 3)                # Repete o mesmo valor pelo número de vezes especificado

it.islice(it.count(), 5, 10)     # Fatiamento aplicável a qualquer iterador, inclusive aos infinitos
it.chain([1, 2], [3, 4])         # Concatena diversos iteráveis em uma única sequência contínua
it.batched([1,2,3,4,5], 2)       # Agrupa os elementos em blocos de tamanho fixo (Python 3.12 ou superior)
it.groupby(dados, key=lambda x: x["tipo"])   # Agrupa elementos consecutivos; exige entrada previamente ordenada pela mesma chave
it.product([1,2], "ab")          # Produto cartesiano entre os iteráveis fornecidos
it.combinations([1,2,3], 2)      # Todas as combinações de dois elementos, sem repetição e sem considerar a ordem
it.accumulate([1,2,3,4])         # Somas parciais acumuladas ao longo da sequência: 1, 3, 6 e 10
it.takewhile(lambda x: x < 5, nums)
it.dropwhile(lambda x: x < 5, nums)
it.tee(gen, 2)                   # Deriva dois iteradores independentes a partir de um único original
```

### Async generators (prévia da Fase 13)

```python
async def ler_stream(url: str):
    async with httpx.AsyncClient() as client:
        async with client.stream("GET", url) as resposta:
            async for chunk in resposta.aiter_bytes():
                yield chunk

async for chunk in ler_stream("https://exemplo.com/dados"):
    processar(chunk)
```

> **Exercício:** construa um pipeline de generators que lê um CSV de 1 milhão de linhas, filtra, transforma e agrega, mantendo uso de memória constante. Compare o consumo com a versão que carrega tudo em uma lista (use `tracemalloc`).

---

## Fase 10 — Arquivos, I/O e serialização

```python
from pathlib import Path
import json, csv

# pathlib: interface orientada a objetos para caminhos, preferível ao módulo os.path
caminho = Path("dados") / "usuarios.json"
caminho.parent.mkdir(parents=True, exist_ok=True)
caminho.exists()
caminho.suffix          # Extensão do arquivo, incluindo o ponto: '.json'
caminho.stem            # Nome do arquivo sem a extensão: 'usuarios'
list(Path(".").rglob("*.py"))    # Busca recursiva por padrão em todos os subdiretórios

# Leitura e escrita de texto: o encoding deve ser sempre declarado de forma explícita,
# pois o padrão varia conforme o sistema operacional e provoca falhas difíceis de diagnosticar
caminho.write_text("olá", encoding="utf-8")
conteudo = caminho.read_text(encoding="utf-8")

with open("arquivo.txt", "a", encoding="utf-8") as f:
    f.write("nova linha\n")

# Leitura e escrita de dados binários
Path("img.png").write_bytes(dados)

# JSON: loads e dumps operam sobre strings; load e dump operam sobre objetos de arquivo
dados = json.loads('{"a": 1}')
texto = json.dumps({"a": 1}, indent=2, ensure_ascii=False)
with open("d.json", encoding="utf-8") as f:
    dados = json.load(f)

# CSV: o parâmetro newline vazio é exigido pelo módulo para o tratamento correto das quebras de linha
with open("dados.csv", newline="", encoding="utf-8") as f:
    for linha in csv.DictReader(f):
        print(linha["nome"])
```

Outros formatos que valem conhecer: `sqlite3` (banco embutido na stdlib), `pickle` (serialização Python — **nunca** desserialize dados não confiáveis), `tomllib` (leitura de TOML, 3.11+).

---

## Fase 11 — Testes automatizados

Sem testes, tudo daqui pra frente vira aposta.

```bash
pip install pytest pytest-cov pytest-asyncio httpx
```

```python
# tests/test_conta.py — os arquivos de teste devem começar por test_ para serem coletados
import pytest
from meu_pacote.conta import ContaBancaria, SaldoInsuficienteError

def test_deposito_aumenta_saldo():
    conta = ContaBancaria("Ana", 100)
    conta.depositar(50)
    assert conta.saldo == 150

def test_deposito_negativo_falha():
    conta = ContaBancaria("Ana")
    with pytest.raises(ValueError, match="positivo"):
        conta.depositar(-10)

@pytest.mark.parametrize("valor,esperado", [
    (100, 100.0),
    (0, 0.0),
    (0.5, 0.5),
])
def test_saldo_inicial(valor, esperado):
    assert ContaBancaria("Ana", valor).saldo == esperado
```

### Fixtures

```python
# tests/conftest.py — fixtures declaradas neste arquivo ficam disponíveis a todos os testes do diretório
import pytest

@pytest.fixture
def conta():
    return ContaBancaria("Teste", 1000)

@pytest.fixture(scope="session")
def db():
    conexao = criar_conexao_teste()
    yield conexao            # O código anterior ao yield compõe a preparação; o posterior, a finalização
    conexao.fechar()
```

### Mocks

```python
from unittest.mock import patch, MagicMock

def test_envia_email():
    with patch("meu_pacote.servico.smtplib.SMTP") as mock_smtp:
        enviar_email("a@b.com", "Oi")
        mock_smtp.return_value.send_message.assert_called_once()
```

### Testes assíncronos

```python
@pytest.mark.asyncio
async def test_busca_usuario():
    resultado = await buscar_usuario(1)
    assert resultado.nome == "Ana"
```

```bash
pytest -v
pytest --cov=src --cov-report=term-missing
pytest -k "deposito"        # Executa apenas os testes cujo nome corresponde à expressão informada
pytest -x --lf              # Interrompe na primeira falha e reexecuta somente os testes que falharam antes
```

Mire em cobertura de **caminhos críticos**, não em 100% de linhas. Testar getters não previne bug nenhum.

> **Exercício:** escreva testes para todo o sistema de biblioteca, incluindo casos de erro. Chegue a 80%+ de cobertura nas regras de negócio.

---

## Fase 12 — Threads, processos e paralelismo

### O GIL, explicado sem mistério

O **GIL** (Global Interpreter Lock) é um lock que garante que apenas uma thread execute bytecode Python por vez no CPython. A consequência prática:

| Tipo de carga | Exemplo | Ferramenta certa |
|---|---|---|
| **I/O-bound** — o programa espera | requisições HTTP, banco, disco | `threading` ou `asyncio` |
| **CPU-bound** — o programa calcula | processamento de imagem, criptografia, ML | `multiprocessing` |

Threads **não** aceleram cálculo puro em CPython. Mas resolvem muito bem espera de I/O, porque o GIL é liberado durante operações de I/O.

> Nota: o Python 3.13+ tem uma build experimental sem GIL (*free-threading*). Ainda não é o padrão, mas está no radar.

### `threading`

```python
import threading, time

def tarefa(nome: str, segundos: int):
    print(f"{nome} iniciou")
    time.sleep(segundos)          # Operação bloqueante que libera o GIL, permitindo o avanço das demais threads
    print(f"{nome} terminou")

threads = [
    threading.Thread(target=tarefa, args=(f"t{i}", 2))
    for i in range(5)
]
for t in threads:
    t.start()
for t in threads:
    t.join()          # Bloqueia a thread principal até que a thread correspondente conclua sua execução
```

### Sincronização — evitando race conditions

```python
import threading

contador = 0
lock = threading.Lock()

def incrementar():
    global contador
    for _ in range(100_000):
        with lock:              # Sem a exclusão mútua, incrementos concorrentes se perdem e o total final fica incorreto
            contador += 1

# Demais primitivas de sincronização disponíveis no módulo threading
rlock = threading.RLock()          # Lock reentrante: a mesma thread pode adquiri-lo mais de uma vez sem se bloquear
evento = threading.Event()         # Sinalização entre threads, com as operações de aguardar e notificar
semaforo = threading.Semaphore(5)  # Limita a cinco o número de threads em execução simultânea na seção protegida
barreira = threading.Barrier(3)    # Suspende as threads até que três delas alcancem o mesmo ponto de sincronização
local = threading.local()          # Área de armazenamento isolada, com valores independentes para cada thread
```

**Fila thread-safe** — a forma mais segura de comunicar entre threads (padrão produtor/consumidor):

```python
import queue, threading

fila = queue.Queue(maxsize=100)

def produtor():
    for i in range(50):
        fila.put(i)
    fila.put(None)   # Valor sentinela que sinaliza ao consumidor o encerramento da produção

def consumidor():
    while (item := fila.get()) is not None:
        processar(item)
        fila.task_done()
```

### `concurrent.futures` — a API que você deve usar

É a interface de alto nível para threads e processos. Prefira-a a `threading`/`multiprocessing` diretos.

```python
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed
import requests

urls = ["https://exemplo.com/1", "https://exemplo.com/2", "https://exemplo.com/3"]

# Cargas limitadas por entrada e saída devem utilizar um pool de threads
with ThreadPoolExecutor(max_workers=10) as executor:
    resultados = list(executor.map(requests.get, urls))

# Submissão individual, que permite tratar o resultado e as exceções de cada tarefa separadamente
with ThreadPoolExecutor(max_workers=10) as executor:
    futuros = {executor.submit(requests.get, url): url for url in urls}
    for futuro in as_completed(futuros):
        url = futuros[futuro]
        try:
            resposta = futuro.result(timeout=30)
            print(url, resposta.status_code)
        except Exception as e:
            print(f"{url} falhou: {e}")

# Cargas limitadas por processamento devem utilizar um pool de processos,
# pois cada processo possui seu próprio interpretador e, portanto, seu próprio GIL
def calculo_pesado(n: int) -> int:
    return sum(i * i for i in range(n))

if __name__ == "__main__":            # Obrigatório em Windows e macOS, onde novos processos são criados por spawn
    with ProcessPoolExecutor() as executor:
        resultados = list(executor.map(calculo_pesado, [10**7] * 8))
```

### `multiprocessing` direto

```python
from multiprocessing import Process, Pool, Queue, Value, Array, Manager

with Pool(processes=4) as pool:
    resultados = pool.map(calculo_pesado, range(10))
    assincrono = pool.apply_async(calculo_pesado, (10**7,))
    valor = assincrono.get(timeout=60)

# Estruturas de memória compartilhada entre processos, já que estes não compartilham o espaço de endereçamento
contador = Value("i", 0)
with Manager() as manager:
    dados_compartilhados = manager.dict()
```

Processos não compartilham memória: os argumentos e retornos são serializados com `pickle`. Isso tem custo — não use processos para tarefas pequenas.

### Comparativo final

| | `threading` | `multiprocessing` | `asyncio` |
|---|---|---|---|
| Paralelismo real de CPU | Não (GIL) | Sim | Não |
| Custo de criação | Médio | Alto | Muito baixo |
| Escala (unidades simultâneas) | centenas | dezenas | dezenas de milhares |
| Compartilha memória | Sim | Não (IPC) | Sim |
| Complexidade | Média (locks) | Média (IPC) | Média (código async) |

> **Exercício:** baixe 100 URLs de três formas — sequencial, com `ThreadPoolExecutor` e com `asyncio` (Fase 13). Meça e compare. Depois calcule números primos até 10 milhões em sequencial vs. `ProcessPoolExecutor` e observe que threads não ajudam nesse caso.

---

## Fase 13 — Programação assíncrona com asyncio

### O modelo mental

Async não é paralelismo. É **concorrência cooperativa**: uma única thread executa um *event loop* que alterna entre tarefas nos pontos de espera (`await`). Enquanto uma corrotina espera a resposta de um banco, o loop roda outra.

Isso permite dezenas de milhares de conexões simultâneas com uma thread só — daí a adoção em servidores web.

### Corrotinas

```python
import asyncio

async def buscar_dados(id: int) -> dict:
    await asyncio.sleep(1)            # Devolve o controle ao event loop, que executa outras tarefas durante a espera
    return {"id": id, "nome": f"Item {id}"}

async def main():
    resultado = await buscar_dados(1)
    print(resultado)

asyncio.run(main())     # Cria o event loop, executa a corrotina informada e encerra o loop ao final
```

Chamar `buscar_dados(1)` sem `await` **não executa nada** — apenas cria um objeto corrotina.

### Concorrência de verdade

```python
async def main():
    # Execução sequencial: cada await aguarda a conclusão do anterior, totalizando três segundos
    a = await buscar_dados(1)
    b = await buscar_dados(2)
    c = await buscar_dados(3)

    # Execução concorrente: as três corrotinas progridem simultaneamente, totalizando um segundo
    a, b, c = await asyncio.gather(
        buscar_dados(1), buscar_dados(2), buscar_dados(3)
    )

    # O parâmetro return_exceptions impede que a falha de uma corrotina interrompa a coleta das demais;
    # as exceções passam a integrar a lista de resultados e devem ser verificadas individualmente
    resultados = await asyncio.gather(*tarefas, return_exceptions=True)
    for r in resultados:
        if isinstance(r, Exception):
            logger.error("falhou: %s", r)
```

### TaskGroup (3.11+) — a forma moderna

```python
async def main():
    async with asyncio.TaskGroup() as tg:
        t1 = tg.create_task(buscar_dados(1))
        t2 = tg.create_task(buscar_dados(2))
    # Ao sair do bloco, o TaskGroup assegura que todas as tarefas foram concluídas.
    # Se qualquer uma delas levantar exceção, as restantes são canceladas automaticamente.
    print(t1.result(), t2.result())
```

`TaskGroup` é superior a `gather` porque garante que nenhuma tarefa fique órfã.

### Timeouts, cancelamento e limites

```python
# Limite de tempo para a operação, com a sintaxe introduzida no Python 3.11
try:
    async with asyncio.timeout(5):
        await operacao_lenta()
except TimeoutError:
    logger.warning("estourou o tempo")

# Cancelamento explícito: a tarefa recebe CancelledError no próximo ponto de suspensão
tarefa = asyncio.create_task(operacao_lenta())
tarefa.cancel()
try:
    await tarefa
except asyncio.CancelledError:
    pass

# Semáforo assíncrono: restringe a concorrência para não sobrecarregar o serviço consumido
semaforo = asyncio.Semaphore(10)

async def buscar_limitado(url):
    async with semaforo:
        return await client.get(url)

# O módulo asyncio oferece Lock, Event, Condition e Queue, equivalentes assíncronos
# das primitivas de threading; nenhum deles bloqueia o event loop
fila: asyncio.Queue = asyncio.Queue(maxsize=100)
await fila.put(item)
item = await fila.get()
```

### Async context managers e iterators

```python
class ConexaoAsync:
    async def __aenter__(self):
        await self.conectar()
        return self
    async def __aexit__(self, exc_type, exc, tb):
        await self.fechar()

async with ConexaoAsync() as conn:
    ...

# Generator assíncrono: combina a suspensão em yield com a espera por operações de E/S
async def stream_registros(query):
    async with pool.acquire() as conn:
        async for linha in conn.cursor(query):
            yield transformar(linha)

async for registro in stream_registros("SELECT ..."):
    print(registro)
```

### Cliente HTTP assíncrono

```python
import httpx

async def buscar_varias(urls: list[str]) -> list[dict]:
    async with httpx.AsyncClient(timeout=10.0) as client:
        respostas = await asyncio.gather(*(client.get(u) for u in urls))
        return [r.json() for r in respostas]
```

### Misturando código bloqueante

Chamar função síncrona lenta dentro de corrotina **trava o event loop inteiro**. A saída:

```python
# Delega a função bloqueante a um pool de threads, preservando a responsividade do event loop
resultado = await asyncio.to_thread(funcao_bloqueante, arg)

# Para cargas limitadas por processamento, o executor deve ser um pool de processos
loop = asyncio.get_running_loop()
with ProcessPoolExecutor() as pool:
    resultado = await loop.run_in_executor(pool, calculo_pesado, 10**7)
```

### Erros comuns

- Esquecer o `await` — a corrotina nunca roda.
- Usar `time.sleep()` em vez de `asyncio.sleep()` — bloqueia tudo.
- Usar `requests` em vez de `httpx`/`aiohttp` — bloqueia tudo.
- Criar tarefas sem guardar referência — o garbage collector pode matá-las.

> **Exercício:** escreva um crawler assíncrono que percorre até 500 URLs com no máximo 20 requisições simultâneas, com timeout, retry exponencial e agregação de resultados.

---

## Fase 14 — HTTP, REST e a primeira API

### Fundamentos que você precisa saber

- **Métodos:** `GET` (ler, idempotente), `POST` (criar), `PUT` (substituir), `PATCH` (atualizar parcial), `DELETE` (remover).
- **Status:** 200 OK, 201 Created, 204 No Content, 400 Bad Request, 401 Unauthorized (não autenticado), 403 Forbidden (autenticado mas sem permissão), 404 Not Found, 409 Conflict, 422 Unprocessable Entity, 429 Too Many Requests, 500 Internal Server Error, 503 Service Unavailable.
- **Headers:** `Content-Type`, `Authorization`, `Accept`, `Cache-Control`, `X-Request-ID`.
- **Princípios REST:** recursos identificados por URL, substantivos no plural (`/usuarios/42/pedidos`), sem estado no servidor, verbos HTTP com semântica correta.

### Primeira API com FastAPI

```bash
pip install "fastapi[standard]" uvicorn[standard]
```

```python
# main.py — módulo principal da aplicação
from fastapi import FastAPI, HTTPException, status, Query, Path
from pydantic import BaseModel, Field, EmailStr

app = FastAPI(title="API de Usuários", version="1.0.0")

class UsuarioIn(BaseModel):
    nome: str = Field(min_length=2, max_length=100)
    email: EmailStr
    idade: int = Field(ge=0, le=130)

class UsuarioOut(BaseModel):
    id: int
    nome: str
    email: EmailStr

banco: dict[int, dict] = {}
proximo_id = 1

@app.get("/usuarios", response_model=list[UsuarioOut])
async def listar(
    limite: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0),
):
    return list(banco.values())[offset : offset + limite]

@app.get("/usuarios/{usuario_id}", response_model=UsuarioOut)
async def obter(usuario_id: int = Path(ge=1)):
    if usuario_id not in banco:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Usuário não encontrado")
    return banco[usuario_id]

@app.post("/usuarios", response_model=UsuarioOut, status_code=status.HTTP_201_CREATED)
async def criar(dados: UsuarioIn):
    global proximo_id
    usuario = {"id": proximo_id, **dados.model_dump()}
    banco[proximo_id] = usuario
    proximo_id += 1
    return usuario

@app.delete("/usuarios/{usuario_id}", status_code=status.HTTP_204_NO_CONTENT)
async def remover(usuario_id: int):
    banco.pop(usuario_id, None)
```

```bash
uvicorn main:app --reload
```

Abra `http://localhost:8000/docs` — a documentação interativa (Swagger UI) é gerada automaticamente a partir das anotações de tipo. É por isso que a Fase 8 importava tanto.

> **Exercício:** implemente um CRUD completo de "tarefas" com filtro por status, paginação e validação. Teste tudo pelo `/docs`.

---

## Fase 15 — FastAPI avançado: Pydantic, DI, middleware e JWT

### Pydantic v2 a fundo

```python
from pydantic import BaseModel, Field, field_validator, model_validator, ConfigDict
from datetime import datetime
from typing import Annotated

class ProdutoIn(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    nome: Annotated[str, Field(min_length=1, max_length=200)]
    preco: Annotated[float, Field(gt=0)]
    preco_promocional: float | None = None
    tags: list[str] = Field(default_factory=list, max_length=10)
    criado_em: datetime = Field(default_factory=datetime.utcnow)

    @field_validator("nome")
    @classmethod
    def nome_capitalizado(cls, v: str) -> str:
        return v.title()

    @model_validator(mode="after")
    def promocao_menor_que_preco(self):
        if self.preco_promocional and self.preco_promocional >= self.preco:
            raise ValueError("Promoção deve ser menor que o preço")
        return self

# Métodos de serialização e desserialização do modelo
produto.model_dump()                      # Converte o modelo em um dicionário Python
produto.model_dump_json()                 # Serializa o modelo diretamente em uma string JSON
produto.model_dump(exclude={"criado_em"})
ProdutoIn.model_validate({"nome": "x", "preco": 10})
```

Separe sempre os modelos de **entrada**, **saída** e **banco**. Nunca devolva o hash de senha porque o modelo era o mesmo.

### Configuração

```python
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    database_url: str
    cors_origins: list[str] = ["http://localhost:3000"]

from functools import lru_cache

@lru_cache
def get_settings() -> Settings:
    return Settings()
```

### Injeção de dependências

O sistema de DI do FastAPI é um dos seus pontos mais fortes. Dependências são funções (ou corrotinas) declaradas como parâmetro.

```python
from typing import Annotated
from fastapi import Depends

async def get_db():
    async with async_session() as session:
        try:
            yield session          # O trecho posterior ao yield é executado após o envio da resposta
            await session.commit()
        except Exception:
            await session.rollback()
            raise

DbSession = Annotated[AsyncSession, Depends(get_db)]

@app.get("/produtos")
async def listar(db: DbSession):
    ...

# Dependências aninhadas: uma dependência pode declarar outras, que o framework resolve recursivamente
async def paginacao(limite: int = 10, offset: int = 0) -> dict:
    return {"limite": limite, "offset": offset}

Paginacao = Annotated[dict, Depends(paginacao)]

# Dependência aplicada ao router ou à aplicação inteira, quando o valor de retorno não é utilizado
app = FastAPI(dependencies=[Depends(verificar_api_key)])
```

Em testes, você sobrescreve dependências sem tocar no código de produção:

```python
app.dependency_overrides[get_db] = get_db_teste
```

### Middleware

Middleware é código que roda **antes e depois** de cada requisição. Use para logging, métricas, request-id, timing, CORS, compressão.

```python
import time, uuid, logging
from fastapi import FastAPI, Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.middleware.cors import CORSMiddleware
from starlette.middleware.gzip import GZipMiddleware

logger = logging.getLogger(__name__)

# Forma 1: decorator — adequada a middlewares simples e específicos da aplicação
@app.middleware("http")
async def adicionar_tempo_processamento(request: Request, call_next):
    inicio = time.perf_counter()
    resposta = await call_next(request)
    duracao = time.perf_counter() - inicio
    resposta.headers["X-Process-Time"] = f"{duracao:.4f}"
    return resposta

# Forma 2: classe — reutilizável, testável isoladamente e apta a receber parâmetros de configuração
class RequestIDMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        request_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
        request.state.request_id = request_id
        try:
            resposta = await call_next(request)
        except Exception:
            logger.exception("erro não tratado", extra={"request_id": request_id})
            raise
        resposta.headers["X-Request-ID"] = request_id
        logger.info(
            "%s %s -> %s",
            request.method, request.url.path, resposta.status_code,
            extra={"request_id": request_id},
        )
        return resposta

app.add_middleware(RequestIDMiddleware)
app.add_middleware(GZipMiddleware, minimum_size=1000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,     # A lista não deve conter ["*"] quando allow_credentials estiver ativo
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**Atenção à ordem:** middlewares são executados na ordem inversa da adição. O último adicionado é o mais externo.

Middleware de rate limiting simples:

```python
from collections import defaultdict
from fastapi.responses import JSONResponse

class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, limite: int = 100, janela: int = 60):
        super().__init__(app)
        self.limite, self.janela = limite, janela
        self.requisicoes: dict[str, list[float]] = defaultdict(list)

    async def dispatch(self, request: Request, call_next):
        ip = request.client.host
        agora = time.time()
        self.requisicoes[ip] = [
            t for t in self.requisicoes[ip] if agora - t < self.janela
        ]
        if len(self.requisicoes[ip]) >= self.limite:
            return JSONResponse({"detail": "Rate limit excedido"}, status_code=429)
        self.requisicoes[ip].append(agora)
        return await call_next(request)
```

> Em produção com múltiplas réplicas, use Redis para o contador — memória local não funciona quando há vários pods.

### Autenticação com JWT

Um JWT tem três partes separadas por ponto: `header.payload.signature`, todas em Base64URL. A assinatura garante integridade — **não** confidencialidade. Nunca coloque dados sensíveis no payload.

```bash
pip install "pyjwt[crypto]" "passlib[bcrypt]"
```

```python
# security.py
from datetime import datetime, timedelta, timezone
import jwt
from jwt.exceptions import InvalidTokenError
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_senha(senha: str) -> str:
    return pwd_context.hash(senha)

def verificar_senha(plana: str, hashed: str) -> bool:
    return pwd_context.verify(plana, hashed)

def criar_access_token(subject: str, scopes: list[str], expires_delta: timedelta) -> str:
    agora = datetime.now(timezone.utc)
    payload = {
        "sub": subject,                       # Subject: identificador do usuário a quem o token se refere
        "scopes": scopes,                     # Permissões concedidas a este token específico
        "iat": agora,                         # Issued at: instante da emissão
        "exp": agora + expires_delta,         # Expiration: instante a partir do qual o token perde a validade
        "iss": "minha-api",                   # Issuer: serviço responsável pela emissão
        "aud": "minha-api-clients",           # Audience: destinatário legítimo do token
        "jti": str(uuid.uuid4()),             # JWT ID: identificador único que viabiliza a revogação individual
        "type": "access",
    }
    return jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm)

def decodificar_token(token: str) -> dict:
    return jwt.decode(
        token,
        settings.secret_key,
        algorithms=[settings.algorithm],      # Lista explícita e fechada de algoritmos aceitos, o que neutraliza o ataque conhecido como alg none
        audience="minha-api-clients",
        issuer="minha-api",
        options={"require": ["exp", "iat", "sub"]},
    )
```

### Validando o token nos endpoints

```python
from fastapi import Depends, HTTPException, status, Security
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm, SecurityScopes

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="auth/login",
    scopes={"leitura": "Ler dados", "escrita": "Modificar dados", "admin": "Tudo"},
)

async def usuario_atual(
    security_scopes: SecurityScopes,
    token: Annotated[str, Depends(oauth2_scheme)],
    db: DbSession,
) -> Usuario:
    autenticar = (
        f'Bearer scope="{security_scopes.scope_str}"'
        if security_scopes.scopes else "Bearer"
    )
    credenciais_invalidas = HTTPException(
        status.HTTP_401_UNAUTHORIZED,
        detail="Credenciais inválidas",
        headers={"WWW-Authenticate": autenticar},
    )

    try:
        payload = decodificar_token(token)
        if payload.get("type") != "access":
            raise credenciais_invalidas
        username: str | None = payload.get("sub")
        if username is None:
            raise credenciais_invalidas
        scopes_token: list[str] = payload.get("scopes", [])
    except InvalidTokenError:
        raise credenciais_invalidas

    usuario = await buscar_usuario(db, username)
    if usuario is None or not usuario.ativo:
        raise credenciais_invalidas

    for escopo in security_scopes.scopes:
        if escopo not in scopes_token:
            raise HTTPException(
                status.HTTP_403_FORBIDDEN,
                detail="Permissão insuficiente",
                headers={"WWW-Authenticate": autenticar},
            )
    return usuario

# Aplicação da dependência nos endpoints
@app.get("/perfil")
async def perfil(usuario: Annotated[Usuario, Depends(usuario_atual)]):
    return usuario

@app.delete("/usuarios/{id}")
async def remover(
    id: int,
    usuario: Annotated[Usuario, Security(usuario_atual, scopes=["admin"])],
):
    ...
```

### Login e refresh token

```python
@app.post("/auth/login")
async def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], db: DbSession):
    usuario = await buscar_usuario(db, form.username)
    if not usuario or not verificar_senha(form.password, usuario.senha_hash):
        # Mensagem deliberadamente genérica: não deve revelar se o usuário existe na base
        raise HTTPException(401, "Usuário ou senha incorretos")

    access = criar_access_token(usuario.email, usuario.scopes, timedelta(minutes=15))
    refresh = criar_refresh_token(usuario.email, timedelta(days=7))
    return {"access_token": access, "refresh_token": refresh, "token_type": "bearer"}

@app.post("/auth/refresh")
async def refresh_token(token: str, db: DbSession):
    payload = decodificar_token(token)
    if payload.get("type") != "refresh":
        raise HTTPException(401, "Token inválido")
    if await token_revogado(payload["jti"]):
        raise HTTPException(401, "Token revogado")
    ...
```

**Checklist de segurança de JWT:**

- Access token curto (5 a 15 min); refresh token longo, armazenado e revogável.
- `SECRET_KEY` forte, vinda de variável de ambiente ou secret manager. Nunca no código.
- Sempre passe `algorithms=[...]` explicitamente ao decodificar.
- Valide `exp`, `iss` e `aud`.
- Em navegador, prefira cookie `HttpOnly` + `Secure` + `SameSite=Strict` a `localStorage` (imune a XSS roubar o token).
- Para revogação, mantenha uma denylist de `jti` no Redis.
- Para múltiplos serviços, considere RS256 (chave assimétrica): só o emissor assina, todos verificam com a chave pública.

### Organização com routers e tratamento global de erros

```python
# routers/produtos.py — cada conjunto coeso de endpoints em seu próprio módulo
from fastapi import APIRouter

router = APIRouter(prefix="/produtos", tags=["produtos"])

@router.get("/")
async def listar(): ...

# main.py — composição da aplicação a partir dos routers e dos manipuladores globais
from fastapi import Request
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await engine.connect()          # Inicialização: executada uma única vez, antes do atendimento da primeira requisição
    yield
    await engine.dispose()          # Finalização: liberação ordenada de recursos durante o encerramento

app = FastAPI(lifespan=lifespan)
app.include_router(produtos.router)

@app.exception_handler(AppError)
async def app_error_handler(request: Request, exc: AppError):
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc), "request_id": request.state.request_id},
    )
```

### Tarefas em background

```python
from fastapi import BackgroundTasks

@app.post("/pedidos")
async def criar_pedido(pedido: PedidoIn, tarefas: BackgroundTasks):
    novo = await salvar(pedido)
    tarefas.add_task(enviar_email_confirmacao, novo.email)   # Executado após o envio da resposta ao cliente
    return novo
```

Para trabalhos pesados ou que precisam de retry e persistência, use Celery, Dramatiq ou ARQ em vez de `BackgroundTasks`.

### Testando a API

```python
from fastapi.testclient import TestClient
import pytest
from httpx import AsyncClient, ASGITransport

client = TestClient(app)

def test_criar_usuario():
    r = client.post("/usuarios", json={"nome": "Ana", "email": "a@b.com", "idade": 30})
    assert r.status_code == 201
    assert r.json()["nome"] == "Ana"

@pytest.mark.asyncio
async def test_async():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        r = await ac.get("/usuarios")
    assert r.status_code == 200
```

> **Exercício:** construa uma API completa com registro, login com JWT, refresh token, escopos (`usuario` e `admin`), middleware de request-id + logging + rate limit, tratamento global de erros e testes cobrindo os casos 401 e 403.

---

## Fase 16 — Streaming, SSE e WebSockets

### `StreamingResponse` — enviando dados aos poucos

Útil quando a resposta é grande demais para caber na memória ou quando você quer que o cliente comece a receber antes do fim do processamento.

```python
from fastapi.responses import StreamingResponse
import csv, io

@app.get("/relatorio.csv")
async def baixar_relatorio(db: DbSession):
    async def gerar():
        buffer = io.StringIO()
        writer = csv.writer(buffer)
        writer.writerow(["id", "nome", "valor"])
        yield buffer.getvalue()

        async for linha in db.stream(select(Pedido)):      # Consome o resultado sob demanda, sem carregá-lo integralmente na memória
            buffer.seek(0); buffer.truncate(0)
            writer.writerow([linha.id, linha.nome, linha.valor])
            yield buffer.getvalue()

    return StreamingResponse(
        gerar(),
        media_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="relatorio.csv"'},
    )
```

Repare que o generator da Fase 9 é exatamente a peça que torna isso possível.

### Server-Sent Events (SSE)

Fluxo unidirecional servidor → cliente, sobre HTTP comum. Ideal para notificações, progresso de tarefas e respostas de LLM token a token.

```python
import json, asyncio

@app.get("/eventos")
async def eventos(request: Request):
    async def gerador():
        contador = 0
        while True:
            if await request.is_disconnected():   # Encerra o gerador quando o cliente interrompe a conexão
                break
            contador += 1
            dados = json.dumps({"contador": contador, "hora": str(datetime.now())})
            yield f"id: {contador}\nevent: atualizacao\ndata: {dados}\n\n"
            await asyncio.sleep(1)

    return StreamingResponse(
        gerador(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",     # Desativa o buffer do Nginx, que de outro modo reteria os eventos
        },
    )
```

No navegador: `new EventSource("/eventos")` — com reconexão automática de graça.

### WebSockets

Comunicação bidirecional e persistente. Use para chat, jogos, dashboards ao vivo, colaboração em tempo real.

```python
from fastapi import WebSocket, WebSocketDisconnect, WebSocketException, Query

class GerenciadorConexoes:
    def __init__(self) -> None:
        self.ativas: dict[str, set[WebSocket]] = {}

    async def conectar(self, sala: str, ws: WebSocket) -> None:
        await ws.accept()
        self.ativas.setdefault(sala, set()).add(ws)

    def desconectar(self, sala: str, ws: WebSocket) -> None:
        self.ativas.get(sala, set()).discard(ws)

    async def broadcast(self, sala: str, mensagem: dict) -> None:
        mortas = []
        for ws in self.ativas.get(sala, set()):
            try:
                await ws.send_json(mensagem)
            except Exception:
                mortas.append(ws)
        for ws in mortas:
            self.desconectar(sala, ws)

manager = GerenciadorConexoes()

# Autenticação: no handshake iniciado pelo navegador não é possível enviar o cabeçalho Authorization.
# O token deve, portanto, trafegar por query string ou cookie e ser validado antes do accept.
async def usuario_ws(token: str = Query(...)) -> Usuario:
    try:
        payload = decodificar_token(token)
    except InvalidTokenError:
        raise WebSocketException(code=1008, reason="Token inválido")
    return await buscar_usuario_por_email(payload["sub"])

@app.websocket("/ws/{sala}")
async def websocket_sala(
    websocket: WebSocket,
    sala: str,
    usuario: Annotated[Usuario, Depends(usuario_ws)],
):
    await manager.conectar(sala, websocket)
    await manager.broadcast(sala, {"tipo": "entrou", "usuario": usuario.nome})
    try:
        while True:
            dados = await websocket.receive_json()
            await manager.broadcast(sala, {
                "tipo": "mensagem",
                "usuario": usuario.nome,
                "texto": dados["texto"],
            })
    except WebSocketDisconnect:
        manager.desconectar(sala, websocket)
        await manager.broadcast(sala, {"tipo": "saiu", "usuario": usuario.nome})
```

Heartbeat para detectar conexões mortas:

```python
async def heartbeat(ws: WebSocket, intervalo: int = 30):
    while True:
        await asyncio.sleep(intervalo)
        try:
            await ws.send_json({"tipo": "ping"})
        except Exception:
            break
```

> **Escalando WebSockets:** com várias réplicas, um cliente conectado no pod A não recebe a mensagem publicada no pod B. Solução: Redis Pub/Sub (ou NATS/Kafka) como barramento entre as instâncias.

### Cliente WebSocket em Python

```python
import websockets, json

async def cliente():
    uri = "wss://api.exemplo.com/ws/geral?token=abc"
    async with websockets.connect(uri) as ws:
        await ws.send(json.dumps({"texto": "olá"}))
        async for mensagem in ws:
            print(json.loads(mensagem))
```

### Upload e download de arquivos grandes

```python
from fastapi import UploadFile, File
import aiofiles

@app.post("/upload")
async def upload(arquivo: UploadFile = File(...)):
    async with aiofiles.open(f"/data/{arquivo.filename}", "wb") as f:
        while chunk := await arquivo.read(1024 * 1024):   # Lê o arquivo em blocos de um megabyte, evitando carregá-lo por inteiro
            await f.write(chunk)
    return {"nome": arquivo.filename}
```

> **Exercício:** faça um chat com salas, autenticação por JWT no handshake, histórico persistido e um endpoint SSE que emite o progresso de uma tarefa longa iniciada por POST.

---

## Fase 17 — HTTPS, TLS e endpoints seguros

### Por que HTTPS

TLS garante confidencialidade (ninguém lê no meio do caminho), integridade (ninguém altera) e autenticidade (você está falando com o servidor certo). Sem HTTPS, o token JWT da Fase 15 trafega em texto claro.

### Certificado local para desenvolvimento

```bash
# O utilitário mkcert emite certificados reconhecidos pelo repositório de confiança local,
# o que evita os avisos de segurança gerados por certificados autoassinados via openssl
mkcert -install
mkcert localhost 127.0.0.1 ::1

uvicorn main:app \
  --ssl-keyfile ./localhost-key.pem \
  --ssl-certfile ./localhost.pem \
  --port 8443
```

### Em produção: TLS termina no proxy

Na prática você **não** coloca o certificado no Uvicorn em produção. O TLS é terminado por um proxy reverso (Nginx, Traefik, Caddy) ou pelo Ingress do Kubernetes, e a aplicação roda em HTTP interno.

```nginx
server {
    listen 443 ssl http2;
    server_name api.exemplo.com;

    ssl_certificate     /etc/letsencrypt/live/api.exemplo.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/api.exemplo.com/privkey.pem;
    ssl_protocols       TLSv1.2 TLSv1.3;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host              $host;
        proxy_set_header X-Real-IP         $remote_addr;
        proxy_set_header X-Forwarded-For   $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;

        # Cabeçalhos exigidos para a negociação de upgrade do protocolo, sem os quais o WebSocket falha
        proxy_http_version 1.1;
        proxy_set_header Upgrade    $http_upgrade;
        proxy_set_header Connection "upgrade";
    }
}

server {
    listen 80;
    server_name api.exemplo.com;
    return 301 https://$host$request_uri;
}
```

### Ajustes na aplicação

```python
from starlette.middleware.trustedhost import TrustedHostMiddleware
from starlette.middleware.httpsredirect import HTTPSRedirectMiddleware

app.add_middleware(TrustedHostMiddleware, allowed_hosts=["api.exemplo.com"])
if settings.ambiente == "producao":
    app.add_middleware(HTTPSRedirectMiddleware)

@app.middleware("http")
async def headers_de_seguranca(request: Request, call_next):
    resposta = await call_next(request)
    resposta.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    resposta.headers["X-Content-Type-Options"] = "nosniff"
    resposta.headers["X-Frame-Options"] = "DENY"
    resposta.headers["Content-Security-Policy"] = "default-src 'self'"
    resposta.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    return resposta
```

Rode o Uvicorn com `--proxy-headers --forwarded-allow-ips="*"` para que ele confie nos headers `X-Forwarded-*` do proxy.

### Cliente Python com verificação de certificado

```python
import httpx, ssl

# A verificação do certificado é o comportamento padrão e não deve ser desativada em produção
async with httpx.AsyncClient(verify=True) as client:
    r = await client.get("https://api.exemplo.com/dados")

# TLS mútuo: além de validar o servidor, o cliente apresenta o próprio certificado.
# Prática usual na comunicação entre serviços internos.
contexto = ssl.create_default_context(cafile="ca.pem")
contexto.load_cert_chain("client.pem", "client-key.pem")
async with httpx.AsyncClient(verify=contexto) as client:
    ...
```

> **Exercício:** rode sua API com HTTPS local via mkcert, depois coloque um Nginx na frente terminando TLS e verifique que os headers de segurança e o WebSocket continuam funcionando.

---

## Fase 18 — Banco de dados com SQLAlchemy assíncrono

```bash
pip install "sqlalchemy[asyncio]" asyncpg alembic
```

### Modelos

```python
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, DateTime, func
from datetime import datetime

class Base(DeclarativeBase):
    pass

class Usuario(Base):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    senha_hash: Mapped[str] = mapped_column(String(255))
    ativo: Mapped[bool] = mapped_column(default=True)
    criado_em: Mapped[datetime] = mapped_column(server_default=func.now())

    pedidos: Mapped[list["Pedido"]] = relationship(back_populates="usuario")

class Pedido(Base):
    __tablename__ = "pedidos"

    id: Mapped[int] = mapped_column(primary_key=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id", ondelete="CASCADE"))
    valor: Mapped[float]

    usuario: Mapped[Usuario] = relationship(back_populates="pedidos")
```

### Engine, sessão e consultas

```python
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

engine = create_async_engine(
    settings.database_url,          # Formato esperado: postgresql+asyncpg://usuário:senha@host/banco
    pool_size=20,
    max_overflow=10,
    pool_pre_ping=True,             # Testa a conexão antes de entregá-la, evitando falhas por conexões ociosas encerradas pelo servidor
    echo=settings.debug,
)
async_session = async_sessionmaker(engine, expire_on_commit=False)

async def listar_usuarios(db: AsyncSession, limite: int = 10) -> list[Usuario]:
    stmt = (
        select(Usuario)
        .where(Usuario.ativo.is_(True))
        .options(selectinload(Usuario.pedidos))   # Carrega os relacionamentos em consulta adicional única, eliminando o problema N+1
        .order_by(Usuario.criado_em.desc())
        .limit(limite)
    )
    resultado = await db.execute(stmt)
    return list(resultado.scalars().all())

# Leitura em fluxo de resultados extensos, técnica complementar ao streaming apresentado na Fase 16
async def exportar(db: AsyncSession):
    stmt = select(Pedido)
    async for pedido in await db.stream_scalars(stmt):
        yield pedido
```

### Migrações com Alembic

```bash
alembic init -t async migrations
alembic revision --autogenerate -m "cria tabela usuarios"
alembic upgrade head
alembic downgrade -1
```

Nunca altere o schema em produção na mão. Toda mudança vira uma migração versionada no Git.

### Cache com Redis

```python
import redis.asyncio as redis
import json

r = redis.from_url(settings.redis_url, decode_responses=True)

async def buscar_com_cache(chave: str, ttl: int = 300):
    if (cache := await r.get(chave)) is not None:
        return json.loads(cache)
    dados = await consulta_cara()
    await r.setex(chave, ttl, json.dumps(dados))
    return dados
```

> **Exercício:** migre sua API para PostgreSQL com SQLAlchemy async, crie as migrações com Alembic, adicione cache em Redis nos endpoints de leitura e resolva um problema N+1 identificado com `echo=True`.

---

## Fase 19 — Docker

### Conceitos

- **Imagem:** template imutável com a aplicação e suas dependências.
- **Contêiner:** instância em execução de uma imagem.
- **Volume:** armazenamento persistente fora do ciclo de vida do contêiner.
- **Rede:** como contêineres se enxergam.

### Dockerfile multi-stage para Python

```dockerfile
# syntax=docker/dockerfile:1 — habilita a sintaxe estendida do BuildKit

# ---------- Estágio 1: compilação e instalação das dependências ----------
FROM python:3.12-slim AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
        build-essential libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# ---------- Estágio 2: imagem final, contendo apenas o necessário à execução ----------
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH=/home/app/.local/bin:$PATH

RUN apt-get update && apt-get install -y --no-install-recommends libpq5 curl \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --create-home --uid 1000 app

WORKDIR /app
USER app

COPY --from=builder --chown=app:app /root/.local /home/app/.local
COPY --chown=app:app ./src ./src

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000", \
     "--proxy-headers", "--forwarded-allow-ips=*"]
```

**Boas práticas aplicadas acima:**

- Multi-stage: as ferramentas de compilação não vão para a imagem final.
- `COPY requirements.txt` antes do código: aproveita o cache de camadas do Docker. Mudar o código não reinstala as dependências.
- Usuário não-root: requisito de segurança básico (e exigido por muitos clusters).
- `PYTHONUNBUFFERED=1`: sem isso, os logs ficam presos no buffer e você não vê nada.
- Healthcheck: o orquestrador precisa saber se o app está vivo.

`.dockerignore`:

```
.git
.venv
__pycache__
*.pyc
.pytest_cache
.env
tests/
```

### Comandos essenciais

```bash
docker build -t minha-api:1.0 .
docker run -d -p 8000:8000 --env-file .env --name api minha-api:1.0
docker logs -f api
docker exec -it api /bin/bash
docker ps -a
docker stop api && docker rm api
docker image prune -a
```

### Docker Compose

```yaml
services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      DATABASE_URL: postgresql+asyncpg://postgres:senha@db:5432/app
      REDIS_URL: redis://cache:6379/0
    depends_on:
      db:
        condition: service_healthy
      cache:
        condition: service_started
    volumes:
      - ./src:/app/src          # Montagem do código-fonte para recarga automática durante o desenvolvimento
    restart: unless-stopped

  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_PASSWORD: senha
      POSTGRES_DB: app
    volumes:
      - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
      retries: 5

  cache:
    image: redis:7-alpine

volumes:
  pgdata:
```

```bash
docker compose up -d --build
docker compose logs -f api
docker compose exec api alembic upgrade head
docker compose down -v
```

### Controlando Docker com Python

```bash
pip install docker
```

```python
import docker

client = docker.from_env()

# Execução de um contêiner com limites explícitos de memória e de processamento
container = client.containers.run(
    "python:3.12-slim",
    command=["python", "-c", "print('olá do contêiner')"],
    detach=True,
    mem_limit="256m",
    cpu_quota=50000,          # Restringe o contêiner à metade de um núcleo de CPU
    network_disabled=False,
    remove=False,
)
container.wait()
print(container.logs().decode())
container.remove()

# Listagem dos contêineres e coleta de métricas de utilização
for c in client.containers.list(all=True):
    print(c.name, c.status, c.image.tags)

stats = container.stats(stream=False)
print(stats["memory_stats"]["usage"])

# Construção de imagem a partir de um Dockerfile, com acompanhamento do log de build
imagem, logs = client.images.build(path=".", tag="minha-api:dev", rm=True)
for linha in logs:
    print(linha.get("stream", ""), end="")

# Assinatura do fluxo de eventos do daemon, útil para auditoria e automação reativa
for evento in client.events(decode=True):
    print(evento["Action"], evento.get("Actor", {}).get("Attributes", {}).get("name"))
```

Isso é a base para construir sandboxes, runners de CI e plataformas que executam código de terceiros.

### Testes de integração com Testcontainers

```bash
pip install testcontainers[postgres]
```

```python
from testcontainers.postgres import PostgresContainer
import pytest

@pytest.fixture(scope="session")
def postgres():
    with PostgresContainer("postgres:16-alpine") as pg:
        yield pg.get_connection_url()
```

Bancos reais e descartáveis nos testes, sem mock frágil.

> **Exercício:** containerize sua API, suba o stack completo com Compose (API + Postgres + Redis + Nginx com TLS), e escreva um script Python que use a lib `docker` para construir a imagem, rodar os testes dentro de um contêiner e reportar o resultado.

---

## Fase 20 — Kubernetes com Python

### Conceitos mínimos

| Objeto | Para que serve |
|---|---|
| **Pod** | menor unidade — um ou mais contêineres que compartilham rede |
| **Deployment** | mantém N réplicas de pods, faz rollout e rollback |
| **Service** | IP e DNS estáveis para um conjunto de pods |
| **Ingress** | entrada HTTP/HTTPS externa, roteamento por host/path |
| **ConfigMap / Secret** | configuração e credenciais separadas da imagem |
| **HPA** | escala réplicas automaticamente por CPU/memória/métrica |
| **Job / CronJob** | tarefas pontuais ou agendadas |
| **Namespace** | isolamento lógico de recursos |

### Manifests da aplicação

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: minha-api
  labels: { app: minha-api }
spec:
  replicas: 3
  selector:
    matchLabels: { app: minha-api }
  template:
    metadata:
      labels: { app: minha-api }
    spec:
      securityContext:
        runAsNonRoot: true
        runAsUser: 1000
      containers:
        - name: api
          image: registry.exemplo.com/minha-api:1.0.0
          ports:
            - containerPort: 8000
          env:
            - name: DATABASE_URL
              valueFrom:
                secretKeyRef: { name: api-secrets, key: database-url }
            - name: SECRET_KEY
              valueFrom:
                secretKeyRef: { name: api-secrets, key: jwt-secret }
          envFrom:
            - configMapRef: { name: api-config }
          resources:
            requests: { memory: "256Mi", cpu: "250m" }
            limits:   { memory: "512Mi", cpu: "500m" }
          livenessProbe:               # Sonda de vitalidade: a falha reiterada provoca a reinicialização do contêiner
            httpGet: { path: /health/live, port: 8000 }
            initialDelaySeconds: 10
            periodSeconds: 30
          readinessProbe:              # Sonda de prontidão: a falha remove o pod do balanceamento, sem reiniciá-lo
            httpGet: { path: /health/ready, port: 8000 }
            initialDelaySeconds: 5
            periodSeconds: 10
---
apiVersion: v1
kind: Service
metadata:
  name: minha-api
spec:
  selector: { app: minha-api }
  ports:
    - port: 80
      targetPort: 8000
---
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: minha-api
  annotations:
    cert-manager.io/cluster-issuer: letsencrypt-prod
    nginx.ingress.kubernetes.io/proxy-read-timeout: "3600"   # Tempo ampliado, necessário à manutenção de conexões WebSocket
spec:
  ingressClassName: nginx
  tls:
    - hosts: [api.exemplo.com]
      secretName: api-tls          # Secret preenchido automaticamente pelo cert-manager após a emissão
  rules:
    - host: api.exemplo.com
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service:
                name: minha-api
                port: { number: 80 }
---
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: minha-api
spec:
  scaleTargetRef: { apiVersion: apps/v1, kind: Deployment, name: minha-api }
  minReplicas: 3
  maxReplicas: 20
  metrics:
    - type: Resource
      resource:
        name: cpu
        target: { type: Utilization, averageUtilization: 70 }
```

Os endpoints de probe na aplicação:

```python
@app.get("/health/live")
async def live():
    return {"status": "ok"}        # Atesta apenas que o processo está em execução, sem verificar dependências

@app.get("/health/ready")
async def ready(db: DbSession):
    await db.execute(text("SELECT 1"))    # Confirma que as dependências externas estão acessíveis antes de receber tráfego
    return {"status": "ready"}
```

### Comandos essenciais

```bash
kubectl apply -f k8s/
kubectl get pods -w
kubectl logs -f deploy/minha-api
kubectl describe pod <nome>
kubectl exec -it <pod> -- /bin/bash
kubectl port-forward svc/minha-api 8000:80
kubectl rollout status deploy/minha-api
kubectl rollout undo deploy/minha-api
kubectl scale deploy/minha-api --replicas=5

# Provisionamento de um cluster local para estudo e testes
kind create cluster --name estudo
minikube start
```

### O client Python do Kubernetes

Aqui Python vira ferramenta de automação de infraestrutura.

```bash
pip install kubernetes
```

```python
from kubernetes import client, config, watch

# Execução fora do cluster: as credenciais são lidas do arquivo ~/.kube/config
config.load_kube_config()
# Execução dentro de um pod: as credenciais provêm da ServiceAccount montada no contêiner
# config.load_incluster_config()

v1 = client.CoreV1Api()
apps = client.AppsV1Api()

# Listagem dos pods de um namespace, com o estado e o nó de alocação de cada um
for pod in v1.list_namespaced_pod(namespace="default").items:
    print(pod.metadata.name, pod.status.phase, pod.spec.node_name)

# Leitura dos registros de log de um pod específico
logs = v1.read_namespaced_pod_log(name="meu-pod", namespace="default", tail_lines=100)

# Alteração do número de réplicas de um Deployment
apps.patch_namespaced_deployment_scale(
    name="minha-api",
    namespace="default",
    body={"spec": {"replicas": 5}},
)

# Reinício controlado dos pods, equivalente ao comando kubectl rollout restart:
# a alteração da anotação modifica o template e dispara um novo rollout
from datetime import datetime, timezone
apps.patch_namespaced_deployment(
    name="minha-api",
    namespace="default",
    body={"spec": {"template": {"metadata": {"annotations": {
        "kubectl.kubernetes.io/restartedAt": datetime.now(timezone.utc).isoformat()
    }}}}},
)
```

### Criando recursos programaticamente

```python
def criar_deployment(nome: str, imagem: str, replicas: int = 1):
    container = client.V1Container(
        name=nome,
        image=imagem,
        ports=[client.V1ContainerPort(container_port=8000)],
        resources=client.V1ResourceRequirements(
            requests={"cpu": "250m", "memory": "256Mi"},
            limits={"cpu": "500m", "memory": "512Mi"},
        ),
    )
    template = client.V1PodTemplateSpec(
        metadata=client.V1ObjectMeta(labels={"app": nome}),
        spec=client.V1PodSpec(containers=[container]),
    )
    spec = client.V1DeploymentSpec(
        replicas=replicas,
        selector=client.V1LabelSelector(match_labels={"app": nome}),
        template=template,
    )
    deployment = client.V1Deployment(
        api_version="apps/v1", kind="Deployment",
        metadata=client.V1ObjectMeta(name=nome), spec=spec,
    )
    return apps.create_namespaced_deployment(namespace="default", body=deployment)
```

### Watch — reagindo a eventos do cluster

```python
w = watch.Watch()
for evento in w.stream(v1.list_namespaced_pod, namespace="default", timeout_seconds=0):
    tipo = evento["type"]                  # Valores possíveis: ADDED, MODIFIED e DELETED
    pod = evento["object"]
    if tipo == "MODIFIED" and pod.status.phase == "Failed":
        alertar(f"Pod {pod.metadata.name} falhou")
```

Repare que `w.stream` é um iterador — a Fase 9 aparece de novo.

### Client assíncrono

```python
from kubernetes_asyncio import client as k8s, config as k8s_config
from kubernetes_asyncio.client.api_client import ApiClient

async def listar_pods():
    await k8s_config.load_kube_config()
    async with ApiClient() as api:
        v1 = k8s.CoreV1Api(api)
        pods = await v1.list_pod_for_all_namespaces()
        return [p.metadata.name for p in pods.items]
```

Isso permite integrar operações de cluster diretamente em endpoints FastAPI — um painel de administração interno, por exemplo.

### Operators com Kopf

Um *operator* estende o Kubernetes com lógica de negócio própria, reagindo a recursos customizados (CRDs). Kopf permite escrevê-los em Python.

```bash
pip install kopf kubernetes
```

```python
# operator.py — o processo permanece em execução, reagindo aos eventos do recurso customizado
import kopf, kubernetes

@kopf.on.create("exemplo.com", "v1", "bancosdedados")
async def criar_banco(spec, name, namespace, logger, patch, **kwargs):
    tamanho = spec.get("tamanho", "10Gi")
    logger.info("Provisionando banco %s com %s", name, tamanho)

    apps = kubernetes.client.AppsV1Api()
    corpo = montar_statefulset(name, tamanho)
    kopf.adopt(corpo)              # Estabelece o vínculo de propriedade com o recurso pai, habilitando a remoção em cascata
    apps.create_namespaced_stateful_set(namespace=namespace, body=corpo)

    patch.status["fase"] = "Provisionado"
    return {"criado-em": datetime.now(timezone.utc).isoformat()}

@kopf.on.update("exemplo.com", "v1", "bancosdedados")
async def atualizar(spec, old, new, diff, logger, **kwargs):
    logger.info("Mudanças: %s", diff)

@kopf.on.delete("exemplo.com", "v1", "bancosdedados")
async def deletar(name, logger, **kwargs):
    logger.info("Removendo %s", name)

@kopf.timer("exemplo.com", "v1", "bancosdedados", interval=60)
async def reconciliar(spec, status, patch, **kwargs):
    # Reconciliação periódica: função central de qualquer operator, responsável por
    # convergir continuamente o estado observado ao estado declarado no recurso
    ...
```

```bash
kopf run operator.py --verbose
```

O CRD correspondente:

```yaml
apiVersion: apiextensions.k8s.io/v1
kind: CustomResourceDefinition
metadata:
  name: bancosdedados.exemplo.com
spec:
  group: exemplo.com
  scope: Namespaced
  names:
    plural: bancosdedados
    singular: bancodedados
    kind: BancoDeDados
  versions:
    - name: v1
      served: true
      storage: true
      schema:
        openAPIV3Schema:
          type: object
          properties:
            spec:
              type: object
              properties:
                tamanho: { type: string }
                versao:  { type: string }
```

### RBAC para o seu app falar com a API do cluster

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: api-operator
---
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: gerenciar-deployments
rules:
  - apiGroups: ["apps"]
    resources: ["deployments", "deployments/scale"]
    verbs: ["get", "list", "watch", "patch", "update"]
  - apiGroups: [""]
    resources: ["pods", "pods/log"]
    verbs: ["get", "list", "watch"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: api-operator
subjects:
  - kind: ServiceAccount
    name: api-operator
roleRef:
  kind: Role
  name: gerenciar-deployments
  apiGroup: rbac.authorization.k8s.io
```

Princípio do menor privilégio: dê só os verbos que o app realmente usa.

### Helm

```bash
helm create minha-api
helm install minha-api ./minha-api -f values.prod.yaml
helm upgrade --install minha-api ./minha-api --set image.tag=1.2.0
helm rollback minha-api 1
```

Helm parametriza os manifests — um mesmo chart serve dev, staging e produção com `values` diferentes.

> **Exercício:** suba sua API em um cluster `kind` com Deployment, Service, Ingress, Secret e HPA. Depois escreva um script Python que monitora os pods via `watch`, e por fim um operator com Kopf que cria automaticamente um Deployment quando um CRD `MinhaApp` é aplicado.

---

## Fase 21 — Produção: observabilidade, CI/CD e segurança

### Os três pilares da observabilidade

**Logs estruturados:**

```python
import structlog

structlog.configure(processors=[
    structlog.processors.add_log_level,
    structlog.processors.TimeStamper(fmt="iso"),
    structlog.processors.JSONRenderer(),
])
log = structlog.get_logger()
log.info("pedido_criado", pedido_id=42, usuario_id=7, valor=99.90)
```

**Métricas (Prometheus):**

```python
from prometheus_fastapi_instrumentator import Instrumentator
from prometheus_client import Counter, Histogram

Instrumentator().instrument(app).expose(app)   # Coleta métricas das requisições e as publica no endpoint /metrics

pedidos_criados = Counter("pedidos_criados_total", "Pedidos criados", ["status"])
duracao_processamento = Histogram("processamento_segundos", "Duração")

pedidos_criados.labels(status="sucesso").inc()
with duracao_processamento.time():
    processar()
```

**Tracing distribuído (OpenTelemetry):**

```python
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.instrumentation.sqlalchemy import SQLAlchemyInstrumentor

FastAPIInstrumentor.instrument_app(app)
SQLAlchemyInstrumentor().instrument(engine=engine.sync_engine)
```

Com tracing você vê o caminho de uma requisição atravessando vários serviços — indispensável em microsserviços.

### Pipeline de CI/CD

```yaml
# .github/workflows/ci.yml — definição do fluxo de integração e entrega contínuas
name: CI/CD

on:
  push: { branches: [main] }
  pull_request:

jobs:
  qualidade:
    runs-on: ubuntu-latest
    services:
      postgres:
        image: postgres:16
        env: { POSTGRES_PASSWORD: senha }
        options: >-
          --health-cmd pg_isready --health-interval 10s --health-retries 5
        ports: ["5432:5432"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.12", cache: pip }
      - run: pip install -e ".[dev]"
      - run: ruff check src/ && ruff format --check src/
      - run: mypy src/
      - run: pytest --cov=src --cov-fail-under=80
      - run: pip-audit          # Verifica vulnerabilidades conhecidas nas dependências declaradas
      - run: bandit -r src/     # Analisa o código-fonte em busca de falhas de segurança recorrentes

  build-deploy:
    needs: qualidade
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: docker/build-push-action@v6
        with:
          push: true
          tags: registry.exemplo.com/minha-api:${{ github.sha }}
          cache-from: type=gha
          cache-to: type=gha,mode=max
      - run: |
          kubectl set image deployment/minha-api \
            api=registry.exemplo.com/minha-api:${{ github.sha }}
          kubectl rollout status deployment/minha-api --timeout=5m
```

### Checklist de segurança

- [ ] Nenhum segredo no código ou no Git (use `git-secrets`, `gitleaks`)
- [ ] Dependências auditadas (`pip-audit`) e atualizadas (Dependabot/Renovate)
- [ ] Imagem escaneada (`trivy image minha-api:1.0`)
- [ ] Contêiner rodando como usuário não-root, filesystem read-only quando possível
- [ ] SQL sempre parametrizado (o ORM já faz isso — nunca concatene strings)
- [ ] Validação rigorosa de toda entrada com Pydantic
- [ ] Rate limiting e limite de tamanho de payload
- [ ] CORS restrito a origens conhecidas
- [ ] Senhas com bcrypt ou argon2, nunca MD5/SHA1
- [ ] HTTPS obrigatório, HSTS ativo
- [ ] Logs sem PII, senhas ou tokens
- [ ] RBAC com menor privilégio no Kubernetes
- [ ] Backups testados (backup não restaurado não é backup)

### Performance

```python
# Análise de desempenho e de consumo de recursos
python -m cProfile -s cumtime script.py
pip install py-spy && py-spy top --pid 1234       # Profiler por amostragem, aplicável a processos já em execução
pip install memray && memray run script.py        # Análise detalhada das alocações de memória

# Ensaio de carga, para medir o comportamento sob concorrência real
pip install locust
```

Otimize com medição, não com intuição. Os gargalos quase sempre estão em I/O e consultas ao banco, não no seu laço Python.

---

## Fase 22 — Projeto final integrador

Construa **uma** aplicação que exercite todas as fases. Sugestão de escopo:

**"Plataforma de processamento de tarefas em tempo real"**

| Requisito | Fases exercitadas |
|---|---|
| API REST com CRUD de tarefas e projetos | 14, 15 |
| Autenticação JWT com escopos e refresh token | 15 |
| Middleware de request-id, logging, rate limit e métricas | 15, 21 |
| Processamento assíncrono com fila e workers | 12, 13 |
| Etapa CPU-bound em `ProcessPoolExecutor` | 12 |
| Upload de CSV grande processado em stream com generators | 9, 16 |
| SSE para progresso do processamento | 16 |
| WebSocket para notificações em tempo real com Redis Pub/Sub | 16, 18 |
| PostgreSQL com SQLAlchemy async e migrações Alembic | 18 |
| Testes com 80%+ de cobertura e Testcontainers | 11, 19 |
| Dockerfile multi-stage e Compose completo | 19 |
| Deploy em Kubernetes com HPA, Ingress TLS e probes | 17, 20 |
| Endpoint admin que consulta o cluster via client Python | 20 |
| Pipeline CI/CD com lint, tipos, testes, scan e deploy | 21 |
| Dashboard de métricas Prometheus + tracing | 21 |

Entregue com README explicando arquitetura, decisões e como rodar. Esse projeto vale mais no seu portfólio do que dez tutoriais concluídos.

---

## Recursos recomendados

**Documentação (leia a fonte primária)**
- Tutorial oficial do Python — docs.python.org/pt-br/3/tutorial
- FastAPI — fastapi.tiangolo.com (uma das melhores docs que existem)
- Pydantic, SQLAlchemy, asyncio, Kubernetes Python client

**Livros**
- *Python Fluente* — Luciano Ramalho (o melhor livro sobre Python idiomático)
- *Effective Python* — Brett Slatkin
- *Architecture Patterns with Python* — Percival & Gregory
- *Designing Data-Intensive Applications* — Kleppmann (não é Python, mas é essencial)

**Prática**
- Exercism (trilha Python com mentoria), Advent of Code, LeetCode
---

