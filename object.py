class Room:  #blueprint
    l=int(input('Enter a length : '))  #attribute
    b=int(input('ENter a breadth : '))
    h=int(input('ENter a height'))

    def __init__(self,num,num1):
        self.num = num
        self.num1 = num1
        self.addition = self.num+self.num1

       

    def area(self):
        return self.l*self.b
    
    def volume(self):
        return self.l*self.b*self.h
    
room=Room(4,5) #object
print(room.addition)
print(room.area())#method
print(room.volume())