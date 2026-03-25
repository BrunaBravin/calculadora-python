def ler_numero(mensagem):
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print('Digite um número válido!')


def ler_operacao():
    operacoes = ['+', '-', '*', '/']
    while True:
        op = input('Digite a operação (+, -, *, /): ')
        if op in operacoes:
            return op
        print('Operação inválida!')