import ast
from pathlib import Path
from datetime import *
def joinemployee():
    filename=Path("Employee.txt")
    if filename.is_file():
        with open(filename,'r') as file:
            data=file.readlines()
        recordno=len(data)
        empno=recordno+1
        ename=input('Employee Name ')
        salary=float(input('Employee Salary '))
        dt=datetime.now()
        tdate=str(dt.day)+"-"+str(dt.month)+"-"+str(dt.year)
        mobile=input('Mobile No ')

        elist=[empno,ename,salary,tdate,mobile]
        with open(filename,'a+') as file:
            file.write(str(elist)+'\n')
            print('Thanks to joining Your Employee No is ',empno)
    else:
        empno=1
        ename=input('Employee Name ')
        salary=float(input('Employee Salary '))
        dt=datetime.now()
        tdate=str(dt.day)+"-"+str(dt.month)+"-"+str(dt.year)
        mobile=input('Mobile No ')

        elist=[empno,ename,salary,tdate,mobile]
        with open(filename,'a+') as file:
            file.write(str(elist)+'\n')
            print('Thanks to joining Your Employee No is ',empno) 

def updateemployee():
    flag=1
    with open('Employee.txt','r') as rfile:
        allemp=rfile.readlines()
    # print(allemp)
    print('Enter Employee No to Update')
    eno=int(input())
    for data in allemp:
        index=allemp.index(data)
        elist=ast.literal_eval(data)
        if(elist[0]==eno):
            ename=input('New Name ')
            emobile=input('New Mobile No ')
            elist[1]=ename
            elist[4]=emobile
            allemp[index]=str(elist)+'\n'
            flag=0
    with open('Employee.txt','w') as file:
        for xdata in allemp:
            file.write(xdata)
    if flag==1:
        print('Record Not Found')
    else:
        print('Record Modified')
    
def deleteemployee():
    flag=1
    with open('Employee.txt','r') as rfile:
        allemp=rfile.readlines()
    eno=int(input('Employee No to Delete '))
    for data in allemp:
        index=allemp.index(data)
        elist=ast.literal_eval(data)
        if(elist[0]==eno):
            flag=0
            del allemp[index]
    with open('Employee.txt','w') as dfile:
        for xdata in allemp:
            dfile.write(xdata)
    if(flag==0):
        print('Employee Data Removed')
    else:
        print('Record or Employee No not found')

def attendance():
    print('Choose 1 for In-Time and 2 for Out-Time')
    ch=int(input())
    if ch==1:
        print('Employee No ')
        eno=int(input())
        with open('Employee.txt','r') as file:
            alldata=file.readlines()
        for xdata in alldata:
            elist=ast.literal_eval(xdata)
            if(elist[0]==eno):
                dt=datetime.now()
                tdate=str(dt.day)+"-"+str(dt.month)+"-"+str(dt.year)
                ctime=str(dt.hour)+":"+str(dt.minute)+":"+str(dt.second)
                alist=[eno,tdate,ctime,'Null']
        with open('Attendance.txt','a+') as afile:
            afile.write(str(alist)+'\n')
            print('Good Morning')
    elif(ch==2):
        print('Employee No')
        eno=int(input())
        with open('Attendance.txt','r') as rfile:
            alldata=rfile.readlines()

        dt=datetime.now()
        tdate=str(dt.day)+"-"+str(dt.month)+"-"+str(dt.year)#27-07-2026

        ctime=str(dt.hour)+":"+str(dt.minute)+":"+str(dt.second)#10:13:45
        for data in alldata:
            index=alldata.index(data)
            elist=ast.literal_eval(data)
            if(elist[0]==eno and elist[1]==tdate):
                elist[3]=ctime
                elist=str(elist)+'\n'
                alldata[index]=elist
                print('good Evening')
        with open('Attendance.txt','w') as wfile:
            for data in alldata:
                wfile.write(data)

def calculatesalary():
    print("Employee no")
    eno=int(input())
    dyear={"jan":1,"feb":2,"mar":3,"apr":4,"may":5,"jun":6,"jul":7,"aug":8,"sep":9,"oct":10,"nov":11,"dec":12}
    print('month')
    month=input().capitalize()
    monthno=dyear[month]
    with open('Attendance.txt','r') as file:
        alldata=file.readline()
    employee=[]
    for data in alldata:
        elist=ast.literal_eval(data)

        if(elist[0]==eno):
            cdata=elist[1].split("-")
            if int(cdata[1])==monthno:
               employee.append(elist)
    with open('Employee.txt') as efile:
        empdata=efile.readlines()
    for xdata in empdata:
        xdata=ast.literal_eval(xdata)
        if(xdata[0]==eno):
            basic_sal=xdata[2]
            current_sal=basic_sal//26*len(employee)
            sal=[eno,monthno,basic_sal,current_sal]
            with open('Salary.txt','a+') as afile:
                afile.write(str(sal)+'/n')

