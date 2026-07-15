print("∆" * 15)
print("	КАЛЬКУЛЯТОР")
print("∆" * 15)

while True:
	try:
		num1 = float(input("введите перво число:"))
	except ValueError:
		print("ошибка!вводите только цифры!")
		continue
	try:
		num2 = float(input("ввелите второе число: "))
	except ValueError:
		print("ошибка!вводите только цифры!")
		continue

	action = input("выберите действие (+, -, *, /): ")
	if action == "+":
		result = num1 + num2
	elif action == "-":
		result = num1 - num2
	elif action == "*":
		result = num1 * num2
	elif action == "/":
		if num2 == 0:
			result = "ошибка!на 0 делить нельзя!"
		else:
			result = num1 / num2
	else:
		result = "неизвестное действие"
	print("результат: ", result)
	print("∆" * 15)
