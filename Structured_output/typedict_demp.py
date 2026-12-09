from typing import TypedDict

class Person(TypedDict):   
    name:str
    age:int

new_person:Person={'name':'Tan','age':21}      #if age='21' i.e string ,no error
print(new_person)