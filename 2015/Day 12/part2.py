import json
import sys

a = json.load(open('input.txt'))

def sum_data(data):
    if isinstance(data,int):
        return data
    if isinstance(data, list):
        return sum(sum_data(x) for x in data)
    if isinstance(data, dict):
        if "red" in list(data.values()):
            return 0
        return sum(sum_data(x) for x in list(data.values()))
    return 0


print(sum_data(a))