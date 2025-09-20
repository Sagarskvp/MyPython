#alnum(): Checks for alpha or number

s='kodnest123'          #s="ajbfmb45**"
print(s.isalnum())      #False

print('sagar'.isalpha())    #True
print('sagar123'.isalpha()) #False

print('12'.isdigit()) #True

print('SAGAR'.isupper())  #True
print('sagar'.islower())  #True

print(any([True,False,False])) #True
print(any((False,False,False))) #False

s1=input()
print(any([i.isalnum() for i in s1]))
print(any([i.isalpha() for i in s1]))
print(any([i.isdigit() for i in s1]))
print(any([i.islower() for i in s1]))
print(any([i.isupper() for i in s1]))
