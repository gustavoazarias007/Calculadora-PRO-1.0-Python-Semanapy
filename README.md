# Calculadora-Multiversal-Python-Semanapy

## 🌌 Calculadora Multiversal — Python

A **Calculadora Multiversal** é um projeto desenvolvido em Python como parte do desafio **Semanapy**, que tem como objetivo praticar programação diariamente, desenvolver o raciocínio lógico e aprimorar habilidades na construção de soluções utilizando a linguagem Python.

A aplicação funciona por meio de um menu interativo, oferecendo diferentes ferramentas matemáticas, desde operações básicas até cálculos de álgebra, geometria, estatística e probabilidade.

## Objetivo do Projeto

Desenvolver uma aplicação capaz de reunir diferentes operações matemáticas em um único programa, utilizando conceitos fundamentais da programação estruturada.

O projeto também busca colocar em prática:
- Criação e organização de funções.
- Estruturas condicionais (`if`, `elif` e `else`).
- Estruturas de repetição (`while`).
- Entrada e saída de dados (`input` e `print`).
- Tratamento de exceções (`try` e `except`).
- Utilização de bibliotecas nativas do Python.
- Manipulação e validação de dados numéricos.

## Funcionalidades

A calculadora possui cinco categorias principais:

### 1. Operações Básicas

Responsável pelos cálculos matemáticos fundamentais.

- Adição.
- Subtração.
- Multiplicação.
- Divisão.

**Validação:** o programa verifica se o usuário está tentando realizar uma divisão por zero.

### 2. Operações Intermediárias e Frações

Reúne operações matemáticas que exigem cálculos adicionais.

- Potenciação.
- Raiz quadrada.
- Cálculo de porcentagem.
- Calculadora de frações.

A calculadora de frações permite realizar adição, subtração, multiplicação e divisão, utilizando a biblioteca `fractions` para representar e calcular frações.

**Validações:** identifica frações inválidas, divisões por zero e tentativas de calcular raízes reais de números negativos.

### 3. Álgebra e Funções

Disponibiliza ferramentas para resolução de equações e funções matemáticas.

- Equações de 1º grau.
- Equações de 2º grau.
- Cálculo do discriminante (Delta).
- Resolução pela fórmula de Bhaskara.
- Cálculo de funções quadráticas.

O programa identifica se uma equação do segundo grau possui duas raízes reais, uma raiz real ou nenhuma raiz real.

### 4. Geometria e Medidas

Permite realizar cálculos geométricos e conversões de unidades.

**Cálculos geométricos:**
- Área de retângulos e quadrados.
- Área de triângulos.
- Área e circunferência de círculos.
- Volume de cubos.
- Volume de cilindros.

**Conversões:**
- Metros para centímetros.
- Metros para quilômetros.
- Celsius para Fahrenheit.
- Celsius para Kelvin.

### 5. Estatística e Probabilidade

Reúne ferramentas para análise de conjuntos numéricos e cálculos probabilísticos.

- Média aritmética.
- Mediana.
- Moda.
- Probabilidade simples.

O programa permite inserir vários números separados por espaço para realizar os cálculos estatísticos.

Na probabilidade simples, o usuário informa o número de casos favoráveis e o total de casos possíveis, recebendo o resultado em formato decimal e percentual.

## Estrutura e Funcionamento do Código

O código foi dividido em funções independentes, responsáveis por organizar cada categoria de operações.

### Função `ler_numero()`

Responsável por receber valores numéricos digitados pelo usuário.

Utiliza um laço `while` e tratamento de exceções para impedir que entradas inválidas interrompam a execução do programa.

Também permite utilizar vírgula ou ponto como separador decimal.

### Funções dos menus

Cada categoria possui sua própria função:

| Função | Responsabilidade |
|---|---|
| `menu_basicas()` | Operações fundamentais |
| `menu_intermediarias()` | Potenciação, raízes, porcentagem e frações |
| `menu_algebra()` | Equações e funções |
| `menu_geometria()` | Geometria e conversões |
| `menu_estatistica()` | Estatística e probabilidade |

Essa divisão facilita a organização, manutenção e compreensão do código.

### Função `iniciar_calculadora()`

É a função principal responsável por iniciar a aplicação.

Ela apresenta o menu principal e utiliza um laço de repetição `while True` para manter o programa funcionando enquanto o usuário desejar realizar cálculos.

Através de estruturas condicionais, identifica a opção escolhida e direciona o usuário para a categoria correspondente.

A opção `0` encerra a aplicação.

### Ponto de entrada do programa

Ao final do código, é utilizada a estrutura:

```python
if __name__ == "__main__":
    iniciar_calculadora()
```

Essa condição garante que a função principal seja executada quando o arquivo for iniciado diretamente.

## Bibliotecas Utilizadas

O projeto utiliza três bibliotecas nativas do Python:

| Biblioteca | Aplicação |
|---|---|
| `math` | Raízes quadradas e constantes matemáticas, como Pi |
| `statistics` | Média, mediana e moda |
| `fractions` | Representação e operações com frações |

Não é necessário instalar bibliotecas externas para executar o projeto.

## Como Executar

**Pré-requisitos:**
- Python 3 instalado.
- Editor de código ou terminal.

**Passo 1 — Clone o repositório:**

```bash
git clone URL_DO_REPOSITORIO
```

**Passo 2 — Entre na pasta do projeto:**

```bash
cd NOME_DO_REPOSITORIO
```

**Passo 3 — Execute o arquivo:**

```bash
python calculadora_multiversal.py
```

Após executar, o menu principal será apresentado no terminal.

## Exemplo de Utilização

Ao iniciar o programa, o usuário encontrará o seguinte menu:

```text
==========================================
     CALCULADORA MULTIVERSAL PYTHON
==========================================
1. Operações Básicas
2. Operações Intermediárias e Frações
3. Álgebra e Funções
4. Geometria e Medidas
5. Estatística e Probabilidade
0. Sair
==========================================
Escolha uma dimensão matemática:
```

Basta selecionar uma das opções para acessar as funcionalidades disponíveis.

## Aprendizados

O desenvolvimento deste projeto proporcionou a oportunidade de praticar diferentes conceitos da linguagem Python, principalmente a criação de funções, organização de código, estruturas de controle, validação de entradas e utilização de bibliotecas.

Mais do que construir uma calculadora, a proposta foi transformar conhecimentos teóricos em uma aplicação funcional, ampliando a experiência prática com programação.

## Sobre o Desafio

Este projeto faz parte do **Semanapy**, um desafio de programação que consiste em desenvolver e publicar um projeto por dia durante a semana, utilizando Python como ferramenta de aprendizado e evolução técnica.

**Projeto 03 — Calculadora Multiversal**

---

Desenvolvido com Python.

#Python #Semanapy #Programação #CiênciaDaComputação
