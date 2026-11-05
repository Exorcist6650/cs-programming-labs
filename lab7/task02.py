def main():
    user_input = list(map(int, input().split()))
    
    squares = [value ** 2 for value in user_input 
               if value % 2 != 0 and value > 0]

    print(f'Квадраты: {squares}')

if __name__ == "__main__":
    main()