#import pandas as pd 
#import numpy as np
'''#simple code
print('hello world')

#condition
if 5>2:
  print('five is greater than two')

#calculation
x=3
y=5
print(x+y)
print(x-y)
print(x*y)
print(x/y)

#data
x=100
y='tushar'
print(x)
print(y)

x=4.6666
print(type(x))

x=4
y=5
print(x+y)

print(bool(x+y))
print(bool(x))

x=""
print(bool(x))

x="e"
print(bool(x))

my_var=40
print(my_var)

x, y, z='30', '49', '58'
print(x)

x='30', '40', '50'
print(x)

x=y=z='apple'
print(z)

fruit=['apple', 'banana', 'cherry']
x,y,z=fruit
print(z)

z=x=y=fruit
print(x)

print(type(x))

fruits=[2,4,7,8,34,50]
print(fruits)



fruits=[2,4,7,8,34,50]
print(fruits)

print(type(fruits))

x='this is python'
print(x)

x='python'
y='is'
z='good'
print(x,y,z)

print(z+y+x)

my_list=['apple', 'banana']
print(type(my_list))

print(my_list) ['apple', 'banana']

print(len(my_list))

my_list=['apple', 'banana', 'cherry']
print(my_list[1])



print(my_list[-1])



my_list=['apple', 'banana', 'cherry', 'asd', 'assdf', 'asdfeike']
print(my_list[2:5])

print(my_list[-4:-2]) 
print(my_list[-1:-4])
print(my_list[2:-4])
print(my_list[-2:4])
print(my_list[-2:0]) 
print(my_list[-2:-0])
print(my_list[-2:-1]) 

my_list = [1,2,3,4,5]
my_list.insert(1,'hello')
my_list.append('world')
print(my_list)

list1=[1,2,3]
list2=[3,4,5]
list1.extend(list2)
print(list1)

list1=[1,2,3,'apple',4,5,6]
print(list1)
list1.remove('apple')
print(list1)
list1.pop(3)
print(list1)
'''


'''
list2=[1,2,3,4,5,6]
print(list2)
list2.append(7)
print(list2)
list2.insert(7,'banana')
print(list2)
list3=[9,10]
print(list3)
list2.extend(list3)
print(list2)
list2.remove('banana')
print(list2)
list2.pop()
print(list2)
'''

"""
list1=[]
list1.append(7)
print(list1)
list1[0]='hello'
print(list1)"""

"""list1=[1,2,3,4,5,6]
for x in list1:
    print(x)
"""
'''
list1=[2,5,1,4,8]
list1.sort()
print(list1)
'''

"""list1=[2,5,1,4,8]
list1.sort(reverse=True)
print(list1)"""

'''text='hello world'
print(text.upper())
print(text.lower())
print(text.strip())
print(text.replace('world','python'))
print(text.split())'''

'''
x= 4
y='tushar'
print(x)
print(y)
print(f"{x} {y}")'''

'''x=5
x+=3
print(x)

x=5
x-=3
print(x)

x=5
x*=3
print(x)

x=5
x/=3
print(x)
'''

'''y=5
x=5

print(x==y)
print(x!=y)
print(x>y)
print(x<y)
print(x>=y)
print(x<=y)
'''

'''x=8
z=10
y=x
print(x)
print(y)
print(y is x)'''

'''
set1={'green','red','blue'}
print(set1)
set1.add('yellow')
print(set1)
set1.remove('yellow')
print(set1)
for x in set1:
    print(x)'''

'''students= {
    'name':"tushar",
    'age':20,
    'grades':'A+'
}
print(students)'''

#if else
"""age=18
if age>=18:
    print("your are adult")
else:
    print("your are not adult")"""


"""
age=20
if age>=18:
    print("your are adult")

elif age==18:
    print("your are teen")

elif age==17:
    print("your are 17")
else:
    print("your are not adult")"""

'''x=15
if x>10:
    print("x is greater than 10")

    if x>20:
        print("x is greater than 20")
    else:
        print("x is not greater than 20")
'''

'''x=120
if x%2==0:
    print("it is a even number")

else:
    print("it is a odd number")'''

'''fruits=['apple','banana','cherry']
for fruits in fruits:
    print(fruits)'''

'''
word='python'
for x in word:
    print(x)'''

'''
for i in range(3):
    print(i)'''

'''
for i in range(1,10,2):
    print(i)'''

'''
for i in range(1,4):
    for j in range(1,3):
        print(f"i={i},j={j}")'''

'''for i in range(1,6):
    if i==4:
        break
    print(i)
'''


'''for i in range(1,4):
    print(i)
else:
    print("loop is finished")'''

'''for i in range(1,21):
    print(i)
'''

'''
for i in range(1,31):
    if i%2==0:
        print(i)

list1=['green','white','blue']
for i in list1:
    print(i)'''

'''for i in range(2,11):
    for j in range(1,11):
        print(f"{i}X{j}={i*j}")
        if j==10:
            print(" ")'''
    
'''def greet():
    print('hello python')

greet()'''

'''def greet(name):
    print(f"hello.{name}")

greet("alice")
greet("bob")'''

'''
def add(a,b):
    return a+b

result=add(5,3)
print(result)'''

'''def add(a,b):
    return a-b

sub=add(5,3)
print(sub)

def add(a,b):
    return a*b

mul=add(5,3)
print(mul)

def add(a,b):
    return a/b

div=add(5,3)
print(div)'''


'''
def greet(name="student"):
    print(f"Hello,{name}!")
greet()
greet("alice")'''

'''x=23
def my_func():
    y=5
    print("INSIDE:",x,y)

my_func()
print("Outside:",x)
'''

'''def func(greet):
    print(greet)

func("Hello")'''
    
'''def two_num(a,b):
    return a+b

result=two_num(2,2)

print(result)'''

'''x=33

def local(x):
    y=5
    print(f'{x},{y}')

result=local(35)
print(x)'''

'''class Car:
    def __init__(self,brand,color):
        self.brand=brand
        self.color=color
    def drive(self):
        print(f"{self.color} {self.brand} is driving")

car1=Car("BMW","blue")

car1.drive()'''

'''
import array
numbers=array.array('i',[1,2,3,4,5])
print(numbers)
print('hello')'''


#from numpy import random

'''x=random.randint(100)
print(x)

x=random.rand()
print(x)

print(type(x))'''

'''x=random.randint(100,size=(5))
print(x)
print()
x=random.randint(100,size=(3,5))
print(x)
print()
x=random.randint(100,size=(2,3,5))
print(x)

x=random.randint(100,size=(2,2,3,5))
print(x)'''

'''
x=random/choice([4,5,6],size=(5))
print(x)  '''

#python -m pip install pandas



'''data=[10,20,30,40]
s=pd.Series(data)

print(s)'''

'''data={"Name":["Alice","Bob","Charlie","David"],
"age":[24,27,22,32],
"City":["Delhi","Mumbai","Chennai","Kolkata"]}

df=pd.DataFrame(data)
print(df)'''

'''

arr=np.array([1,2,3,4,5])
s=pd.Series(arr)
print(s)

data={"Math":90,"Science":85,"English":78}
s=pd.Series(data)
print(s)'''

'''import pandas as pd
df=pd.read_csv("crocodile_dataset.csv")
print(df.head())
print(df.tail())'''
