def add(a,b):
    print(a+b)
def sub(a,b):
    print(a-b)   
def prod(a,b):
    print(a*b)
def div(a,b):
    if b==0:
        print("fatal error bro")
    else:
        print(a/b)
print("WELCOME TO HAWAIIAN CALCULATOR.")
num1=int(input("First number: "))   
num2=int(input("Second number: "))
o=input("Enter +,-,* or / :")
if o=="+":
    add(num1,num2)
elif o=="-":
    sub(num1,num2)
elif o=="*":
    prod(num1,num2)
elif o=="/":
    div(num1,num2)
else:
    print("INVALID FORMAT ERR. 412")