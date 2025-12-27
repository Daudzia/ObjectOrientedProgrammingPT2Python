class IOString():
    def __init__(self):
        self.str1 = ""
    def getString(self):
        self.str1 = input("Enter String: ")
    def printString(self):
        print("Result is :",self.str1.upper())

ob = IOString()
ob.getString()
ob.printString()

ob2 = IOString()
ob2.getString()
ob2.printString()
