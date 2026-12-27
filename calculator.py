# Interactive Calculator & Unit Converter

const = {"mile" : 0.621371,
         "pound" : 2.0462,
        }

#input and check
def read_number(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        print("Please enter a number , like 13 , 6.9 .")
        return "ValueError"
#addition
def add(n1, n2 ):
    return n1+n2
#subtraction 
def sub(n1,n2):
    return n1-n2
#Multiplication
def multiply(n1,n2):
    return n1*n2
#Division
def divide(n1,n2):
    try:
        return n1/n2
    except ZeroDivisionError :
        print("Division by Zero \'0\' not possible .")

#conversion from
#Kilometer to mile
def km_to_mile(km):
    return km*const["mile"]
#Mile to Kilometer
def mile_to_km(mile):
    return mile/const["mile"]
#Kilogram to Pound
def kg_to_pound(kg):
    return kg*const["pound"]
#Pound to Kilogram
def pound_to_kg(pound):
    return pound/const["pound"]
#Celsius to Farhenite
def cel_to_far(cel):
    return cel*1.8 +32
#Farhenhite to Celsius
def far_to_cel(far):
    return far*5/9 -32

def main():
    cond = True
    print("Welcome to the calculator")

    while cond:
        print("1) Add a number\n2)Subtract a number\n3)multiply a number\n4)Divide a number\n5) Km to Mile\n6)Mile to Km\n7)Kg to pound\n8)Pound to kg\n9)Cel to Far\n10)Far to Cel\n11)Quit(Enter 11 to quit)")
        try :
            ch =int(input("Enter your choice: "))
            if 1 <= ch <= 11:
                if 1<=ch<=4:
                    a =read_number("Enter a number:")
                    b = read_number("Enter another number:")
                    if "Error" not in a and "Error" not in b:
                        if ch==1:
                            print(add(float(a),float(b)))
                        elif ch==2:
                            print(sub(float(a),float(b)))
                        elif ch==3:
                            print(multiply(float(a),float(b)))
                        elif ch==4:
                            print(divide(float(a),float(b)))
                elif 5<= ch<=10 :
                    a = str(read_number("Enter your unit to be converted:"))
                    if "Error" not in a:
                        if ch==5:
                            print(km_to_mile(float(a)))
                        elif ch==6:
                            print(mile_to_km(float(a)))
                        elif ch==7:
                            print(kg_to_pound(float(a)))
                        elif ch==8:
                            print(pound_to_kg(float(a)))
                        elif ch==9:
                            print(cel_to_far(float(a)))
                        elif ch==10:
                            print(far_to_cel(float(a)))
                    else :
                        pass
                else :
                    cond=False
                    print("Thank you")
            else:
                print("Please enter a valid choice.")
        except ValueError:
            print("Enter a valid Choice between 1 to 11")

if __name__ == "__main__":
    main()
