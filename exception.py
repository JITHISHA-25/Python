# try:
#     x=10/0
#     b=10/2
# except ZeroDivisionError:
#     print("error")  
# else:
#     print("success")      
# finally:
#     print("cleanup")

class InvalidAgeError(Exception):
    pass
def check_age(age):
    if age<18:
        raise InvalidAgeError("age must be 18+")
    print("eligible")
check_age(10)
    
        

    


