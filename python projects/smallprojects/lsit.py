'''
str=input("enter")
list=str.strip().split(",")
print(list)
list.sort()
a=input("enter")
list.append(a)
print(list)
b=input("enter")
list.append(b)
print(list)
list.pop()
list.remove(list[2])
list.insert(1,"baker")
print(list)'''

stri=input("enter")
lis=list(map(int, stri))
print(lis)
a=int(input())
lis.append(a)
print(lis)
b=int(input())
print(lis)
lis.append(b)
print(max(lis))
print(min(lis))
print(sum(lis))
even_list=[]
odd_list=[]
'''for num in lis:
    if num%2==0:
        even_list.append(num)
    else:
        odd_list.append(num)
        '''
print(x for x in lis if x%2==0)

print(even_list)
print(odd_list)

print()