#!/usr/bin/env python3

user_input = int(input("Enter the First Number."))
user_input_1 = int(input("Enter the Second Number."))

result = user_input * user_input_1

if result > 0 :
    print('The result is positive.')
elif result < 0 :
    print('The result is negative.')
else:
    print('The result is positive and negative.')
