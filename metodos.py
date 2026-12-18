class Calculadora:
    """Calculadora com operações aritméticas básicas."""

    def somar(self, a, b):
        return a + b

    def subtrair(self, a, b):
        return a - b

    def multiplicar(self, a, b):
        return a * b

    def dividir(self, a, b):
        if b == 0:
            raise ValueError("Não é possível dividir por zero")
        return a / b

    def potencia(self, base, expoente):
        return base**expoente

    def raiz_quadrada(self, numero):
        if numero < 0:
            raise ValueError("Não existe raiz quadrada real de número negativo")
        return numero**0.5
