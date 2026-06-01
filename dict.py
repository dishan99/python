#dictionary is used to store multiple values in form of key:value pair

student={
    'fname':'Ram',
    'lname':'Shrestha',
    'age':17

}



print(student.keys())
print(student.values())

#to add items in dictionary
student['education']='SEE'
print(student)
print(student['fname'])
student['hobbies']=['basketball','football','racing']
print(student['hobbies'][1])

#pop()
removed_element=student.pop('education')
print(removed_element)
print(student)

#items()
print(student.items())


#nested dictionary->dictionary inside dictionary

user1 = {'name':{'fname':{'mname':'Ram'}}}
print(user1['name']['fname']['mname'])

marks={}
print(type(marks))

marks['Computer ']=80
marks['Science']=80
marks['Nepali']=80
print(marks)

#update->used combine iterables
student.update(marks)
print(student)

for i,j  in student.items():
    print(i,'=',j)