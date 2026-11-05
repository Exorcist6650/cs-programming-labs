def main():
    user_input = list(map(int, input().split()))

    searched_value = int(input())

    indices = [index for index, value in enumerate(user_input) 
               if value == searched_value]
    
    print(f'Индексы: {indices}')
    
if __name__ == "__main__":
    main()