#Exception
class   InvalidAgeError(Exception):   # Custom Exception
    pass    #we can also pass methods and connstructoors here but i dont really understand that now.
n=(int(input("enter age:")))
if n<18:
    raise  InvalidAgeError("Age must be above 18")
else:
    print("You are Eligible for voting")
# Normal Exception
a=int(input("enter a val"))
try:
    div=n/a
except ZeroDivisionError:
    print("cannot divide with Zero")    
else:
    print(div)
finally:
    print("BYE")    
# Raising multiple exceptions
try:
    t = int(input("Enter a number: "))
    print(10 / t)
except (ValueError,ZeroDivisionError) as e:
    print("❌ Error occurred:", e)
# we can place 2 exceptions in one except block or we can use multiple exception blocks    
    """
except ZeroDivisionError:
    print("cannot divide with Zero")   """    
# When we dont know whats the error we use this custom error
try:
    s = int(input("Enter a number: "))
    print(10 / s)
except Exception as e:
    print("❌ Some error occurred:", e)
    

    

