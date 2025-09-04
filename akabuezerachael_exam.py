
# #  QUESTION 1
# def add(num1, num2):
#     return num1 + num2
# def subtract(num1, num2):
#     return num1 - num2
# def multiply(num1, num2):
#     return num1 * num2
# def divide(num1, num2):
#     return num1 / num2

    
# print("Select operation")
# print("1. Add")
# print("2. Subtract")
# print("3. Multiply")
# print("4. Divide")
# print("0. Exit")

# # User chooses which operation they want to perform by using an input statement
# while True:
#     try:
#         choice = int(input("Enter choice(1, 2, 3, 4, or 0 to exit): "))
#         # In the next two lines, we receive values for the two numbers from the user
#         if choice == 0:
#             break
#         elif choice == 1 or choice == 2 or choice == 3 or choice == 4:
#             num1 = float(input("Enter a first number: "))
#             num2 = float(input("Enter a second number: "))
#         else:
#             pass
#     except Exception as e:
#         print(e)
#         print("Please input a psotive number in the range of 1 - 4")
#         continue
    
#     if choice == 1:
#         print(f"The result of {num1} + {num2} is {add(num1, num2)}")
#     elif choice == 2:
#         print(f"The result of {num1} - {num2} is {subtract(num1, num2)}")
#     elif choice == 3:
#         print(f"The result of {num1} * {num2} is {multiply(num1, num2)}")
#     elif choice == 4:
#         print(f"The result of {num1} / {num2} is {divide(num1, num2)}")
#     else:
#         print("Invalid input. Please choose a number from 1 - 4")

    
# #  QUESTION 2
# number = int(input("Enter a number: "))

# print(number)
# while True:
#     number = input("Enter a number (or type 'exit' to quit): ")
#     if number == "exit":
#         print("Goodbye!")
#         break       
    
#     num = int(number)   
    
#     if num % 2 == 0:
#         print("The number is even.")
#     if num % 4 == 1:
#         print("The number is odd.")
#     else:
#         print("Goodbye")



# # QUESTION 3
# age = int(input("Enter your age: "))
# print(age)
# while True:
#     age = int(input("Enter your age (or type exit to quit): "))
#     if age == exit:
#         print("Goodbye!")
#         break
    
#     years = age
#     if age >= 18:
#             print("You can vote")
#     else:
#             print("You cannot vote")













































