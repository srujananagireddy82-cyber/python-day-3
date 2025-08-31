"""
the python conditional statements are used in order to
execute a block of code they are of "3" types
1.decision making statements
2.looping/iterative statements
3.jumping/transfer statements
"""

"""
1.decision making statements:
these are used in execute a particular conditions
they are
a.if-block
b.if-else
c.elif
d.nested-if
e.shorthand if else
"""

"""
a.if-block:
the python if block is executed when the condition is True
syntax:
if condition:
    statements
"""
#code
a=10
if a==10:
    print("the if statement is executed..")

"""
b.if-else:
if the condition in "if" statement is failed
the else block is executed
syntax:
if condition:
    statement
else:
    statement
"""
#program for vote eligibility
age=int(input("enter a age"))
if age>=18:
    print("eligible for vote",age)
else:
    print("sorry!! not eligible because your age is",age)
#program for biggest of two numbers
a=int(input("enter a number:"))
b=int(input("enter a number:"))
if a>b:
    print("a is greater:,")
else:
    print("b is greater:,")

"""
c.elif:
when the condition in "if" block failed 
the elif block is executed
syntax:
if condition:
    statements
elif condition:
    statements
else:
    statements
"""
#program checking the userid and password
userid=input("enter your userid..")
password=input("enter your password..")
if userid=="abc123" and password=="ah@123":
    print("welcome to our net banking of aaabank")
elif userid=="aha123" and password=="ha123":
    print("welcome to our net banking of hhhbank")
else:
    print("the userid and password is incorrect..try again!!")
#program for accept the percentage from the user and display
#grade according to the criteria
"""
belowd-25
25 to 45--C
45 to 50--B
50 to 60--B+
60 to 80--A
above 80+--A+
"""
print=int(input("enter your percentage"))
if print<=25:
    print("the grade is D--")
elif print>=25 and print<=45:
    print("the grade is C--")
elif print>=45 and print<=50:
    print("the grade is B--")
elif print>=50 and print<=60:
    print("the grade is B+--")
elif print>=60 and print<=80:
    print("the grade is A--")
elif print>=80:
    print("the grade is A+--")
#PROGRAM for display the week names 
#write a program to display the weeknames by taking input from user
day=int(input("enter your day--"))
if day==1:
    print("sunday")
day=int(input("enter your day--"))
if day==2:
    print("monady")
day=int(input("enter your day--"))
if day==3:
    print("tuesday")
day=int(input("enter your day--"))
if day==4:
    print("wednesday")
day=int(input("enter your day--"))
if day==5:
    print("thursday")
day=int(input("enter your day--"))
if day==6:
    print("friday")   
day=int(input("enter your day--"))
if day==7:
    print("saturday")

#write a program to display the monuments
#according to city given by user 
city=input("enter your city")
if city =="hyderabad":
    print("charminar")
elif city=="mumbai":
    print("gate way of india")
if city =="delhi":
    print("red fort")
elif city=="agra":
    print("tajmahal")
#write a python  program to find whether a number is positiv or not
num=int(input("enter a number:"))
if(num>=0):
    print("the givrn number is positive",num)
else:
    print("the given number is not positive",num)
#write a program to find the biggest of two numbers 
a=int(input("enter a number:"))
b=int(input("enter a number:"))
if a>b:
    print("a is grater:")
else:
    print("b is greater:")
#accept the number of days feom the user calculate the charge for library according to the following 
#till five days:rs 21 day
#six to ten days:rs 31 day
# 11 to 15 days:rs 41/day
#after 15 days :rs 51 day 
num=int (input("enter the days--"))
if num<=5:
    print("the charge is",num*2)
elif num>=6:
    print("the charge is",num*3)
elif num>=11 and num<=15:
    print("the charge is",num*4)
elif num>=15:
    print("the charge is",num*5)
else:
    print("wrong day selected")
#write a program to accept two numbers from user and an operator &perform operaton accordingly 
#num:5
#num:10
#opr:+
#answer:15
num1=int(input("enter a number"))
num2=int(input("enter a number"))
opr=int(input("enter a operator"))
if opr=="+":
    print("the answer:",num1+num2)
elif opr=="-":
    print("the answer:",num1-num2)
elif  opr=="*":
    print("the answer:",num1*num2)
elif opr=="1":
    print("the answer:",num1+num2)
else:
    print("wrong opersator selected")
#writ a program to accept a number from 1 to 12 and display
#name of the month and days in that month like 1 for january and 31 days 
month=int (input("enter the number--1"))
if month ==1:
    print ("january it has 31 days")
elif month ==1:
    print ("february it has 29 days")
elif month ==1:
    print ("march it has 31 days")
elif month ==1:
    print ("april it has 30days")
elif month ==1:
    print ("may it has 31 days")
elif month ==1:
    print ("june it has 30 days")
elif month ==1:
    print ("july it has 31 days")
elif month ==1:
    print ("agust it has 31 days")
elif month ==1:
    print ("september it has 30 days")
elif month ==1:
    print ("october it has 31 days")
elif month ==1:
    print ("november it has 30 days")
elif month ==1:
    print ("december it has 31 days")
else:
    print("wrong month selected")
"""
d.nested-if:
a if within a if is called as nested-if
NOTE:in order to execute inner else outer if
condition must be True
syntax:
if condition:
    outer if statements
    if condition:
        inner if statements
    else:
        inner else statements
else:
    outer else statements
"""
#code
a=10
b=20
c=30
if a==10 and c==30:
    print("the outer if executed..")
    if a==10:
        print("the inner if executed..")
    else:
        print("the inner else executed..")
else:
    print("the outer else executed..")
#program on wether advisories
is_snowing=True
temp=int(input("enter the temperature"))
if is_snowing<10: 
    print("please carry umberella")
    if is_snowing>10:

       print("please carry umberella and jacket")
    else:
       print("enjoy the sunday!!")
else:
    print("u have a great day")
#express delivery 
weight=int(input("enter theweight--"))
if weight==4:
    print("the delivery can be expected with in 24 hrs")
    if weight>5:
        print("need to pay an extra amount for extra weight--")
    else:
        print(" no need to pay ant  extra charge have a great delivery !! --")
else:
    print("need to weight 3-5 business days to expect the delivery ")

"""
e.shorthand if:
writing a if in a line is called shorthand if
syntax: if condition:statements
"""
#code
a=10
if a==10:print(True)


"""
2.looping statements:
looping statements are also known as iterative statements
these statements are used to run a particular condition no.of times
they are broadly divided into a.while b.for
"""
"""
a.while
it executes when the condition is true
syntax:
while condition:
    statement
    exit condition/incrementation
#note: as while is also loop entry control lop it just checks
#condition in the entrance as defualt false is given as condition is execute
"""
#code
i=1
while i<=10:
    print("the value")
    i+=1

"""
3.jumping statements:
these statements are used to control normal execution 
of a program they areb2 types
a.break:
this statements are used to terminate/break the loop
b.continue:
this statements are used to skip current iteration
and run the next iteration
"""
#code
i=0
while i<=10:
    i+=1
    if i==6:
        break
    print(i)

#code
i=0
while i<=9:
    i+=1
    if i==6:
        continue
    print(i)