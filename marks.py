math = int(input("Enter math marks: "))
english = int(input("Enter English marks: "))
physics = int(input("Enter physics marks: "))
chemistry = int(input("Enter chemistry marks: "))
biology = int(input("Enter biology marks: "))

avg = (math+english+physics+chemistry+biology)/5
print("Your average is: ", avg)

if avg>=91 and avg<=100 :
    print("Your grade is A1")
elif avg>=81 and avg<=90 :
    print("Your grade is A2")
elif avg>=71 and avg<=80 :
    print("Your grade is B1")
elif avg>=61 and avg<=70 :
    print("Your grade is B2")
elif avg>=51 and avg<=60 :
    print("Your grade is C1")
elif avg>=41 and avg<=50 :
    print("Your grade is C2")
elif avg>=31 and avg<=40 :
    print("Your grade is D")
else :
    print("Your grade is F")