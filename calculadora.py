# Aqui vamos fazer uma calculadora

print('==== calculadora ====')

n1 = float(input( ' digite um numero: '))
n2 = float (input( ' digite outro:' ))

print('escolha as operaçoes abaixo:')
print('1 - adiçao {+}')
print('2 - subtraçao {-}')
print('3 - multiplicaçao {*}')
print('4 - divisao {/}')
op = int(input(' digite o mumero da equaçao'))
if op == 1:
    print(f'o resultado é: {n1 + n2}')
elif op == 2:
    print(f' o resultado é: {n1 - n2}')
elif op == 3:
    print(f' o resultado é {n1 * n2}')
elif op == 4:
    print (f' o resultado é {n1 / n2}')