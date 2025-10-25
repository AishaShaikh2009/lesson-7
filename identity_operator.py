x = 7
if type(x) is int :
    print("True")
else : 
    print("False")

x = 8.0
if type(x) is not float :
    print("True")
else : 
    print("False")

x = 30
y = 30
if x is y :
    print("x and y are same identity")
y = 40
if x is not y : 
    print("x and y are different identity")