import pathlib
import random

from life import GameOfLife


def test_create_grid():
    life = GameOfLife((5, 5), randomize=False)
    grid = life.create_grid(randomize=False)
    assert len(grid) == 5
    assert len(grid[0]) == 5
    assert all(cell == 0 for row in grid for cell in row)
    print("✅ create_grid OK")


def test_neighbours():
    life = GameOfLife((5, 5), randomize=False)
    assert len(life.get_neighbours((0, 0))) == 3     # угол
    assert len(life.get_neighbours((2, 2))) == 8     # центр
    assert len(life.get_neighbours((0, 2))) == 5     # край
    print("✅ get_neighbours OK")


def test_next_generation_glider():
    life = GameOfLife((5, 5), randomize=False)
    life.curr_generation = [
        [0, 1, 0, 0, 0],
        [0, 0, 1, 0, 0],
        [1, 1, 1, 0, 0],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
    ]
    life.step()
    expected = [
        [0, 0, 0, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 0, 1, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 0, 0],
    ]
    assert life.curr_generation == expected
    print("✅ glider step OK")


def test_max_generations():
    random.seed(4321)
    life = GameOfLife((10, 10), max_generations=50)
    while life.is_changing and not life.is_max_generations_exceeded:
        life.step()
    assert life.generations == 20
    print("✅ max_generations OK (generations = 20)")


def test_save_load():
    life = GameOfLife((5, 5), randomize=False)
    life.curr_generation = [
        [0, 1, 0, 0, 0],
        [0, 0, 1, 0, 0],
        [1, 1, 1, 0, 0],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
    ]
    life.save(pathlib.Path("test_glider.txt"))
    loaded = GameOfLife.from_file(pathlib.Path("test_glider.txt"))
    assert loaded.curr_generation == life.curr_generation
    assert loaded.prev_generation == life.curr_generation
    print("✅ save/from_file OK")


if __name__ == "__main__":
    test_create_grid()
    test_neighbours()
    test_next_generation_glider()
    test_max_generations()
    test_save_load()
    print("🎉 Все тесты прошли!")
