# simple inheritance 
#1
class add:
    def __init__(self):

        self.a = int(input("enter a: "))
        self.b = int(input("enter b: "))
    def sum(self):
        c = self.a + self.b
        print("sum is : ",c)
class sub(add):
    def subt(self):
        d = self.a - self.b
        print("subtraction is: ", d)
t = sub()
t.sum()
t.subt()

#2

class employee:
    def __init__(self):
        
        self.name = input("enter emp name: ")
        self.basic_sal = int(input("enter basic salary: "))
    def display(self):
        print("name is: ",self.name)
        print("basic salary is: ",self.basic_sal)
class manager(employee):
    def __init__(self):
        super().__init__()
        self.bonus = int(input("enter bonus: "))
    def salary(self):
        self.t = self.basic_sal + self.bonus

    def display1(self):
        self.salary()
        print("name is: ",self.name)
        print("basic salary is: ", self.basic_sal)
        print("bonus is : ",self.bonus)
        print("total salary is: ",self.t)
emp = manager()
emp.display1()

# 3
class student:
    def __init__(self):
        self.name = input("enter student name: ")
        self.roll = int(input("enter student roll no: "))
        self.cname = input("enter student course name: ")
class exam(student):
    def __init__(self):
        super().__init__()
        self.m1 = int(input("enter student marks1: "))
        self.m2 = int(input("enter student marks2: "))
        self.m3 = int(input("enter student marks3: "))
        self.m4 = int(input("enter student marks4: "))
        self.m5 = int(input("enter student marks5: "))
    def marks(self):
        self.total_marks = self.m1+self.m2+self.m3+self.m4+self.m5
        self.per = (self.total_marks / 500)*100
    def show(self):
        print("name is: ",self.name)
        print("roll no is: ", self.roll)
        print("course name is: ",self.cname)
        print("result is: ", self.per)
d = exam()
d.marks()
d.show()

# 4
class bankaccount:
    def __init__(self):
        self.name = input("enter acc holder name: ")
        self.bal = int(input("enter acc balance: "))
    def display(self):
        print("Name is: ",self.name)
        print("Balance is: ",self.bal)
class savingsaccount(bankaccount):
    def __init__(self):
        super().__init__()
    def depositamt(self):

        self.deposit= int(input("enter depsoit amt: "))
        self.bal = self.bal+self.deposit
        print("deposited successfullly!, and avlaible balance is: ", self.bal)
    def withdrawamt(self):
        self.withdraw = int(input("enter withdraw amt: "))
        if self.withdraw < self.bal:
            self.bal = self.bal - self.withdraw
            print("withdraw successfully! , and avl bal is : ", self.bal)
        else:
            print("insufficient balance!")
s = savingsaccount()
s.depositamt()
s.withdrawamt()

# 5
class shopping:
    def __init__(self):
        self.name = input("enter customer name: ")
        self.pname = input("enter product name: ")
        self.price = int(input("enter product price: "))
class discount(shopping):
    def __init__(self):
        super().__init__()
        print("name is: ",self.name)
        print("product name is: ",self.pname)
        
    def caldis(self):
        if self.price > 5000:
            self.dis = self.price * 20 /100
            self.price = self.price - self.dis
            print("discount 20% : ",self.price)
        elif self.price > 3000:
            self.dis = 15/100*self.price
            self.price = self.price - self.dis
            print("discount 15% : ",self.price) 
        elif self.price > 1000:
            self.dis = 10/100*self.price
            self.price = self.price - self.dis
            print("discount 10% : ",self.price)
        else:
            print("price: ",self.price)
s = discount()
s.caldis()

#multilevel inheritance
# 1
class person:
    def __init__(self):
        self.name = input("enter patient name: ")
        self.age = int(input("enter patients age : "))
        self.no = int(input("enter contact no: "))
class patients(person):
    def __init__(self):
        super().__init__()
        self.id = int(input("enter patient id: "))
        self.disname = input("enter disease name: ")
        self.hosdays = int(input("enter hospital days: "))
class bill(patients):
    def __init__(self):
        super().__init__()
        self.roomch = int(input("enter room charges: "))
        self.medch = int(input("enter medicine charges: "))
        self.dfees = int(input("enter doctor fees: "))
    def roomcharges(self):
        self.room = self.hosdays *self.roomch
        self.totalbill = self.room +self.medch+self.dfees
        print(" bill is: ",self.totalbill)
        if self.totalbill > 20000:
            self.dis = self.totalbill * 10 /100
            self.totalbill = self.totalbill - self.dis
            print("discount is: ",self.dis)
    
      
    
    def display(self):
        print("name is : ",self.name)
        print("age is: ",self.age)
        print("contact no: ", self.no)
        print("patient id: ",self.id)
        print("disease name: ",self.disname)
        print("final bill is: ",self.totalbill)
b = bill()
b.roomcharges()
b.display()

# 2
class customer:
    def __init__(self):
        self.name=input("enter customer name: ")
        self.id = int(input("enter cust id: "))
        self.no = int(input("enter contact no:"))
class order(customer):

    
    def __init__(self):
        super().__init__()

        self.pname =input("enter product name: ")
        self.price=int(input("enter product price: "))
        self.qty=float(input("enter qty: "))
        self.km=float(input("enter distances in km: "))

class payment(order):
    def __init__(self):
        
           
        super().__init__()
        self.dis = 0
    def prototal(self):
        self.prod = self.price * self.qty
        print("product is: ",self.prod)
        if self.prod > 10000:
            self.dis = self.prod * 20/100

            print("discount is given 20% ,so dis is: ",self.dis)
        elif self.prod > 5000:
                    self.dis = self.prod * 15/100
                    print("discount is given 15% ,so dis is: ",self.dis)
        elif self.prod > 2000:
                    self.dis = self.prod * 10/100
                    print("discount is given 10% ,so dis is: ",self.dis)
        else:
              print("bill is: ",self.prod)
    def delivery(self):
          self.delch = 0
          
          if self.km <= 5:
                self.delch = self.delch + 50
                print("50rs charges for up to 5km:",self.delch)
          elif self.km > 5 and self.km <= 10:
                          self.delch = self.delch+100
                          print("100rs charges for above 5km and up to 10km:",self.delch)
          else:

                 
                 self.delch = self.delch + 200
                 print("200rs charges for above 10km: ",self.delch)
                 
              
      


    def final(self):
          self.finalamt = self.prod - self.dis + self.delch
          print("final amount is: ",self.finalamt)
          if self.finalamt > 15000:
                 print("high value order!")
          else:
                 print("normal order")

p = payment()
p.prototal()
p.delivery()
p.final()

# hierrarchical inheirtance
# 1
class employee:
       def __init__(self):
              self.name = input("enter name of emp: ")
              self.id = int(input("enter emp id: "))
              self.sal = int(input("enter salary:"))
       def display(self):
                     print("name is: ", self.name)
                     print("id is: ",self.id)
                     print("salary is:",self.sal)       
class manager(employee):
       def __init__(self):
              super().__init__()
              self.deptname = input("enter dept name: ")
              self.bonamt = int(input("enter bonus amount: "))
       def cal(self):
              self.cals = self.sal + self.bonamt
              print("salary is ", self.cals)
class developer(employee):
       def __init__(self):
              super().__init__()
              self.lang = input("enter programming langs: ")
              self.all = int(input("enter project allowance: "))
       def dev(self):
              self.cal1 = self.sal+ self.all
              print("dev sal = ", self.cal1)
       
m = manager()
m.display()
m.cal()
d = developer()
d.display()
d.dev()
