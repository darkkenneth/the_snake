import random
import pygame

# Константы
CELL_SIZE = 20
FIELD_WIDTH = 640
FIELD_HEIGHT = 480
FPS = 20


class GameObject:
    """Базовый класс для игровых объектов."""

    def __init__(self, position):
        self.position = position
        self.body_color = None

    def draw(self, surface):
        """Метод для отрисовки объекта. Переопределяется в наследниках."""
        pass


class Apple(GameObject):
    """Класс яблока."""

    def __init__(self):
        super().__init__(position=(0, 0))
        self.body_color = (255, 0, 0)
        self.randomize_position()

    def randomize_position(self):
        """Устанавливает случайную позицию яблока на поле."""
        self.position = (
            random.randint(0, FIELD_WIDTH // CELL_SIZE - 1) * CELL_SIZE,
            random.randint(0, FIELD_HEIGHT // CELL_SIZE - 1) * CELL_SIZE,
        )

    def draw(self, surface):
        """Отрисовывает яблоко на поверхности."""
        rect = pygame.Rect(self.position[0], self.position[1], CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(surface, self.body_color, rect)


class Snake(GameObject):
    """Класс змейки."""

    def __init__(self):
        super().__init__(position=(FIELD_WIDTH // 2, FIELD_HEIGHT // 2))
        self.length = 1
        self.positions = [self.position]
        self.direction = (1, 0)
        self.next_direction = None
        self.body_color = (0, 255, 0)

    def update_direction(self):
        """Обновляет текущее направление движения змейки."""
        if self.next_direction is not None:
            self.direction = self.next_direction
            self.next_direction = None

    def move(self):
        """Передвигает змейку на одну ячейку в текущем направлении."""
        head_x, head_y = self.get_head_position()
        dx, dy = self.direction
        new_head = (
            (head_x + dx * CELL_SIZE) % FIELD_WIDTH,
            (head_y + dy * CELL_SIZE) % FIELD_HEIGHT,
        )
        self.positions.insert(0, new_head)
        if len(self.positions) > self.length:
            self.positions.pop()

    def draw(self, surface):
        """Отрисовывает все сегменты змейки."""
        for position in self.positions:
            rect = pygame.Rect(position[0], position[1], CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(surface, self.body_color, rect)

    def get_head_position(self):
        """Возвращает координаты головы змейки."""
        return self.positions[0]

    def reset(self):
        """Сбрасывает змейку в начальное состояние."""
        self.length = 1
        self.positions = [(FIELD_WIDTH // 2, FIELD_HEIGHT // 2)]
        self.direction = (1, 0)
        self.next_direction = None


def handle_keys(snake):
    """Обрабатывает нажатия клавиш для изменения направления движения."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            return False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and snake.direction != (0, 1):
                snake.next_direction = (0, -1)
            elif event.key == pygame.K_DOWN and snake.direction != (0, -1):
                snake.next_direction = (0, 1)
            elif event.key == pygame.K_LEFT and snake.direction != (1, 0):
                snake.next_direction = (-1, 0)
            elif event.key == pygame.K_RIGHT and snake.direction != (-1, 0):
                snake.next_direction = (1, 0)
    return True


def main():
    """Основной игровой цикл."""
    pygame.init()
    screen = pygame.display.set_mode((FIELD_WIDTH, FIELD_HEIGHT))
    pygame.display.set_caption('Изгиб Питона')
    clock = pygame.time.Clock()

    snake = Snake()
    apple = Apple()

    running = True
    while running:
        running = handle_keys(snake)
        snake.update_direction()
        snake.move()

        if snake.get_head_position() == apple.position:
            snake.length += 1
            apple.randomize_position()

        if snake.get_head_position() in snake.positions[1:]:
            snake.reset()

        screen.fill((0, 0, 0))
        snake.draw(screen)
        apple.draw(screen)
        pygame.display.update()
        clock.tick(FPS)

    pygame.quit()


if __name__ == '__main__':
    main()
