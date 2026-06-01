# exception handling is used to control the break of normal flow of operat


#  try:
#      x=int(input('ENter a first numeric value : '))
#      y=int(input('Enter a second numeric value'))
#      z=x/y
#  except ValueError:
#      print("Please enter a numeric value")
#  except ZeroDivisionError:
#      print("Zero cannot divide other number")
#  else:
#      print(z)


def login():
        try:
            username1='user'
            pin1=1234
            username = input('Enter a username: ')
            pin=int(input('ENter a pin'))
            if username!=username1 and pin!=pin1:
                 raise IndexError
            elif username!=username1 :
                raise ValueError
            elif pin!=pin1:
                raise ZeroDivisionError
        except ValueError:
            print("USername didnot match")
            login()
        except ZeroDivisionError:
            print('Invalid')
            login()
        except IndexError:
             print('Kindly check the both fields')
             login()
        else:
            print('Welcome to user dashboard')
        finally:
             print('hello')
login()


# try:
#     even=[2,4,6,8]
#     print(even[5])

# except ZeroDivisionError:
#     print("Zero cannot divide other number")
# except IndexError:
#     print('Index out of bound')