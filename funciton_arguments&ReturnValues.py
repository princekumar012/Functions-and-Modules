'''
What is function?

function is a block of reusable code to help to performe specific tasks 
There are two type of function
1. User define function.
2. Inbuilt function

benefits of function

1. code reusability
2. Reduce code repetition
3. makes code easer to understand
4. Easy to debuge
5. Divided large program into small ones

Key points

1. Defiend using def keyword.
2. Function name should be meaning ful.
3. Use return to send a value back.

syntax of function

def (function name(handle_on_click)):
    block of code.

To call the function
handle_on_click()
'''

# a = 4
# b = 2
# c = 1

# average = (a + b + c)/3
# print(average)

# a1 = 4
# b2 = 2
# c3 = 1

# average1 = (a1 + b2 + c3)/3
# print(average1)

# def average(a, b, c):
#     d = (a + b + c)/3.0
#     print(d)

# average(1, 3, 5)
# average(3, 6, 8)

# 1. Positional Arguments.# return() funtion
 
def average(a, b, c):
    d = (a + b + c)/3.0
    # print(d)
    return(d)

o1 = average(1, 3, 5)
o2 = average(3, 6, 8)

print(o1)
print(o2)

# 2. Default Argument 

def add(a, b, plus=0):
    x = a + b + plus
    return(x)


# 3. Keyword Arguments

def student(name, age):
    print(f"name: {name}, Age: {age}")


student(age=12 ,name="bob")






# for practice of function there are some examples  


def prince():
    print("person who is seating in front of you is called by prince kumar")

prince()
prince()
prince()
prince()
prince()

def addition(a,b):  # parameter    
    print(a+b)

    
addition(12,23) # Arguments(args)
addition(23,56) 

def multi(a=5,b=6):
    print(a*b)
    
multi(7,2)


def user(name = 'guest'):
    print(f"Good mrg {name}")
    
    
user('chhaya')

def power(num):
    return num*num


print(power(10))    


def powerr(num):
    print(num/num)
    
powerr(10)
    
    
def even(num=2):
    if num%2==0:
        print("It is even !")
    else:
        print("It is odd !")
        
even()





def add(a,b):
    return a + b

c = add(3, 5)
print(c)

# 2 way

def add(a,b):
    x = a + b
    return x

c = add(3, 5)
print(c)