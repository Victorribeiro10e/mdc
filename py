calculadora de mdc.python
 print ("Calculadora de MDC (Máximo Divisor Comum)")
def mdc(a, b):
    while b:
        a, b = b, a % b
    return a
 def main():
    num1 = int(input("Digite o primeiro número: "))
    num2 = int(input("Digite o segundo número: "))
    resultado = mdc(num1, num2)
    print(f"O MDC de {num1} e {num2} é {resultado}")
    if __name__ == "__main__":
        main()
        
