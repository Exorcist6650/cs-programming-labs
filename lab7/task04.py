def main():
    rows, columns = map(int, input().split())
    
    table = [(list(map(int, input().split())))[:columns] 
             for _ in range(rows)]

    rows_sum = [sum(row) for row in table]
    columns_sum = \
        [sum(table[i][j] for i in range(rows)) for j in range(columns)]

    print(f'Суммы строк: {rows_sum}')
    print(f'Суммы столбцов: {columns_sum}')

if __name__ == "__main__":
    main()