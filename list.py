#list is used to store multiple value which is denoted by[]
# It is changeable , structured and contain duplicate value

p_language=['Javascript','Python','Java','C']

print(type(p_language))
print(p_language)
print(len(p_language))

print(p_language[2])
print(p_language.index('C'))
p_language.append('Golang') #add the element in the list from the last index
print(p_language)


#pop -> remove item from the last index of the list by default and also remove item from given index as well as return the value
removed_element = p_language.pop(2)
print(p_language)
print(removed_element)

p_language.insert(2,'R')
print(p_language)

p_language.append('Python')
print(p_language)


print(p_language.count('Python'))


s_language = ['HTML','CSS']
p_language.extend(s_language)
print(p_language)

#sort()-> arrange items in ascending order
p_language.sort()
print(p_language)


p_language.sort(reverse=True)
print(p_language)


#reverse()-> just reverse the list

# p_language.reverse()
# print(p_language)

copy_element=p_language.copy()
print(copy_element)

copy_element.clear()
print(copy_element)
