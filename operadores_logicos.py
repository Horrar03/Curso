# == , > ,  >= , <= , <, != (Booleanos( True / False ))
"""
Los operadores logicos siguen las tablas de verdad, es decir, son 
AND
OR 
NOT
"""


num_one = 10
num_two = 20

result = True and True # True
result2 =  True or False # True
result3 = not False # True

print("Operador AND",result,
      "\nOperador OR",result2,
      "\nOperador NOT", result3)

result4 =  not (
    (num_one == num_two and True)
    and (num_one < 100)
    and (num_two < 100)
    or (num_one > 100 and num_two > 200))
print(result4)
