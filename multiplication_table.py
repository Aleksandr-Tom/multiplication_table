numbers = list(range(1, 10))
print('='*10)
for num1 in numbers:
    for num2 in numbers:
        print(f'{num1} x {num2} = {num1*num2}')
    print('='*10)
