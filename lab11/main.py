from pathlib import Path
from typing import Final, Literal, TextIO

# Type annotations
ImageSymbol = Literal['.', '+', '#', '?']
SignalsDictionary = dict[tuple[int, int], set[tuple[str, str]]]


class FileReader:
    '''Class to stream data from file'''
    def __init__(self, path :Path):
        self._path = path

    def open_stream(self) -> TextIO:
        '''Open stream to file.
        
        Returns:
            Text stream from file.
        '''
        return open(self._path)


class DataValidator:
    '''Static class validates data.'''

    @staticmethod
    def validate_configuration(
            image_height :int, 
            image_width :int, 
            signals_amount :int) -> None:
        '''Validate group of configuration values.

        Args:
            image_height: Max height of image.
            image_width: Max width of image.
            signals_amount: Amount of stations signals.

        Raises: 
            ValueError: case values out of range.
        '''
        # Validate picture sizes
        for image_side_lenght in (image_height, image_width):
            if not(1 <= image_side_lenght <= 50):
                raise ValueError("Image size is out of available range")

        # Validate signals amount
        if not(0 <= signals_amount <= 10_000):
            raise ValueError("Signals amount is out of available range")


    @staticmethod
    def validate_data(
            image_row :int,
            image_column :int,
            image_height :int,
            image_width :int,
            station_name :str,
            image_symbol :ImageSymbol) -> None:
        '''Validate group of values.
        Args:
            image_row: Vertical offset on the image.
            image_column: Horizontal offset on the image.
            image_height: Height of image.
            image_width: Width of image.
            station_name: Name of station.
            image_symbol: Symbol of image.

        Raises:
            ValueError: case values is unavailable.
        '''
        # Validate row and column
        for position_offset, image_side_length in zip(
            (image_row, image_column), 
            (image_height, image_width)):

            if not(0 <= position_offset < image_side_length):
                raise ValueError('Position offset is out of image size')

        # Validate every letter in name
        if not(all(letter in 'abcdefghijklmnopqrstuvwxyz' 
                for letter in station_name)):
            raise ValueError('Station name has unsupported characters')

        # Validate image symbol 
        if not(image_symbol in ('.', '+', '#')):
            raise ValueError('Image symbol is unsupported')


class ImageMatrix:
    '''Class with matrix to store image'''
    def __init__(self, matrix_height :int, matrix_width :int):
        # Matrix
        self._matrix :list[list[ImageSymbol]] = [
            [None for _ in range(matrix_width)] 
            for _ in range(matrix_height)]

        # Sizes private fields
        self._matrix_height :int = matrix_height
        self._matrix_width :int = matrix_width


    def __getitem__(self, row :int) -> list[ImageSymbol]:
        '''Overloading index operator.
        Args:
            row: Matrix row.
        
        Returns:
            list of image matrix by row number.
        '''
        return self._matrix[row]


    def display_image(self) -> None:
        '''Display the matrix of image symbols to console.'''
        # Displaying
        for image_row in range(self._matrix_height):
            for image_column in range(self._matrix_width):
                print(self._matrix[image_row][image_column], end='')
            # New row
            print() 


class SignalHandler:
    '''Signals handler.'''
    @staticmethod
    def vote_image_symbol(station_votes :set[tuple[str, ImageSymbol]]
                        ) -> ImageSymbol:
        '''Votes the symbol by stations signals.

        Args: 
            station_votes: Set of tuples with name of station and image symbol.
        
        Returns:
            Image symbol.
        '''
        # Case is empty
        if len(station_votes) == 0: 
            return '?'

        # Dictionary with votes count
        image_symbol_votes = {}

        # Count votes
        for _, image_symbol in station_votes:

            # Increase count for symbol
            image_symbol_votes[image_symbol] = \
                image_symbol_votes.get(image_symbol, 0) + 1

        # Voting by max votes
        chosen_image_symbol = max(image_symbol_votes, key=image_symbol_votes.get)

        # Vote condition
        if image_symbol_votes[chosen_image_symbol] > len(station_votes) / 2:
            # Return voted symbol
            return chosen_image_symbol

        # Empty symbol
        return '?'


    @staticmethod
    def get_empty_symbols(signals :SignalsDictionary,
                        image_height :int,
                        image_width :int) -> SignalsDictionary:
        '''Filter positions with empty symbols.
        
        Args:
            signals: Dictionary with signals data.
            image_height: Image height.
            image_width: Image width.
        
        Returns:
            Dictionary of signals with empty symbols.
        '''
        return filter(
            lambda image_position: 
            SignalHandler.vote_image_symbol(signals.get(image_position, set())) == '?',
            ((image_row, image_column) for image_row in range(
                image_height) for image_column in range(image_width))
        )


    @staticmethod
    def get_sorted_requests(image_empty_symbols :SignalsDictionary,
                        signals :SignalsDictionary) -> tuple[int]:
        '''Create sorted requests list.
        
        Args:
            image_empty_symbols: Dictionary with signals has empty symbols.

        Returns:
            Sorted requests list.
        '''
        return sorted(
            image_empty_symbols,
            key = lambda image_position: (len(signals.get(image_position, set())), 
                                        image_position[0], image_position[1]))

def main() -> None:
    # Reading file path
    INPUT_FILE_PATH :Final[Path] = \
        Path('lab11', 'resourses', 'lighthouse.txt')
    
    file_reader = FileReader(INPUT_FILE_PATH)

    # Read and parse data
    with file_reader.open_stream() as input_file_stream:

        # Read first line with image configuration 
        (image_height, 
        image_width, 
        signals_amount)= map(int, input_file_stream.readline().split())

        # Validate configuration
        DataValidator.validate_configuration(
            image_height, image_width, signals_amount)

        # Hash table with signals data
        signals :SignalsDictionary= {}

        # Matrix with image initialization
        image_matrix = ImageMatrix(image_height, image_width)

        # Reading signals
        for file_row in input_file_stream:
            # Input file data
            (image_row, image_column, station_name, image_symbol) = file_row.split()
            image_row, image_column = map(int, (image_row, image_column))

            # Validate data
            DataValidator.validate_data(
                image_row,
                image_column,
                image_height,
                image_width,
                station_name,
                image_symbol)

            # Add data to dictionary
            image_position = (image_row, image_column);
            signals.setdefault(image_position, set()) \
                .add((station_name, image_symbol))

    # Formating data to image
    for image_row in range(image_height):
        for image_column in range(image_width):
            image_position = (image_row, image_column)

            # Add symbol to matrix from vote result
            image_matrix[image_row][image_column] = \
            SignalHandler.vote_image_symbol(signals.get(image_position, set()))

    # Display image to console
    image_matrix.display_image()

    # Get empty symbols positions 
    image_empty_symbols = \
        SignalHandler.get_empty_symbols(signals, image_height, image_width)

    # Create requests list
    image_symbols_requests = \
        SignalHandler.get_sorted_requests(image_empty_symbols, signals)
            
    # Print request
    if len(image_symbols_requests) == 0:
        print('Повторить: нет')
    else:
        print('Повторить:')
        for image_row, image_column in image_symbols_requests:
            print(image_row, image_column, 
                  len(signals.get((image_row, image_column), set())))

if __name__ == '__main__':
    main()