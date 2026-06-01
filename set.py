#set is collection of unordered element which contains only unique values and it is changeable.
user_id ={1,2,3,4,5,1,1,1}
print(user_id)
print(len(user_id))
print(type(user_id))


#add
user_id.add(6)
print(user_id)

#update
student_id={10,11,12,13}
user_id.update(student_id)
print(user_id)

#pop
removed_element=user_id.pop()
print(user_id)
print(removed_element)

#remove
user_id.remove(11)
print(user_id)

newset=user_id.copy()
print(newset)

#clear
newset.clear()
print(newset)

newuser_id=set() #to define empty set
newuser_id.add(1)
newuser_id.add(1)
newuser_id.add(2)
newuser_id.add(4)
print(newuser_id)

listnum=[1,2,3,4,5,6,1,1,1,2,3,3]
print(set(listnum))

