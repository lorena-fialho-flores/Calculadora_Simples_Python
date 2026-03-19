num1 = 0
num2 = 0
result = 0
op = ''

while True:
    print("\n--- Nova Operação ---")
    num1 = float(input('Digite o primeiro número: '))
    op = input('Digite a operação (+, -, *, /) ou "s" para sair: ')

    if op.lower() == 's':
        print("Encerrando a calculadora...")
        break

    num2 = float(input('Digite o segundo número: '))

    # O bloco abaixo deve estar TODO dentro do while
    if op == '+':
        result = num1 + num2
    elif op == '-':
        result = num1 - num2
    elif op == '*':
        result = num1 * num2
    elif op == '/':
        if num2 != 0:
            result = num1 / num2
        else:
            print("Erro: Divisão por zero não é permitida!")
            continue 
    else:
        print('Operação não reconhecida!')
        continue # Pula o print do resultado e volta pro início

    # Este print precisa estar DENTRO do while para aparecer a cada conta
    print('{} {} {} = {}'.format(num1, op, num2, result))

