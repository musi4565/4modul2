#1
tuple = (10, 20, 30, 40, 50)
print(tuple[0])
print(tuple[2]) 
#2
text = (10, 20, 30, 40, 50)
print(text.index(20)) 
#3
text = {10, 20, 30, 40, 50}
text1 =int(input("Setga element qoshing:"))
text.add(text1)
print(text)    
4
son = {1, 2, 3, 4, 5}
son1 = {4, 5, 6, 7, 8}
son2 = son.intersection(son1)
print( son)  
son3 = son.difference(son1)
son4 = son1.difference(son)
print( son3)
print(son4) 
#5
set={1,2,3,4,5,6,3,3,5,4,3,2,3,9,9,3,0,4,3,3,2,5}
print(set)