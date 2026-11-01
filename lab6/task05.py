def main():
    n = int(input())

    if not(1 <= n <= 10):
        raise ValueError('Ошибка')

    for i in range(n):
        row = []
        for j in range(n):
            if i > j:
                row.append(i - j)
            else:
                row.append(j - i)
        print(*row)

if __name__ == "__main__":
    main()