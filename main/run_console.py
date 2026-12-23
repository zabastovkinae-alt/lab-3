from life import Console, GameOfLife

if __name__ == '__main__':
    life = GameOfLife((24, 80), randomize=True, max_generations=50)
    ui = Console(life)
    ui.run()
