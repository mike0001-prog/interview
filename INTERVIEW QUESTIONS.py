import re
import math

from collections import Counter
data = """Monday: GREEN, YELLOW, GREEN, BROWN,BLUE,PINK,BLUE,YELLOW,ORANGE,CREAM,ORANGE,RED,WHITE,BLUE,WHITE,BLUE,BLUE,BLUE,GREEN
        Tuesday: ASH,BROWN,GREEN,BROWN,BLUE,BLUE,BLUE,PINK,PINK,ORANGE,ORANGE,RED,WHITE,BLUE,WHITE,WHITE,BLUE,BLUE,BLUE
        Wednesday: GREEN,YELLOW,GREEN,BROWN,BLUE,PINK,RED,YELLOW,ORANGE,RED,ORANGE,RED,BLUE,BLUE,WHITE,BLUE,BLUE,WHITE,WHITE
        Thursday: BLUE, BLUE, GREEN, WHITE, BLUE, BROWN, PINK, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE,BLUE,BLUE,BLUE,GREEN
        Friday:GREEN, WHITE,GREEN, BROWN, BLUE, BLUE,BLACK, WHITE, ORANGE,RED,RED, RED,WHITE, BLUE, WHITE, BLUE,BLUE,BLUE,WHITE
        """
extracted_data = re.findall("[A-Za-z]+",data)
# print(extracted_data)
days = ["Monday","Tuesday","Wednesday","Thursday","Friday"]
colors = [color for color in extracted_data if color not in days]

def calculate_frequency():
    color_freq = [ freq[1] for freq in Counter(colors).items()]
    for key, value in Counter(colors).items():
        if value == max(color_freq):
            print(f"color {key} is mostly worn throughout the week")
calculate_frequency
# each color has a number to represent it
color_map = {"GREEN":1,"RED":2,"YELLOW":3,"PINK":4,
             "BROWN":5,"CREAM":6,"BLUE":7,"WHITE":8,"ASH":9,"ORANGE":10,"BLACK":11} 
color_value = [color_map[color] for color in colors]

def calculate_mean():
    mean_color = round(sum(color_value)/len(color_value))
    for col,id in color_map.items():
        if id == mean_color:
            print(f"mean color is {col}")
calculate_mean()

def calculate_median():
    color_value.sort()
    n = len(color_value)
    median = 0 
    if n % 2 == 1:
        median = color_value[n//2]
    else:
        median = (color_value[n//2-1] + color_value[n//2])/2

    for key, value in color_map.items():
        if value == median:
            print(f"color {key} is the median")
calculate_median()
import random
def generate_random_binary():
    arr = ""
    for i in range(4):
        random_digit = random.randint(0,1)
        arr+=f"{random_digit}"
    converted_binary = int(arr,2)
    print(converted_binary)
generate_random_binary()
def fibonacci(number):
    fib_sequence = [0,1]
    while len(fib_sequence) <  number:
        fib_sequence.append(fib_sequence[-1] + fib_sequence[-2]) 
    return fib_sequence
print(fibonacci(50))
