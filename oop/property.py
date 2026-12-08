class Student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math
        # self.percentage = str(self.phy + self.chem + self.math / 3) + "%"
    
    # def calcPercentage(self):
    #     self.percentage = str(self.phy + self.chem + self.math / 3) + "%"

    @property
    def percentage(self):
        return str((self.phy + self.chem + self.math) / 3) + "%"

stu1 = Student(80, 90, 70)
print(stu1.percentage)  # Output: 80.0%

stu1.phy = 85
print(stu1.percentage)  # Output: 80.0% (percentage is not updated)