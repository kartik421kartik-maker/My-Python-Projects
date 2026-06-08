import random
count=3
ans='y'
win=False
print ("Guess what number computer generated between 20-30")
print ("Total 3 chances are there ")
print("--------------------------------------------------")
while ans=='y':
    num1 = random.randint(20,22)
    print("Chance Remaining :",count)
    guess = int(input("Enter your answer :"))
    if num1 == guess:
        print("Congratulation! you guessed it right")
        win=True
    else:
        print("Wrong!")
        count-=1
        if count==0:
            print("Oops! You lost all your chances ")
            print("Number was :",num1)
    if win==True or count==0:
        ans=input("Play Again?")
        if ans=='y':
            count=3
            win=False

import random

v=[10,20,30,40,50,60,70,80];
b=random.randint(1,3)
l=random.randint(b,4)
for i in range(b,l+1):
    print(v[i],"-",end="\n")
    


import random
p=1+random.randint(0,2)
c=["blue","pink","green ","red"]
for i in  range(1,p+1):
    for j in range(i+1):
        print(c[j],end=" ")
              
    print()
    break


import random
operators = ['+','*','-']
error = 0
score = 0
print("############# WELCOME TO SIMPLE CALCULATION GAME #############*#*")
print("Rule: +4 for correct answer, 2 for wrong answer ")
for i in range (5):
    print("*"*50)
    n1 = random.randrange (1,100)
    n2= random.randrange (1,100)
    i = random.randrange (0,3)
    op = operators[i]
    result = 0
    if op=='+':
        result = n1 + n2
    elif op=='-':
        if n1<n2:
            n1, n2=n2,n1
            result = n1 - n2
    elif op=='*': # This line in the original image says op=='+' again which is likely a typo in the original
        result = n1 *n2
    print(n1,op, n2, '=')
    ask = int(input())
    if ask == result:
        score+=4
    else:
        score-=2
    print("*"*50)
print("## YOU SCORED : ",score, " ##")
