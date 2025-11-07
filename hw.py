print("Hello,Welcome to my python Calculator")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Select operation -\n"
      "1. Add\n"
      "2. Subtract\n"
      "3. Multiply\n"
      "4. Divide\n")
 

choice = input("Enter choice(1/2/3/4): ")
if choice in ('1', '2', '3', '4'):
    if choice == '1':
        print(num1, "+", num2, "=", num1 + num2)

    elif choice == '2':
        print(num1, "-", num2, "=", num1 - num2)

    elif choice == '3':
        print(num1, "*", num2, "=", num1 * num2)

    elif choice == '4':
        print(num1, "/", num2, "=", num1 / num2)
   
        