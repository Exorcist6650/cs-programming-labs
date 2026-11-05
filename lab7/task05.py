def main():
    rows, columns = map(int, input().split())

    table = [(list(map(int, input().split())))[:columns] 
             for _ in range(rows)]

    row_start, row_end, column_start, column_end = \
        map(int, input().split())

    searched_value = int(input())

    # List of tuple with i j founded values
    found_indices = [(i, j) 
             for i in range(row_start, row_end + 1) 
             for j in range(column_start, column_end) 
             if table[i][j] == searched_value]

    # Checking is empty 
    if bool(found_indices):
        for i, j in found_indices:
            print(i, j)
    else:
        print('Не найдено')

if __name__ == "__main__":
    main()