import json
from pathlib import Path
from typing import Any, Literal, TextIO, cast


class Tools:
    '''Static class for formating, convertions data.'''
    @staticmethod
    def meters_to_mm(value_meters: float) -> int:
        '''Conver meters value to mm value.'''
        return round(value_meters * 1000)

    
    @staticmethod
    def format_marks(
        segments_marks :list[int | Literal['?'] | None ], 
        accept_value :int, 
        skipped_value :int) -> str:
        '''Format values to output string.
        
        Args:
            segments_marks: List of water level marks for current segment.
            accept_value: Value of accept marks.
            skipped_value: Value of skipped data.

        Returns:
            Formated text.
        '''
        # Marks to string
        formated_marks = ' '.join('?' if value is None else str(value) 
                                for value in segments_marks)

        # Return formated text
        return (
            f'Показания, мм: {formated_marks}\n' +
            f'Принято показаний: {accept_value}\n' +
            f'Пропущено строк: {skipped_value}'
        )
    

class FileManager:
    '''Static class to read, write files.'''
    @staticmethod
    def read_json(filepath :Path) -> Any:
        '''Open JSON file and read as object.'''
        with open(filepath, encoding='utf-8') as file:
            # Read JSON as object
            return json.load(file)


    @staticmethod
    def write_json(filepath :Path, object :Any) -> None:
        '''Open JSON and write object.'''
        with open(filepath, 'w', encoding='utf-8') as file:
            # Write to JSON
            json.dump(object, file, ensure_ascii= False, indent = 1)


    @staticmethod
    def read_file(filepath :Path) -> TextIO:
        '''Open file stream'''
        return open(filepath, encoding='utf-8')


class DataManager:
    '''Static class to read, write data to classes.'''
    @staticmethod
    def read_configuration(congig_file_path :Path) -> dict[str, int]:
        '''Read configuration from JSON to dictionary.
        
        Raises:
            ValueError if values is out of limits.
        '''
        # Read JSON
        configuration :dict[str, int] = FileManager.read_json(congig_file_path)

        # Configuration limits
        configuration_limits = {
            'frames': (2, 24),
            'step_hours': (1, 12),
            'tolerance_mm': (0, 100)
        }

        # Validate config states
        for state, (minimum_value, maximum_value) in \
            configuration_limits.items():
            # Value must be in dictionary
            state_value = cast(int, configuration.get(state))
            
            # Check type and limits
            if not(minimum_value <= state_value <= maximum_value):
                raise ValueError('Configuration state is out of limits.')

        # Return dictionary
        return configuration


    @staticmethod
    def read_marks(filepath :Path) -> dict[int, list[int | None]]:
        '''Read marks from file to dictionary.

        Returns:
            Dictionary with frame number as key and list of water_levels as value. 
                Water level may be None.

        Raises:
            TypeError if mark is not two values line.
        '''
        # Dictionary with marks values 
        marks :dict[int, list[int | None]] = {}

        # Open file stream
        with FileManager.read_file(filepath) as marks_file:
            for mark in marks_file:
                # Formating data
                line_parts = mark.split()

                if len(line_parts) != 2:
                    raise TypeError('Not 2 values mark')
                
                # Key and value
                frame_number = int(line_parts[0])
                water_level : int | None = \
                    None if line_parts[1] == '?' else int(line_parts[1])

                # Add to tuple of marks key
                marks.setdefault(frame_number, []).append(water_level)

        # Return dictionary
        return marks


    @staticmethod
    def read_tides(filepath :Path) -> list[dict[str, str]]:
        '''Read tides from JSON to list of dictionaries'''
        # Read JSON
        json_object :dict[str, dict[str, str] | list[dict[str, str]]] = \
              FileManager.read_json(filepath)

        # Data from archieve 
        tides = cast(list[dict[str, str]], json_object.get('data'))

        # Return dictionary
        return tides


class CalculateManager:
    '''Static class to compute data.'''
    @staticmethod
    def get_marks(
        input_marks :dict[int, list[int | None]],
        frames_count : int,
    ) -> list[int | Literal['?'] | None ]:
        '''Convert input marks to list of marks segment values.
        
        Args:
            input_marks: JSON object with marks.
            frames_amount: Count of frames in segment.

        Returns: 
            List of segment marks.
        '''
        # List of marks
        marks :list[int | Literal['?'] | None ] = []
    
        # Parse input marks to list
        for frame_number in range(1, frames_count + 1):
            # Read from input dictionary
            water_levels = input_marks.get(frame_number)
            
            result_water_level :int | Literal['?'] | None = 0 
    
            # Choose value
            if water_levels is None: 
                result_water_level = None 
    
            elif isinstance(water_levels[0], int):
                result_water_level = water_levels[0]
    
            else:
                result_water_level = '?'
    
            # Add to marks
            marks.append(result_water_level)

        # Result list 
        return marks


    @staticmethod
    def get_marks_values(
        marks :list[int | Literal['?'] | None ]
    ) -> tuple[int, int]:
        '''Count accept and skipped marks.'''
        # Counters
        accept_value, skipped_value = 0, 0

        for mark in marks:
            if mark is not None: 
                accept_value += 1
            else:
                skipped_value += 1

        # Return tuple
        return (accept_value, skipped_value)
        

    @staticmethod
    def find_tides_marks_matches(
            tides: list[dict[str, str]],
            segment_marks :list[int | Literal['?'] | None], 
            step_hours :int, 
            tolerance_mm :int
        ) -> list[dict[str, str | list[int]]]:
        '''Find mathes beetween tides and marks by tolerance_mm.
        
        Args:
            tides: List of station states for every hour.
            segments_marks: List of water level marks for current segment.
            step_hours: Time distance between mark frames.
            tolerance_mm: Limit of difference between tides water_level 
                and marks water_level.

        Returns:
            List of station states[t, v] that mathes with segment marks. 
        '''
        # Search values
        matches_frames :list[dict[str, str | list[int]]] = []

        # Offset to tide slices
        last_hour_offset = len(segment_marks) * step_hours
        last_first_hour_offset = (len(segment_marks) - 1) * step_hours
        
        # Choose every hour as first
        for first_hour_index in range(len(tides) - last_first_hour_offset):
            # Last hour index with step
            last_hour_index = first_hour_index + last_hour_offset

            # Segment tides list
            segment_tides = [
                hour_tide_data for hour_tide_data in tides[
                    first_hour_index:last_hour_index:step_hours]]

            # Flag for frames matches
            is_frames_match = True 

            # Compare tides and marks
            for i in range(len(segment_tides)):

                archieve_water_level = Tools.meters_to_mm(float(segment_tides[i]['v']))
                marks_water_level = segment_marks[i]

                # If marks water level is None or '?'
                if marks_water_level is None or marks_water_level == '?':
                    continue

                # Check tolerance_mm
                if not(abs(marks_water_level - archieve_water_level) 
                    <= tolerance_mm):
                    # Not match
                    is_frames_match = False
                    break

            # Checking for match
            if is_frames_match:
                # Start time
                start_frame = segment_tides[0]['t']

                # List with segment water levels in mm
                formated_segment_tides = [ 
                    Tools.meters_to_mm(float(frame['v'])) 
                    for frame in segment_tides
                ]

                # Append matches
                matches_frames.append({'start': start_frame, 
                                    'levels_mm': formated_segment_tides})

        return matches_frames


def main() -> None:
    # Directory paths
    LAB12_DIRECTORY = 'lab12'

    RESOURSES_DIRECTORY = Path(LAB12_DIRECTORY, 'resourses')
    RESULTS_DIRECTORY = Path(LAB12_DIRECTORY,'results')

    # File paths
    CONFIG_FILE_PATH = Path(RESOURSES_DIRECTORY, 'film.json')
    MARKS_FILE_PATH = Path(RESOURSES_DIRECTORY, 'marks.txt')
    TIDES_FILE_PATH = Path(RESOURSES_DIRECTORY, 'tides.json')
    MATCHES_FILE_PATH = Path(RESULTS_DIRECTORY, 'matches.json')

    # Read configuration
    configuration = DataManager.read_configuration(CONFIG_FILE_PATH)

    # Read marks data
    input_marks = DataManager.read_marks(MARKS_FILE_PATH)

    # Get marks in time order
    marks = CalculateManager.get_marks(
        input_marks,
        configuration['frames'],
    )

    # Calculate values to marks
    accept_value, skipped_value = CalculateManager.get_marks_values(marks)

    # Info text
    marks_output = Tools.format_marks(
        marks, 
        accept_value, 
        skipped_value
    )
    
    # Output info
    print(marks_output)

    # Read NOAA
    tides = DataManager.read_tides(TIDES_FILE_PATH)

    # Find matches
    tides_marks_matches = CalculateManager.find_tides_marks_matches(
        tides,
        marks, 
        configuration['step_hours'],
        configuration['tolerance_mm']
    )

    # Write matches to file
    FileManager.write_json(MATCHES_FILE_PATH, tides_marks_matches)


if __name__ == "__main__":
    main()