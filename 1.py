class IOString():
    def __init__(self):
        self.str1=""
    def setString(self):
        self.str1=input("plz enter a text: ")
    def printstring(self):
        print(self.str1.upper())
ob=IOString()
ob.setString()
ob.printstring()