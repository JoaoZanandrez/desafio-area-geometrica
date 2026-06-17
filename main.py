import math

def calcular_area():
    historico = []

    while True:
        print('===CALCULADORA GEOMÉTRICA===')
        print('1. Quadadro\n2. Retângulo\n3. Triângulo\n4. Círculo\n5. Ver histórico e Sair')
        opcao = input('Escolha um forma (1-5): ')

        if opcao == '5':
            print('\nHistorico de cálculos:', historico)
            break

        try:
            if opcao == '1':
                lado = float(input('Lado do quadrado: '))
                area = lado ** 2
                nome = 'Quadrado'
            elif opcao == '2':
                base = float(input('Base: '))
                altura = float(input('Altura: '))
                area = base * altura
                nome = 'Retângulo'
            elif opcao == '3':
                base = float(input('Base: '))
                altura = float(input('Altura: '))
                area = (base * altura) / 2
                nome = 'Triângulo'
            elif opcao == '4':
                raio = float(input('Raio: '))
                area = math.pi * (raio ** 2)
                nome = 'Círculo'
            else:
                print('Opção Invalida, Digite número entre 1 e 5')
                continue

            resultado = round(area, 2)
            historico.append({'forma': nome, 'area': resultado})
            print(f'A Área do {nome} é: {resultado}')

        except ValueError:
            print('ERRO: Por Favor, digite apenas números.')

if __name__ == '__main__':
    calcular_area()
