def main():
    a = int(input())
    b = int(input())

    if (a <= 0 or b <= 0):
        raise ValueError('Ошибка')

    while b != 0:
        a, b = b, a % b

    print(f"НОД: {a}")

if __name__ == "__main__":
    main()