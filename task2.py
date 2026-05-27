import turtle


def draw_tree(t, branch_length, level, angle=45, reduction_factor=0.707):
    """
    Рекурсивна функція для малювання фрактала "Дерево Піфагора".

    :param t: об'єкт turtle.Turtle
    :param branch_length: поточна довжина гілки
    :param level: поточний рівень рекурсії
    :param angle: кут відхилення гілок
    :param reduction_factor: коефіцієнт зменшення довжини гілки (sqrt(2)/2 ~= 0.707 для класичного дерева)
    """
    if level == 0:
        return

    # 1. Малюємо поточну гілку (стовбур)
    t.forward(branch_length)

    # 2. Малюємо ліве піддерево
    t.left(angle)
    draw_tree(t, branch_length * reduction_factor, level - 1, angle, reduction_factor)

    # 3. Малюємо праве піддерево
    t.right(2 * angle)
    draw_tree(t, branch_length * reduction_factor, level - 1, angle, reduction_factor)

    # 4. Повертаємось у початкову позицію та орієнтацію для цієї гілки
    t.left(angle)
    t.backward(branch_length)


def main():
    print("--- Рекурсія: Дерево Піфагора ---")
    while True:
        try:
            level = int(input("Введіть рівень рекурсії (наприклад, 5-9): "))
            if level < 0:
                print(
                    "Помилка: Рівень рекурсії не може бути від'ємним. Спробуйте ще раз."
                )
                continue
            break
        except ValueError:
            print("Помилка: Будь ласка, введіть ціле число.")

    # Налаштування середовища Turtle
    screen = turtle.Screen()
    screen.title("Фрактал 'Дерево Піфагора'")
    screen.setup(width=800, height=800)
    screen.tracer(0)  # Вимикаємо анімацію для миттєвого рендерингу складних дерев

    t = turtle.Turtle()
    t.speed(0)  # Максимальна швидкість
    t.color("brown")
    t.pensize(2)

    # Переміщуємо черепашку в початкову позицію
    t.penup()
    t.goto(0, -300)
    t.left(90)  # Спрямовуємо черепашку вертикально вгору
    t.pendown()

    # Встановлюємо початкову довжину стовбура
    initial_branch_length = 150

    # Запускаємо рекурсивне малювання
    draw_tree(t, initial_branch_length, level)

    # Оновлюємо екран та завершуємо
    screen.update()
    t.hideturtle()
    print("Малювання завершено! Закрийте вікно Turtle для виходу.")
    screen.mainloop()


if __name__ == "__main__":
    main()
