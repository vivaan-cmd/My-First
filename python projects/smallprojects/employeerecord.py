
class employee:
    def __init__(self,name,salary,increment,time):
        self.salary=salary
        self.name=name
        self.time=time
        self.increment=increment
    
    def createfile(self):
        file=open(f'records.txt','w')
        amount=self.incrementcal()+self.salary
        with open('record.txt','a') as file:
            file.write(f"\n[Name]:{self.name},[Salary]:{self.salary},[amount]:{amount},[time at company]:{self.time}")
       
      
        
        print("file created succesfully")
    
    def incrementcal(self):
        amount=(self.salary * self.time * self.increment)//100
        return amount 
    def addtofile(self):
        amount=self.incrementcal()+self.salary
        with open('record.txt','a') as file:
            file.write(f"\n[Name]:{self.name},[Salary]:{self.salary},[amount]:{amount},[time at company]:{self.time}")
       
      


emp=input("enter the name of the employee")
salary=int(input("enter the salary of the employee"))
increment=int(input("enter the increment percent of the employee"))
time=int(input("enter the time at company"))

emp=employee(emp,salary,increment,time)
emp.createfile()

while True:
    name=input("enter the name of the employee")
    salary=int(input("enter the salary of the employee"))
    increment=int(input("enter the increment percent of the employee"))
    time=int(input("enter the time at company"))

    name=employee(name,salary,increment,time)
    name.addtofile()














