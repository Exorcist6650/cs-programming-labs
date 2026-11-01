def main():
    n = int(input())

    if n < 0:
        raise ValueError('Ошибка')

    digits_count = 0
    digits_sum = 0

    while (n % 10 != n):
        digits_count += 1
        digits_sum += n % 10 
        n //= 10

    digits_count += 1
    digits_sum += n

    print(f'''Цифр: {digits_count}
Сумма цифр: {digits_sum}''')
    

if __name__ == "__main__":
    main()