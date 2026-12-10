# -*- coding: utf-8 -*-
"""
Created on Tue Mar  9 17:45:39 2021

@author: Net
$list 80
$comment  Nested lists demo
"""
import time,os

wdir = os.getcwd()
print('Current Working Directory:',wdir)

def list_scripts():
    file_list = []
    for file in os.listdir("."):
        size = os.path.getsize(file)
        file_list.append([file,size])
    
    for i,file in enumerate(file_list):
        print('{:4d}\t{}\t{} bytes'.format(i,file[0],file[1]))  
    return file_list

result = list_scripts()

sorted_result = sorted(list_scripts(),reverse = True) 
print('\n---------------------------------------')
print(result)
print('\n---------------------------------------')
print(sorted_result)
print('\n---------------------------------------')
    
#====================================================================================
#  TODO: 1) from the result list, create a list which only contains the file sizes, 

file_size = [i[1] for i in sorted_result]
print(file_size)
#        2) sort this list in ascending order  and print it
file_size.sort()
print(file_size)
#        3) compute and print the sum of all file sizes
sum = 0
for item in file_size:
    sum += item
print(f"Total bytes: {sum}")  

while True:
    time.sleep(1)
    
    