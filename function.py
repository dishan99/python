#block of code which is create for reuse.we have to use def 
#positional
#keyword
#default

# def area(a,b,c=10):#parameters
#     print(a)
#     print(c)
#     return a*b
# result = area(b=10,a=5,c=30) #arguments
# print(result)



# def volume(x,y,z):
#     print(x)
#     print(y)
#     return x*y*z
# result1=volume(10,20,30)
# print(result1)



# import math
# square_root=math.sqrt(5)
# print('Square root of the number is',square_root)

# power=pow(2,3)
# print(power)

# def square(num):
#     result2=num*num
#     return result2

# result2=square(5)
# print(result2)


# #*args-> arbitrary arguments

# def add(*args):
#     total=0
#     for i in args:
#         total+=i
#         return total
        
  
    
    


# def add(*num):
#     sum = 0
#     for n in num:
#         sum = sum + n
#     print("Sum:", sum)

# add(3,4,5,6,7)
# add(1,2,3,5,6,7,8)


#**kwargs-> keyword arbitrary arguments
def course(**kwargs):
    for i ,j in kwargs.items():
        print(i,'=',j)
    # print('We are reading', kwargs['class_one'],'again',kwargs['class_two'],'Frontend library =',kwargs['class_three'])

course(class_one='Python',class_two='Javascript',class_three='Django')


#recursion function-> calling itself
# def factorial(n):
#     if n==0:
#         return 1
#     else:
#         return n*factorial(n-1)
# test=factorial(6)
# print(test)

#global variable

# l=int(input('ENter a length = '))#global variable
# w=int(input('Enter a width= '))#local variable


# def area():
#     global area_v #convert local variable into global
#     area_v=l*w #local variable
#     return area_v

# def volume():
#     h=int(input('Enter a height'))
#     volume_v=h*area_v
#     return volume_v

# area_of_subject=area()
# print(area_of_subject)
# volume_of_subject=volume()
# print(volume_of_subject)



# def square(n):
#     print(n)
#     return n**2

# result4=square(3)
# print(result4)

#lambda function is function withoutw name used for only one time or instant use

x=lambda a,b:a*b
print(x(10,2))





