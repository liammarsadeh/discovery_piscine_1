#!/usr/bin/env python3

user_input = int(input('Enter a number'))

if user_input < 0 :
    print("This number is negative.")
elif user_input > 0 :
    print("This number is positive.")
else:
    print("This number is both positive and negative.")
