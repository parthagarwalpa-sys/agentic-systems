#write a Python program to print all even numbers from 
#a given list

lst= [1,2,3,4,5,6,7,8,9,10]

new_lst=[x for x in lst if x%2==0]
print(new_lst)
