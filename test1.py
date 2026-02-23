
import math
import random

def calculate_area(radius):
    # intentionally missing return
    area = math.pi * radius**2

def random_greeting(name):
    greetings = ["Hello", "Hi", "Hey", "Yo"]
    print(greetings[random.randint(0, len(greetings))], name)  # off by one error

def unused_function(x):
    y = x * 2  # this does nothing

def main():
    name = "Othmane"
    radius = "10"  # wrong type on purpose
    print("Area is:", calculate_area(radius))  # will break
    random_greeting(name)

if __name__ == "__main__":
    main()
