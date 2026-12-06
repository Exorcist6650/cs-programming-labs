import math
from collections.abc import Iterable


def validate_volume(
        volume_value :float, 
        exception_text :str) -> float:
    '''Validates volume level in range.

    Raises:
        ValueError: if volume is not in range.
    '''
    volume = volume_value
    if not(0 <= volume <= 120):
        raise ValueError(exception_text)
    
    return volume

def analyze(
        volumes :Iterable[float], 
        threshold :float) -> tuple[float | int | None]:
    '''Analyze volume leves.
    
    Returns:
        Tuple of analyze values.
    '''
    # States
    min_volume_level :float = volumes[0]
    max_volume_level :float = volumes[0]

    total_q :float = 0.0
    loud_volumes_amount :int = 0
    first_loud_volume :int | None = None
    last_loud_volume :int | None = None
    
    longest_loud_volume_start :int | None = None
    longest_loud_volume_end :int | None = None
    longest_loud_volume_length :int | None = 0
    longest_loud_volume_eq :float | None = 0.0

    # Longest loud volume helpers
    current_fragment_start :int | None = None
    current_fragment_length :int | None = 0
    current_fragment_eq :float = 0.0

    # Analyzing 
    for i, volume in enumerate(volumes):

        # Add q to total q level
        q = 10 ** (volume / 10)
        total_q += q

        # Looking for max and min levels
        min_volume_level = min(min_volume_level, volume)
        max_volume_level = max(max_volume_level, volume)

        # Analyze for loud volume
        if volume >= threshold:

            # Increase loud volumes amount
            loud_volumes_amount += 1

            # If this loud volume is first
            if first_loud_volume is None:
                first_loud_volume = i

            # Set this loud volume as last 
            last_loud_volume = i

            # Start for a new loud volume fragment 
            if current_fragment_length == 0:
                current_fragment_start = i
                current_fragment_eq = 0.0

            # Increase helpers values 
            current_fragment_length += 1
            current_fragment_eq += q

            # If current loud volume fragment is longer than previous
            if current_fragment_length > longest_loud_volume_length:
                longest_loud_volume_length = current_fragment_length
                longest_loud_volume_start = current_fragment_start
                longest_loud_volume_end = i
                longest_loud_volume_eq = current_fragment_eq
        else:

            # Reset values to next loud fragment
            current_fragment_length = 0
            current_fragment_eq = 0.0

    # eq for whole record
    record_eq = 10 * math.log10(total_q / len(volumes))

    # Loud volume eq only if record has loud volumes
    fragment_eq = \
        10 * math.log10(
            longest_loud_volume_eq / longest_loud_volume_length) \
        if loud_volumes_amount != 0 \
        else None

    # Return 
    return (
        min_volume_level, 
        max_volume_level, 
        record_eq, 
        loud_volumes_amount,
        first_loud_volume, 
        last_loud_volume, 
        longest_loud_volume_start, 
        longest_loud_volume_end, 
        fragment_eq
    )


def main() -> None:
    # Exception text
    value_error_text = 'Not valid data'

    # Input
    volume_threshold = float(input())
    volume_levels_line = input()

    # Check empty line | exit program
    if not volume_levels_line.strip():
        print("Нет записи")
        return

    # Parse volume levels
    volume_levels = [validate_volume(
        float(volume_level), value_error_text) 
        for volume_level in volume_levels_line.split()]
    
    record_result = analyze(volume_levels, volume_threshold)

    # Parse data
    (min_volume_level, 
     max_volume_level, 
     record_eq, 
     loud_volumes_amount,
     first_loud_volume, 
     last_loud_volume, 
     longest_loud_fragment_start, 
     longest_loud_fragment_end, 
     longest_loud_fragment_eq) = record_result

    
    # First part of output
    standard_output_part = (
        f'Уровень: от {min_volume_level:.1f} до {max_volume_level:.1f} дБ\n'
        f'Эквивалентный уровень записи: {record_eq:.1f} дБ\n'
        f'Громких секунд: {loud_volumes_amount}\n')


    # Second part of output
    optional_output_part = ''
    match loud_volumes_amount:
        case 0:
            optional_output_part = (
                'Первая громкая секунда: нет\n'
                'Последняя громкая секунда: нет\n'
                'Самый длинный фрагмент: нет\n'
                'Эквивалентный уровень фрагмента: нет\n')
        case _:
            optional_output_part = (
                f'Первая громкая секунда: {first_loud_volume}\n'
                f'Последняя громкая секунда: {last_loud_volume}\n'
                'Самый длинный фрагмент: ' 
                f'{longest_loud_fragment_start}-{longest_loud_fragment_end}\n'
                f'Эквивалентный уровень фрагмента: {longest_loud_fragment_eq:.1f} дБ')

    # Merging strings 
    print(standard_output_part + optional_output_part)


if __name__ == "__main__":
    main()
