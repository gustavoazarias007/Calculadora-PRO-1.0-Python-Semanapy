import math
import statistics
from fractions import Fraction


def ler_numero(mensagem):
    """Função auxiliar para garantir que o usuário digite um número válido."""
    while True:
        try:
            return float(input(mensagem).replace(",", "."))
        except ValueError:
            print("Erro: Por favor, digite um número válido.")


# ==========================================
# 1. OPERAÇÕES BÁSICAS
# ==========================================
def menu_basicas():
    print("\n--- Operações Básicas ---")
    print("1. Adição (+)")
    print("2. Subtração (-)")
    print("3. Multiplicação (*)")
    print("4. Divisão (/)")

    op = input("Escolha a operação: ")
    a = ler_numero("Digite o primeiro número: ")
    b = ler_numero("Digite o segundo número: ")

    if op == "1":
        print(f"Resultado: {a} + {b} = {a + b}")
    elif op == "2":
        print(f"Resultado: {a} - {b} = {a - b}")
    elif op == "3":
        print(f"Resultado: {a} * {b} = {a * b}")
    elif op == "4":
        if b == 0:
            print("Erro: Não é possível dividir por zero!")
        else:
            print(f"Resultado: {a} / {b} = {a / b:.4f}")
    else:
        print("Opção inválida.")


# ==========================================
# 2. OPERAÇÕES INTERMEDIÁRIAS E FRAÇÕES
# ==========================================
def menu_intermediarias():
    print("\n--- Operações Intermediárias e Frações ---")
    print("1. Potenciação (a^b)")
    print("2. Raiz Quadrada")
    print("3. Porcentagem (X% de Y)")
    print("4. Calculadora de Frações")

    op = input("Escolha a operação: ")

    if op == "1":
        base = ler_numero("Base: ")
        exp = ler_numero("Expoente: ")
        print(f"Resultado: {base}^{exp} = {base ** exp}")

    elif op == "2":
        num = ler_numero("Digite o número: ")
        if num < 0:
            print("Erro: Não existe raiz real de número negativo.")
        else:
            print(f"Raiz quadrada de {num} = {math.sqrt(num):.4f}")

    elif op == "3":
        porc = ler_numero("Porcentagem (%): ")
        total = ler_numero("Valor total: ")
        res = (porc / 100) * total
        print(f"Resultado: {porc}% de {total} = {res:.2f}")

    elif op == "4":
        try:
            f1 = Fraction(input("Digite a 1ª fração (ex: 1/2): ").strip())
            f2 = Fraction(input("Digite a 2ª fração (ex: 3/4): ").strip())
            sinal = input("Operação (+, -, *, /): ").strip()

            if sinal == "+":
                print(f"Resultado: {f1 + f2} (ou {float(f1 + f2):.4f})")
            elif sinal == "-":
                print(f"Resultado: {f1 - f2} (ou {float(f1 - f2):.4f})")
            elif sinal == "*":
                print(f"Resultado: {f1 * f2} (ou {float(f1 * f2):.4f})")
            elif sinal == "/":
                if f2 == 0:
                    print("Erro: Divisão por zero!")
                else:
                    print(f"Resultado: {f1 / f2} (ou {float(f1 / f2):.4f})")
            else:
                print("Operador inválido.")
        except (ValueError, ZeroDivisionError):
            print("Erro: Fração inválida! Use o formato numerador/denominador (ex: 2/3).")
    else:
        print("Opção inválida.")


# ==========================================
# 3. ÁLGEBRA E FUNÇÕES
# ==========================================
def menu_algebra():
    print("\n--- Álgebra e Funções ---")
    print("1. Equação de 1º Grau (ax + b = 0)")
    print("2. Equação de 2º Grau / Bhaskara (ax² + bx + c = 0)")
    print("3. Calcular f(x) em Função Quadrática")

    op = input("Escolha a operação: ")

    if op == "1":
        a = ler_numero("Digite o valor de a: ")
        b = ler_numero("Digite o valor de b: ")
        if a == 0:
            print("Não é uma equação do 1º grau (a não pode ser 0).")
        else:
            x = -b / a
            print(f"Raiz da equação: x = {x:.4f}")

    elif op == "2":
        a = ler_numero("Digite o valor de a: ")
        b = ler_numero("Digite o valor de b: ")
        c = ler_numero("Digite o valor de c: ")

        if a == 0:
            print("Erro: 'a' deve ser diferente de zero para ser equação do 2º grau.")
            return

        delta = (b ** 2) - (4 * a * c)
        print(f"Delta = {delta}")

        if delta < 0:
            print("A equação não possui raízes reais.")
        elif delta == 0:
            x = -b / (2 * a)
            print(f"Possui uma raiz real: x = {x:.4f}")
        else:
            x1 = (-b + math.sqrt(delta)) / (2 * a)
            x2 = (-b - math.sqrt(delta)) / (2 * a)
            print(f"Raízes reais: x1 = {x1:.4f} | x2 = {x2:.4f}")

    elif op == "3":
        print("Para f(x) = ax² + bx + c:")
        a = ler_numero("Digite a: ")
        b = ler_numero("Digite b: ")
        c = ler_numero("Digite c: ")
        x = ler_numero("Digite o valor de x: ")
        fx = a * (x ** 2) + b * x + c
        print(f"f({x}) = {fx}")
    else:
        print("Opção inválida.")


# ==========================================
# 4. GEOMETRIA E MEDIDAS
# ==========================================
def menu_geometria():
    print("\n--- Geometria e Medidas ---")
    print("1. Área do Retângulo / Quadrado")
    print("2. Área do Triângulo")
    print("3. Área e Circunferência do Círculo")
    print("4. Volume do Cubo")
    print("5. Volume do Cilindro")
    print("6. Conversor de Medidas (Metros / Temperatura)")

    op = input("Escolha a operação: ")

    if op == "1":
        base = ler_numero("Base: ")
        altura = ler_numero("Altura: ")
        print(f"Área = {base * altura:.2f}")

    elif op == "2":
        base = ler_numero("Base: ")
        altura = ler_numero("Altura: ")
        print(f"Área = {(base * altura) / 2:.2f}")

    elif op == "3":
        raio = ler_numero("Raio do círculo: ")
        area = math.pi * (raio ** 2)
        circ = 2 * math.pi * raio
        print(f"Área = {area:.2f} | Circunferência = {circ:.2f}")

    elif op == "4":
        lado = ler_numero("Lado do cubo: ")
        print(f"Volume = {lado ** 3:.2f}")

    elif op == "5":
        raio = ler_numero("Raio da base: ")
        altura = ler_numero("Altura: ")
        vol = math.pi * (raio ** 2) * altura
        print(f"Volume = {vol:.2f}")

    elif op == "6":
        print("a) Metros para Centímetros e Quilômetros")
        print("b) Celsius para Fahrenheit e Kelvin")
        sub = input("Escolha (a/b): ").lower()
        if sub == "a":
            m = ler_numero("Valor em metros: ")
            print(f"{m} m = {m * 100:.2f} cm | {m / 1000:.4f} km")
        elif sub == "b":
            c = ler_numero("Temperatura em °C: ")
            f = (c * 9 / 5) + 32
            k = c + 273.15
            print(f"{c}°C = {f:.2f}°F | {k:.2f} K")
        else:
            print("Opção inválida.")
    else:
        print("Opção inválida.")


# ==========================================
# 5. ESTATÍSTICA E PROBABILIDADE
# ==========================================
def menu_estatistica():
    print("\n--- Estatística e Probabilidade ---")
    print("1. Média, Mediana e Moda de uma lista")
    print("2. Probabilidade Simples")

    op = input("Escolha a operação: ")

    if op == "1":
        entrada = input("Digite os números separados por espaço (ex: 10 20 20 30): ")
        try:
            dados = [float(x.replace(",", ".")) for x in entrada.split()]
            if not dados:
                print("Lista vazia!")
                return
            media = statistics.mean(dados)
            mediana = statistics.median(dados)
            modas = statistics.multimode(dados)

            print(f"Média: {media:.2f}")
            print(f"Mediana: {mediana:.2f}")
            print(f"Moda(s): {modas}")
        except ValueError:
            print("Erro: Certifique-se de digitar apenas números separados por espaço.")

    elif op == "2":
        fav = ler_numero("Número de casos favoráveis: ")
        total = ler_numero("Número de casos possíveis (espaço amostral): ")

        if total <= 0 or fav < 0 or fav > total:
            print("Erro: Valores inválidos para probabilidade.")
        else:
            prob = fav / total
            print(f"Probabilidade: {prob:.4f} ({prob * 100:.2f}%)")
    else:
        print("Opção inválida.")


# ==========================================
# PROGRAMA PRINCIPAL (LOOP DO MENU)
# ==========================================
def iniciar_calculadora():
    while True:
        print("\n" + "=" * 42)
        print("     CALCULADORA MULTIVERSAL PYTHON")
        print("=" * 42)
        print("1. Operações Básicas")
        print("2. Operações Intermediárias e Frações")
        print("3. Álgebra e Funções")
        print("4. Geometria e Medidas")
        print("5. Estatística e Probabilidade")
        print("0. Sair")
        print("=" * 42)

        escolha = input("Escolha uma dimensão matemática: ")

        if escolha == "1":
            menu_basicas()
        elif escolha == "2":
            menu_intermediarias()
        elif escolha == "3":
            menu_algebra()
        elif escolha == "4":
            menu_geometria()
        elif escolha == "5":
            menu_estatistica()
        elif escolha == "0":
            print("Encerrando a Calculadora Multiversal. Até mais!")
            break
        else:
            print("Opção inválida! Tente novamente.")


# Ponto de entrada padrão em Python
if __name__ == "__main__":
    iniciar_calculadora()