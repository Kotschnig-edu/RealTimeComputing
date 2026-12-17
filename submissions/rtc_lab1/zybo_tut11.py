# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 100
$comment Dictionary introduction
"""
import time


price_dict = {'apples': 100, 'bananas':70,'oranges': 110}

print(type(price_dict),price_dict)

for key in price_dict:
    print('KEY=',key,'VALUE=',price_dict[key])
    
with open('dict.txt','w') as f:
    f.write(str(price_dict))
    
with open('dict.txt','r') as f:
    loaded_dict = eval(f.read())    

print('loaded dictionary:',loaded_dict)

#==================================================================================================
# TODO: change the dictionary such that the price becomes the key and the fruit becomes the value !
reversed_dict = {}
for key, value in price_dict.items():
    reversed_dict[value] = key
#       save the dictionary to a text file, reload it again and print it out
with open('dict_reversed.txt','w') as f:
    f.write(str(reversed_dict))
    
with open('dict_reversed.txt','r') as f:
    loaded_dict_reversed = eval(f.read())  

print('reversed dictionary:',loaded_dict_reversed)

while True:
    time.sleep(1)