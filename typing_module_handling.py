#
from typing import Any, Callable, Dict, List, Optional, Set, Tuple, TypedDict, Union

# * Basic Types


def greet(name: str) -> str:
    return f"Hello {name}"


numbers: List[int] = [1, 2, 3]

ages: Dict[str, int] = {"Ali": 20}
ages: dict[str, int] = {"Ali": 20}

point: Tuple[int, int] = (10, 200)
point: tuple[int, int] = (10, 200)

ids: Set[int] = {1, 2, 3}
ids: set[int] = {1, 2, 3}


def get_name() -> Optional[str]:
    return None


def get_name() -> str | None:
    return None


def square(x: Union[int, float]):
    return x * x


def square(x: int | float):
    return x * x


data: Any = 10


def process(func: Callable[[int], int]):
    return func(10)


User = dict[str, str]

user: User = {"name": "Muzammil"}


class User(TypedDict):
    name: str
    age: int


user: User = {"name": "Muzammil", "age": 20}
