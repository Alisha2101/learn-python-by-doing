class Employees:
    def __init__(self,fullname,id):#here self is representing e1 basically
        self.name=fullname
        self.id=id
e1=Employees("karan",101)
print("employee name:",e1.name,"employee id:",e1.id)
e2=Employees("arjun",102)
print("second employee",e2.name,"employee id",e2.id)
#if we aren't using self constructor then python will create itself a default constructor