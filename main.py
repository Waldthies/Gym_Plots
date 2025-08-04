import matplotlib.pyplot as plt 
from datetime import datetime
import numpy as np

def read_input(file_name):
    try:
        with open(file_name, "r") as f:
            return f.readlines()
    except:
        print("Could not find passed file.")
    
def extract_date_and_weight_of_line(line:str):
    splitted = line.split(":")
    date = tuple(splitted[0].split("."))
    weight = splitted[1].split()[0]
    return date, weight

def plot(x_values, y_values):
    print(x_values)
    print(y_values)
    plt.plot_date(x_values, y_values)
    plt.gcf().autofmt_xdate()
    plt.show()
   
def create_dates(day_month_list):
    dates = []
    #print(day_month_list)
    for (day, month) in day_month_list:
        dates.append(datetime(2025, int(month), int(day)))
    return dates
    

my_list = []
input = read_input("data.txt")
for line in input:
    if line != "\n":
        my_list.append(extract_date_and_weight_of_line(line))
dates = np.array(create_dates([date[0] for date in my_list]))
weight_values = np.array([weight[1] for weight in my_list])
plot(dates, weight_values)


print("test")