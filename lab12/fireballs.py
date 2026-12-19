import json
from pathlib import Path
from typing import Any, TextIO, cast

    
class FileManager:
    '''Static class to read, write files.'''
    @staticmethod
    def read_json(filepath :Path) -> Any:
        '''Open JSON file and read as object.'''
        with open(filepath, encoding='utf-8') as file:
            # Read JSON as object
            return json.load(file)


    @staticmethod
    def write_file(filepath :Path) -> TextIO:
        '''Open file stream'''
        return open(filepath, 'w', encoding='utf-8')


class DataManager:
    '''Static class to read, write data.'''
    @staticmethod
    def write_leaders(
        filepath : Path,
        leaders: list[tuple[str, float]]
    ) -> None:
        '''Format and write leaders info to file.
        
        Args:
            filepath: Path to write file.
            leaders: Tuple of leaders info with date and percent.  
        '''
        # Open file to read
        with FileManager.write_file(filepath) as file:
            # List of line to writing
            formated_leaders = [f'{leader_data[0]} {leader_data[1]:.2f}%' 
                                for leader_data in leaders]
            if len(formated_leaders) == 0:
                # Write no leaders
                file.write('Нет совпадений')
            else:
                # Write list of lines with new lines format
                file.write('\n'.join(formated_leaders))


class CalculateManager:
    '''Static class to compute data.'''
    @staticmethod
    def get_fireballs_indexes(
        fireballs_object :dict[
            str, list[list[str | None]] | 
            list[str] | 
            dict[str, str]]
    ) -> tuple[int, int]:
        '''Get indexes of date and enerdy in data list.
        
        Args:
            fireballs_data: Object reading from JSON file.

        Return:
            Index of data and index of energy in data list.
        '''
        # Reading fields list with index names
        fields_values = cast(list[str], fireballs_object['fields'])

        # Return index of names from fields
        return (
            fields_values.index('date'), 
            fields_values.index('energy'))\


    @staticmethod
    def get_years_energy(
        fireballs_data :list[list[str] | None],
        energy_index :int,
        date_index :int
    ) -> dict[str, list[tuple[int, str]]]:
        '''Get fireballs data by years.
        
        Args:
            fireballs_data: List of fireballs values from fireballs_input.
            energy_index: Index of energy value in fireballs_data.
            date_index: Index of date value in fireballs_data.

        Returns:
            Dictionary with years energy values.
        '''
        # Dictionary with years fireballs energy
        years_energy :dict[str, list[tuple[int, str]]]= {}

        # Moment in data
        for moment_data in fireballs_data:
            # Energy rounded value to this moment 
            energy_value = round(
                float(
                    cast(list[str], moment_data)[energy_index]
                ) * 100)

            # Date value to moment
            date_value = cast(list[str], moment_data)[date_index]

            # Year key
            year = date_value[:4]

            # Add to dictionary
            years_energy.setdefault(year, []).append((energy_value, date_value))

        # Return dictionary
        return years_energy


    @staticmethod
    def get_leader_energy_info(
        years_energies :dict[str, list[tuple[int, str]]]
        ) -> list[tuple[str, float]]:
        '''Get leaders data from years energies that \
            is bigger than sum of other energies by this year.

        Args: 
            years_energies: Dictionary with year as key and list of tuple 
                with all energies by this year.  
        
        Returns:
            List of tuple with date of leader energy and percent.
        '''
        # Leaders that energy 
        leaders :list[tuple[str, float]] = []

        # Year data in order
        for years_data in sorted(years_energies):
            # Get all energies from year
            energies = years_energies[years_data]

            # Total sum of energies by year
            total_year_energy = sum(energy[0] for energy in energies)

            # Leader by year 
            year_leader = max(energies, key=lambda energy: energy[0])

            # Leader data
            year_leader_energy = year_leader[0]
            year_leader_date = year_leader[1]

            # Check is leader energy is bigger than sum of others energies
            if year_leader_energy > total_year_energy - year_leader_energy:
                # Percent of leader enegy by total_year_energy
                year_leader_energy_percent = \
                    (year_leader_energy / total_year_energy) * 100

                # Append year leaders values to list
                leaders.append(
                    (year_leader_date, 
                     year_leader_energy_percent)
                )

        # Return tuple of leaders
        return leaders


def main() -> None: 
    # Directory paths
    LAB12_DIRECTORY = 'lab12'

    RESOURSES_DIRECTORY = Path(LAB12_DIRECTORY, 'resourses')
    RESULTS_DIRECTORY = Path(LAB12_DIRECTORY,'results')

    # File paths    
    FIREBALLS_FILE_PATH = Path(RESOURSES_DIRECTORY, 'fireballs.json')
    LEADERS_FILE_PATH = Path(RESULTS_DIRECTORY, 'leaders.txt')

    # Get object from JSON
    fireballs_input = FileManager.read_json(FIREBALLS_FILE_PATH)

    # Get indexes of date and energy
    date_index, energy_index = \
        CalculateManager.get_fireballs_indexes(fireballs_input)

    # Get years dictionary with energy for dates
    years_energy = CalculateManager.get_years_energy(
        fireballs_input['data'], 
        energy_index, 
        date_index)

    # Get list of leaders with percentes
    leaders = CalculateManager.get_leader_energy_info(years_energy)

    # Write leaders to file
    DataManager.write_leaders(LEADERS_FILE_PATH, leaders)
    

if __name__ == '__main__':
    main()