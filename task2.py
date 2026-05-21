import turtle


def draw_pythagoras_tree(branch_length: float, level: int) -> None:
	if level == 0:
		return

	turtle.forward(branch_length)
	turtle.left(45)
	draw_pythagoras_tree(branch_length * 0.7, level - 1)
	turtle.right(90)
	draw_pythagoras_tree(branch_length * 0.7, level - 1)
	turtle.left(45)
	turtle.backward(branch_length)


def get_recursion_level() -> int:
	while True:
		user_input = input("Вкажіть рівень рекурсії (ціле число від 1 до 14): ")
		try:
			level = int(user_input)
			if 1 <= level <= 14:
				return level
			print("Помилка: введіть число в діапазоні від 1 до 14.")
		except ValueError:
			print("Помилка: потрібно ввести саме ціле число.")


def setup_turtle() -> None:
	screen = turtle.Screen()
	screen.title("Фрактал: дерево Піфагора")
	screen.bgcolor("white")

	turtle.hideturtle()
	turtle.speed(0)
	turtle.color("firebrick")
	turtle.pensize(2)
	turtle.penup()
	turtle.goto(0, -280)
	turtle.setheading(90)
	turtle.pendown()


def main() -> None:
	level = get_recursion_level()
	setup_turtle()
	draw_pythagoras_tree(branch_length=120, level=level)
	turtle.done()


if __name__ == "__main__":
	main()
