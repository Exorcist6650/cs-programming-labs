def main():
    remainings = list(map(int, input().split()))

    normalized_remainings = \
        [max(value, 0) for value in remainings]
    
    print(f'''Исходные остатки: {remainings}
Исправленные остатки: {normalized_remainings}''')
        
if __name__ == "__main__":
    main()