#everything that comes inside quotation
text = 'Welcome to Dursikshya'

print(text)
print(type(text)) #-> to check its type
print(len(text)) #-> to check its length
#indexing
print(text[0])  # indexing start with 0
print(text[0:7])
print(text[:7])
print(text[8:])
print(text[-1]) #negative indexing gives last element

#upper(), lower(), split()
print(text.upper())
print(text.lower())
print(text.split(' '))

price = 10
item_number=12
test = 'This bag price is {} with {}'
print(test.format(item_number, price))