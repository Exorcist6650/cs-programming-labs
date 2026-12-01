import math


def analyze(levels, threshold):
    # Initial states
    min_level = levels[0]
    max_level = levels[0]

    total_q = 0.0
    loud_count = 0
    first_loud = None
    last_loud = None

    current_start = None
    current_length = 0
    current_q = 0.0

    best_start = None
    best_end = None
    best_length = 0
    best_q = 0.0

    # Calculating 
    
    for i, level in enumerate(levels):
        q = 10 ** (level / 10)
        total_q += q

        min_level = min(min_level, level)
        max_level = max(max_level, level)

        if level >= threshold:
            loud_count += 1

            # First loud if is none
            if first_loud is None:
                first_loud = i

            # Last loud
            last_loud = i

            if current_length == 0:
                current_start = i
                current_q = 0.0

            current_length += 1
            current_q += q

            if current_length > best_length:
                best_length = current_length
                best_start = current_start
                best_end = i
                best_q = current_q
        else:
            current_length = 0
            current_q = 0.0

    record_eq = 10 * math.log10(total_q / len(levels))

    # Return no loud
    if loud_count == 0:
        return (
            min_level, max_level, record_eq, loud_count,
            None, None, None, None, None
        )

    fragment_eq = 10 * math.log10(best_q / best_length)

    # Return standard
    return (
        min_level, max_level, record_eq, loud_count,
        first_loud, last_loud, best_start, best_end, fragment_eq
    )


def main():
    # Input
    threshold = float(input())
    line = input()

    # Check empty
    if not line.strip():
        print("Нет записи")
        return

    # Calculate data
    levels = list(map(float, line.split()))
    result = analyze(levels, threshold)

    # Parse data
    min_level, max_level, record_eq, loud_count = result[:4]
    first_loud, last_loud, fragment_start, fragment_end, fragment_eq = result[4:]

    # Output
    print(f"Уровень: от {min_level:.1f} до {max_level:.1f} дБ")
    print(f"Эквивалентный уровень записи: {record_eq:.1f} дБ")
    print(f"Громких секунд: {loud_count}")

    if loud_count == 0:
        print("Первая громкая секунда: нет")
        print("Последняя громкая секунда: нет")
        print("Самый длинный фрагмент: нет")
        print("Эквивалентный уровень фрагмента: нет")
    else:
        print(f"Первая громкая секунда: {first_loud}")
        print(f"Последняя громкая секунда: {last_loud}")
        print(f"Самый длинный фрагмент: {fragment_start}-{fragment_end}")
        print(f"Эквивалентный уровень фрагмента: {fragment_eq:.1f} дБ")


if __name__ == "__main__":
    main()
