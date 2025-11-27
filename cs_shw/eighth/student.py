
import pandas as pd

class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, grade):
        super().__init__(name)
        self.grade = grade

def create_dataframe():
    data = {'Name': ['Alice', 'Bob'], 'Marks': [85, 90]}
    df = pd.DataFrame(data)
    return df
