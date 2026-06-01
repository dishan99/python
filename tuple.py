# to store multiple values and denoted by().it is unchangeable, allow duplicate value and ordered

p_language=('Java','Javascript','Python','PHP','Python')

print(p_language)
print(type(p_language))
print(len(p_language))


#indexing
print(p_language[3])
print(p_language.index('Javascript'))

p_language_list=list(p_language)
print(type(p_language_list))

#to convert into tuple
tuple_p_language=tuple(p_language)
print(type(tuple_p_language))

#to convert into set
set_p_language=set(p_language_list)
print(set_p_language)

#Membership operator-> to check the member in sequence and gives boolean value
# in , not in
print('Python' not in p_language_list)