##1- Write a Python program to count the number of strings where the string length is 2 or more and the first and last character are same from a given list of strings.
##Example:
##Given List : ['abc', 'xyz', 'aba', '1221']
##Expected Result : 2

L = ['abc','xyz','aba','1221']
j = []

for i in L:
    if len(i)>=2 and i[0] == i[-1]:
        j.append(i)
print (len(j))
