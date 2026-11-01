def main():
    n = int(input())

    if n < 2: 
        raise ValueError('Ошибка')

    d = 2
    factors = []

    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1

    if n > 1:
        factors.append(n)

    print(*factors)

if __name__ == "__main__":
    main()