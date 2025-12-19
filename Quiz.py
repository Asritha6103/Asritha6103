Q1=''' Is python case sensitive when dealing with identifier?
a. Yes
b. No
c. Machine Independent
d. None '''

Q2= '''Which of the following is not a Keyword
a. eval
b. assert
c. local
d. pass '''

Q3= ''' Which of the following is floor division?
a. //
b. /
c. %
d. none'''

Q4= '''what is output of 3+6**2?
a. 81
b. 39
c. 78
d. 45 '''

questions={Q1:"a", Q2:"a", Q3:"c", Q4:"b"}
name=input("Enter your name:")
print("Hello", name, "Welcome to Quiz")
score=0
for i,j in questions.items():
     print(i)
     option=input("Do you want to skip this question?(yes/no):")
     if option=='yes':
        continue
     answer=input("Enter your answer(a/b/c/d):")
     if answer==questions[i]:
         print("Yes! you are right, You got a point.")
         score=score+1
         print("Current Score is:", score)
     else:
         print("Ohh shit that's wrong! No points")
         print("Current score is:", score)
print("Final score is:", score)