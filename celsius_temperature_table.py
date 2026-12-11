#Stefano Tamayo
#CMP-131
#Week 9
#Lab 1
#Celsius Temp Converter
# 12/10/26
def celsius(Ftemp):
    C=5/9*(Ftemp-32)
    return C

def display(C):
    print("Temperature in celsius is", C)

def main ():
    Ftemp=float(input("Enter temperature in Fahrenheit: "))
    C=celsius(Ftemp)
    display(C)
main()
