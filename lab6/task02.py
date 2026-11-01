def main():
    a = abs(int(input()))

    is_prime = True  
    for i in range(2, int(a ** 0.5) + 1):
        if a % i == 0:
            is_prime = False
            break

    print("Простое" if is_prime else "Не простое")
    
if __name__ == "__main__":
    main()