from collections.abc import Iterable
from dataclasses import dataclass


@dataclass
class Hook:
    label :str
    left_offset :int



def sort_hooks(hooks :Iterable[Hook]) -> Iterable[Hook]:
    '''Sort function to collection of hooks. Sort by distance from left wall.

    Args: 
        hooks: Collection of hooks.

    Returns:
        Sorted collection of hooks.
    '''
    return sorted(
            hooks, 
            key=lambda hook: hook.left_offset)


def select_hooks(
        hooks :Iterable[Hook], 
        pictures_amount :int, 
        distance :int) -> list[Hook] | None:
    '''Select sorted hooks starts from left with distance between them.

    Args:
        hooks: Collection of hooks.
        pictures_amount: Amount of hooks to selecting.
        distance: Required distance between hooks.

    Returns:
        List of selected hooks with rule of distance if it possible. 
        None otherwise.
    '''
    # Selected list with start left hook
    selected :list[Hook] = [hooks[0]]

    # Ignore left hook
    for hook in hooks[1:]:
        if hook.left_offset - selected[-1].left_offset >= distance:
            selected.append(hook)

            # Checking is end
            if len(selected) == pictures_amount:
                return selected

    # Hooks is empty or distance is not possible
    return None


def binary_search_biggest_distance(
        hooks :Iterable[Hook],
        pictures_amount :int) -> int:
    '''Search the biggest possible distance between pictures.

    Args:
        hooks: Collection of hooks.
        pictures_amount: Amount of hooks to selecting.

    Returns:
        Maximum possible distance between pictures.
    '''
    left = 0
    right = hooks[-1].left_offset - \
        hooks[0].left_offset

    while left < right:
        middle = (left + right + 1) // 2

        # Distance is possible
        if select_hooks(
            hooks, 
            pictures_amount, 
            middle) is not None:

            left = middle

        # Distance is not possible
        else:
            right = middle - 1

    return left


def main() -> None:
    # Exception text
    value_error_text = 'Not valid data'

    # Input
    hooks_amount, pictures_amount = map(
        int, input().split())

    # Validation first line
    if not(2 <= pictures_amount <= hooks_amount <= 500):
        raise ValueError(value_error_text)


    # Parsing hooks data from input
    hooks = list[Hook]()
    for _ in range(hooks_amount):
        
        # Input and formating
        label, offset = input().split()

        label = label.upper()
        offset = int(offset)

        # Validation
        if label not in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' or \
            not(0 <= offset <= 1_000_000_000):
            
            raise ValueError(value_error_text)

        # Mapping and append
        hooks.append(Hook(label, offset))

    # Sort data by offset from left wall
    sorted_hooks = sort_hooks(hooks)

    # Binary search the biggest possible distance between pictures
    max_possible_distance = binary_search_biggest_distance(
        sorted_hooks, pictures_amount)

    # Final selection of hooks
    selected_hooks :Iterable[Hook] = select_hooks(
        sorted_hooks, pictures_amount, max_possible_distance)

    # Output
    print(f'Расстояние: {max_possible_distance} см')
    for hook in selected_hooks:
        print(hook.label, hook.left_offset)


if __name__ == "__main__":
    main()