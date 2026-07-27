import ast
from Utility import *
ans='y'
while(ans=='y'):
    print('1. Join Employee')
    print('2. Attendance')
    print('3. Salary')
    print('4. Exit')
    print('Choice 1..4')
    ch=int(input())
    if(ch==1):
        ans1='y'
        while(ans1=='y'):
            print('1. Add Employee')
            print('2. Update Record')
            print('3. Delete Employee')
            print('4. Exit')
            print('Enter choice 1 to 4')
            ch1=int(input())
            if(ch1==1):
                joinemployee()
            elif(ch1==2):
                updateemployee()
            elif(ch1==3):
                deleteemployee()
            elif(ch1==4):
                break
            print('Continue Employee Menu')
            ans1=input()
    elif(ch==2):
        attendance()
    elif(ch==3):
        calculatesalary()
    elif(ch==4):
        exit()
    print('Continue y/n')
    ans=input()