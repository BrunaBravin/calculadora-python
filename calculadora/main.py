from calculadora import somar, subtrair, multiplicar, dividir
from utils import ler_numero, ler_operacao


def mostrar_menu():
    print('\n' + '=' * 30)
    print('CALCULADORA')
    print('=' * 30)


def executar():
    while True:
        mostrar_menu()

        n1 = ler_numero('Digite o primeiro número: ')
        n2 = ler_numero('Digite o segundo número: ')
        op = ler_operacao()

        try:
            match op:
                case '+':
                    resultado = somar(n1, n2)
                case '-':
                    resultado = subtrair(n1, n2)
                case '*':
                    resultado = multiplicar(n1, n2)
                case '/':
                    resultado = dividir(n1, n2)

            print(f'Resultado: {resultado}')

        except ZeroDivisionError as e:
            print(f'{e}')

        sair = input('Deseja continuar? (s/n): ').lower()
        if sair != 's':
            print('Encerrando...')
            break


if __name__ == '__main__':
    executar()