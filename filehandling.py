#filehandling -> to  manipulating the files.

# newfile = open('text.txt')
# print(newfile)
# print(newfile.read())
# print(newfile.readable()) # to check whether a file is nto read or not
# print(newfile.writable())
# print(newfile.seek(0))
# print(newfile.readlines())
# newfile.close()

# another_file=open('text.txt','r+')
# another_file.write('Programming is Interesting\n')
# another_file.write('Coding is fun')
# print(another_file)
# print(another_file.readable())
# print(another_file.writable())

# print(another_file.read())
# print(another_file.seek(0))
# print(another_file.readlines())
# another_file.close

# write_file = open('text.txt','w+')
# print(write_file)
# print(write_file.readable())
# print(write_file.writable())
# print(write_file.write('My name is Draken'))
# print(write_file.seek(10))
# print(write_file.read())
# print(write_file.seek(10))
# print(write_file.readlines())
# write_file.close()


import os,shutil
# shutil.copy('text.txt','another.txt')
# shutil.move('another.txt','move.txt')
# os.rename('move.txt','rename.txt')
os.remove('rename.txt')








