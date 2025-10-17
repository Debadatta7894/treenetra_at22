# str1 = "python is very easy and simple "
# l1 = str1.split()
# print(l1)
# print(type(l1))
# l2 = " ".join(l1)
# print(l2)
#
# str1 = "python is very easy and simple"
# reversed = " ".join(str1.split()[::-1])
# print(reversed)
from os import remove

# str1 = "python is very easy and simple"
# Reversed =(str1.split()[::-1])
# print(Reversed)


# str1='simple and easy is python'
# rev=(str1[::-1])
# print(rev)
#
# result = ' '.join(str1[::-1].split()[::-1])
# print(result)
#
# str1 = "simple and easy is python"
#
# result = " ".join(str1[::-1].split()[::-1])
# print(result)
#
# str1 = "simple and easy is python"
#
# result = " ".join(str1[::-1].split()[::-1])
# print(result)

# nest_tup = (1,2,(3,4,(5,6),7))
# print(nest_tup[2][2][1])

# tup = (1,2,3,4,5)
# L = list(tup)
# print(L)
#
# lit = [1,2,3,4,5]
# T = tuple(lit)
# print(T)
#
#
# s = ("python","litu")
# str = " ".join(s)
# print(str)


# s = "you r very good in python"
# l1 = s.split()
# l = "-".join(l1)
# print(l)

# a,b,c = 68,"litu",98.6
# print(a,b,c)
# print(a)
# print(b)
# print(c)


# x=y=z = 10
# print(x,y,z)
# print(x)
# print(y)
# print(z)

# text ="Hello world"
# print(text[-6:-2])
# print(text[1:8:2])

# s= {1,2,8,4,6,23,45,78,98}
# print(s)

s1 = {2,9,5,23,3,1,3,23}

# l= [2,4,2,5,2]
# s2 = set(l)
# print(s2)
# print(type(s2))
#
# s1.add(11)
# print(s1)
#
# s1.remove(11)
# print(s1)
#
# s1.discard(11)
# print(s1)
#
# s1.discard(10)
# print(s1)

# s3 = s1.copy()
# print(s3)
# s1.clear()
# print(s1)

# x= {1,2,3,4}
# y = {1,2,3,4,5,6}
# print(y.issubset(y))
# print(x.issuperset(y))
# print(x.union(y))
# print(x.intersection(y))
# x= {1,2,3,4,8,9}
# y = {1,2,3,4,5,6}
# print(y.difference(x))

# x.intersection_update(y)
# print(x)
# print(y)

# x.difference_update(y)
# print(x)
# print(y)

# print(x.symmetric_difference(y))

# x.symmetric_difference_update(y)
# print(x)
# print(y)



# s = " hello "
# print(s.strip())

# s="!!!hello!!!"
# print(s.rstrip('!'))

# s = "Python"
# print(s.isalpha())
#
# s = "12345"
# print(s.isnumeric())
#
# s = "12345"
# print(s.isdigit())


# L1=[10,20]
# L2=[30,40]
# L3=['python',2.5]
# L4=L1+L2+L3
# print(L4)
#
# L1=[10,20,30]
# L2=L1*3
# print(L2)
#
# L1=[10,20,30,'good']
# print(len(L1))


# l1=[10,20,30]
# l1.append([0,1,2])
# print(l1)
#
#
# li1=[10,20,30,40,50]
# li1.insert(3,[0,1,2])
# print(li1)

# l1=[10,20,30,40,50]
# l1.remove(20)
# print(l1)


# List1 = [10,'python',5.5]
# List2 = [20,30,'world',False]
# List3 = [1,True,5,'Java']
# Nested=[List1,List2,List3]
# print(Nested)
#
# print(Nested[0])
# print(Nested[0][2])
# print(Nested[2][0])
# print(Nested[-2][3])



# Str1='Python is very simple and easy'
# List1=Str1.split()
# print(List1)

# L1 = ['python','is','very','easy']
# Str1= " ".join(L1)
# print(Str1)


# a=10
# b=20
# c = True
# d = 'PY'
# list1 = [a, b, c,d]
# print (list1)


# Lst=[10,20,'python',True]
# print (type (Lst))
# a,b,c,d = Lst
# print (a)
# print (b)
# print (c)
# print(d)
# type (d)

# Tup = tuple([10,20,30,40])
# print(Tup)


# Tup=10,20,'python',40,'java'
# print(Tup)


# T1=(10,20,30,40,False,'c',5.5,90)
# print(T1[0:4])
# print(T1[2:5])
# print(T1[1:6])
# print(T1[-5:-2])

# T1=(10,20,30)
# T2=(50,60,False)
# T3=T1+T2
# print(T3)

# tup=(1,2,3)
# print(all(tup))

# d1 = {}
# d1['name'] = 'litu'
# d1['age'] = 24
# d1['email'] = 'litu@gmail.com'
# print(d1)

# dic1 = dict([('a',10),('b',11),('c',12),('d',13)])
# print(dic1)
# print(dic1['d'])

# d1 = {'name':"litu","age":23}
# d1['email']="litu@gmail.com"
# print(d1)
# print(d1.keys())
# print(d1.values())
# print(d1.items())
# d = d1.copy()
# print(d)

# d1 = {'name':"litu","age":23,'num':12}
# d1.pop('age')
# print(d1)

# d1.popitem()
# print(d1)

# del d1['name']
# print(d1)

# d1.clear()
# print(d1)


# d = {'name':"debu","age":24,'num':12}
# print(d.get('name'))

# s=  'kanatra movie is awesome'
# s1 =s.split()
# s2= '*'.join(s1)
# print(s2)

# s2 = 'python developer'
#
# s = s2.replace(' ','')
# print(s)

# s1 = '!!!python developer'
#
# s = s1.lstrip('!')
# print(s)

# T=(4,5,6)
# print(any(T))
# T1=(1,2,3,0,False)
# print(any(T1))
# T2=(0,False,0,False)
# print(T2)
# 
# Tup = (1,2,3,4,'a',5,False)
# print(len(Tup))


# T=(80,30,90,20,5,100,45)
# print(type(T))
# print(sorted(T))

# lst=(2,5,4,9,11)
# print(sum(lst))

# t = (1, 2, 3, 4)
# del t(4)
# print(t)

# nest_tup = (1,2,(3,4,(5,6)),7)
# print(nest_tup) #(1,2,(3,4,(5,6)),7)
# print(nest_tup[2][2][1]) # 6

# tup = ('a','b','c')
# str1 = ' '.join(tup)
# print(str1)
#
# str1 = 'python is very easy'
# Tup = tuple(str1)
# print(Tup)


# A=10
# B=20
# C='python'
# Tup = (A,B,C)
# print(Tup)

# tup = (1,2,3,4)
# a,b,c,d = tup
# print(a)
# print(b)
# print(c)
# print(d)

# s = {1, 5, 8}
# print(s)
# s={1,2,3,4,5}
# s.discard(5)
# print(s)

# x={1,2,3}
# y={1,2,3,4,5}
# x.issuperset(y)
# print(y)

# s={1,2,3,4,5}
# s1={4,5,6,7,8}
# s3 = s.intersection(s1)
# print(s3)

# S={1,2,3,4,5}
# S1={1,2,3,6,7}
# s2 =S1.difference(S)
# print(s2)


# s={1,2,3,4,5}
# s1={1,2,3,6,7}
# s.intersection_update(s1)
# print(s)
# print(s1)

# S={1,2,3,4,5}
# S1={1,2,3,6,7}
# s2 =S.symmetric_difference(S1)
# print(s2)

# s={1,2,3,4,5}
# s1={1,2,3,6,7}
#
# s.symmetric_difference_update(s1)
# print(s)
# print(s1)

# Dic1={}
# Dic1['a']=10
# Dic1['b']=20
# Dic1['c']=50
# print(Dic1)

# Dic1 = dict([('a',10),('b',20),('c',30)])
# print(Dic1)

# D={'name':'Hari','city':'Puri','age':30}
# D.popitem()
# print(D)

# dic1 = {1:'python',2:'Java',3:'c',4:'Ruby'}
# dic2={1:'HTML',2:'CSS',3:'JavaScript'}
# dic1.update(dic2)
# print(dic1)

# s = "python programming"
# print(s.count('p'))
#
# lst1 = ['python','is','fun']
# lst2 = ' '.join(lst1)
# print(lst2)
#
# ind = [10,20,30,40]
# ind.insert(2,25)
# print(ind)
#
#
# num = [10,20,30,40,30]
# num.remove(30)
# print(num)
#
# nume = [1,2,3,4,5]
# nume.reverse()
# print(nume)
#
#
# l1 = [1,2,3]
# l2 = [4,5,6]
# l1.extend(l2)
# print(l1)
#
#
# list1 = {10,20,30}
# list1.clear()
# print(list1)
#
# s ={1,2,3,4}
# s.remove(3)
# print(s)
#
#
# A = {10,20,30}
# B = {20,30,40}
# res = A.intersection(B)
# print(res)
#
# a = {1,2,3,4}
# b = {3,4,5}
# res1 = a.difference(b)
# print(res1)
#
# d = {'a':1,'b':2}
# d['c'] = 3
# print(d)
#
# e = {'a':1,'b':2,'c':3}
# e.pop('b')
# print(e)
#
# d = {'x':1,'y':2}
# print(d.keys())
#
#
# x = {'name' : 'Ravi','age' : 20,'city':'Delhi'}
# x.popitem()
# print(x)
#
# ke1 = ['a','b','c']
# val1 = [1,2,3]
# resu = dict(zip(ke1,val1))
# print(resu)
#
#
# my_list = [1,2,3,4,5,6,4,2]
#
# unq = list(set(my_list))
# print(unq)

# s = 'python'
# result = 'y' in s
# print(result)

# a = 10
# b = 1
# res = a is not b
# print(res)
# age = int(input('Enter your age: ',))
# if age >= 18:
#    print('true')
# else:
#     print('false')

# age = eval(input('Enter your age: ',))
# if age > 25:
#    print('10 lpa')

# a = eval(input('Enter your a number : ',))
# b = eval(input('Enter your a number: ',))
#
# if a > b:
#    print('true')

# num1 = eval(input('Enter your a 1st number : ',))
# num2 = eval(input('Enter your a 2nd number: ',))
#
# if num1 > num2:
#    print('num1 is greater tahn num2')
# else :
#    print('num2 is greater tahn num1')

# marks = eval(input('Enter your a 1st number : ', ))
#
# if marks >= 40:
#        print('pass')
# else:
#        print('not pass')



# str1 = (input('Enter something: ', ))
# if len(str1) >= 5:
#     print(str1.upper())
# else:
#     print(str1.lower())



# num1 = eval(input('Enter something: '))
#
# if num1 % 2 == 0:
#     print('even')
# else:
#     print('odd')


# num1 = eval(input('Enter something: '))
#
# if (num1 % 3  and num1 % 5) == 0:
#     print('Fizzbuzz')
# else:
#     print('Fizz')


# num = int(input("Enter a number: "))
#
# if (num % 7  and num % 2) == 0:
#     print("divisible by 7 and even.")
# else:
#     print("divisible by 7 and even.")





# ch = input("Enter a letter: ")
# ch1  = ['a', 'e', 'i', 'o', 'u']
# if ch.lower() in ch1:
#     print(" vowel word" )
# else:
#     print("not a vowel word")











# 1. Check if a string is palindrome or not.


# 2. Replace all spaces in a string with “_”
# str1 = input("Enter a string :")
# ret = str1.replace(' ','_')
# print(ret)

# 3. Find the first and last character of a string.
# text = input("Enter the text: ")
# print("first ",text[0])
# print("first ",text[-1])

# 4. Count how many times a specific word appears in a sentence.
# text = input("Enter the text: ")
# print(text.count("p"))

# 5. Check if a string contains only alphabet characters.
# text = input("Enter the text: ")
# if text.isalpha() == True:
#     print("The text is alpha")

# 6. Find the largest and smallest number in a list.
# lst1 = [10,20,30,5]
# print(max(lst1))
# print(min(lst1))


# numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
#
# print("Largest number:", max(numbers))
# print("Smallest number:", min(numbers))

# 7. Find the second highest number in a list.
# lst1 = [10,20,30,5]
# lst1.sort()
# list = set(lst1)
# print(lst1[-2])

# 8. Check if a list is sorted in ascending order.
# ls1 = [10,48,29,56,3,64]
# if ls1 == sorted(ls1):
#     print("True")
# else:
#     print("False")

# 9. Check if a value exists in a tuple.
# tpl = (10, 48, 29, 56, 3, 64)
# num = int(input("Enter a value to check: "))
# print(num in tpl)

# 10. Convert a tuple to a list and add a new element.
# tpl = (10, 20, 30)
# lst = list(tpl)
# num1 = int(input("Enter number :"))
# lst.append(num1)
# print(lst)

# 11. Find the sum of all numbers in a tuple.
# tpl = (10, 20, 30)
# print(sum(tpl))

# 12. Create a nested tuple and access inner values.


# 13. Convert a tuple of strings into one single string.
# t = ("Hello", "World", "Python")
# word = " ".join(t)
# print(word)

# 14. Find the maximum and minimum value in a tuple.
# tpl = (10, 20, 30)
# print(max(tpl))
# print(min(tpl))




# mark = int(input("My marks: "))
#
# if mark >=80:
#     print("A")
# elif mark >=70:
#     print("B")
# elif mark >=60:
#     print("C")
# else:
#     print("NOT pass")

# light = input("Enter :")
#
# if light == "Red":
#     print("Stop")
# elif light == "Green":
#     print("GO")
# elif light == "yellow":
#     print("ready")
# else:
#     print("Invalid")


# a = input("Enter :")
# b = input("Enter :")
# c = input("Enter :")
#
# if (a > b and a > c):
#     print("A is greater than B and C")
# elif (b > a and b > c):
#     print("B is greater than C and A")
# elif (c > a and c > b):
#     print("C is greater than A and B")
# else:
#     print("Invalid")


# num = int(input("Enter a number: "))
# if num%2==0 and num%3==0:
#         print("Divisible by 2 and 3")
# elif num%2==0:
#     print("Divisible by 2")
# elif num%3==0:
#     print("Divisible by 3")
# else:
#     print("NOT divisible by 2 and 3")


# charcter_type = (input("enter the special charcter"))
# st = charcter_type.isalpha()
# st1 = 0123456789
# if charcter_type == ('aeiouAEIOU'):
#     print("the type is vowel type")
# elif charcter_type == st:
#     print("the type is consonant")
# elif charcter_type == st1:
#     print("the type is digit type")


# num = -1
# if num > 0:
#     print ('+ve')
#     if num % 2 == 0:
#         print('Even')
# else:
#     print('not matched the condition')


# user = input('Enter user name :')
# password = int(input('Enter password :'))
#
# if user == "admin":
#     if password  == 1234:
#      print ('login success')
#     else:
#      print('Wrong password')
# else:
#     print('Wrong Username')


# unit = int(input('Enter number of units : '))
#
#
# if unit <= 50 :
#     print(unit * 2)
# else:
#     if unit >= 50 and unit <= 100 :
#       print( (50 * 2) + (unit - 50) * 3)
#     else:
#         print ((50 * 2) + (50  * 3) + (unit - 100) * 5)



num = 10
num1 =1

if num > num1:
    print("The number is greater than the number")
else:
    print("The number is less than the number")




















