def is_valid_command(command: str) -> bool:
    return command in ("0", "1", "2", "exit")


def can_burn(power: int, fuel: int) -> bool:
    return fuel - power >= 0


def simulate_step(
    height: int, speed: int, fuel: int, 
    power: int, gravity: int, thrust_step: int
) -> tuple[:int]:

    # Calculate
    height = max(0, height - speed)
    speed = max(0, speed + gravity - thrust_step * power)
    fuel -= power

    # Tuple of values
    return (height, speed, fuel)


def get_status(height: int, speed: int, safe_speed: int = 2) -> str:
    if height > 0:
        return "В полете"
    elif height == 0 and speed <= safe_speed:
        return "Посадка успешна"
    elif height == 0 and speed > safe_speed:
        return "Авария"
    else:
        raise ValueError("Height must be not negative")


def format_state(height: int, speed: int, fuel: int) -> str:
    return f"Высота: {height} | Скорость: {speed} | Топливо: {fuel}"


def main():
    # Set local variables (3)
    height = 30
    speed = 2
    fuel = 12
    gravity = 3
    thrust_step = 2

    # Start state
    print(format_state(height, speed, fuel))

    # Main loop
    while True:
        # Current power
        power = 0

        # User input
        command = input().lower()

        # Validate command
        if not is_valid_command(command):
            print("Ошибка команды")
            continue

        # Input parsing
        match command:
            case "0":
                pass
            case "1":
                power = 1
            case "2":
                power = 2
            case "exit":
                print("Полет прерван")
                break

        # Check fuel
        if not can_burn(power, fuel):
            print("Недостаточно топлива")
            continue

        # Calculate params
        height, speed, fuel = simulate_step(
            height, speed, fuel, power, gravity, thrust_step
        )

        # Displaying state
        print(format_state(height, speed, fuel))

        # End game
        if height == 0:
            print(get_status(height, speed))
            break


if __name__ == "__main__":
    main()
