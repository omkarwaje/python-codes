'''str1="this is a string.\n we are creating it in python."
print(str1)
len1 =len(str1)
str2= "hey dude"
len2= len (str2)
f_str= str1+str2
lenf= len (f_str)
print(len1)
print(len2)
print(lenf)'''
#slicing
'''str= "i am omkar"
ch= str[3]
print(ch)
print(str[1])
print(str[1:len(str)])
print(str[1: ])
print(str[:3])
print(str[-4:-1])
print(str.capitalize())
print(str.replace("o" , "a"))
print(str.find("am"))
print(str.count("a"))
print(str.index("k"))'''
#Q1.
'''name=input("enter your name:")
print(len(name))
text= "hi i am omkar"
print(text[1:3])'''
#Q2
'''n2= input("Enter your name:")
print(n2.count(s))'''
'''l=input("Enter the colour of light:")
if(l=="green"):
    print("go")
if(l=="yellow"):
    print("wait")    
elif(l=="red"):
    print("stop")
else:
    print("light is broken!!")'''

'''marks= int(input("Enter your marks:"))
if(marks>=90):
    print("A grade")
elif(marks>=80 and marks<90):
    print("B grade")
elif(marks>=70 and marks<80):
    print("C grade")
else:
    print("LOSSER!!- D grade")    '''
#Q3
'''n=int(input("Enter a number:"))
if(n%2 == 0):
    print("Even")
if(n%2 != 0):
   print("Odd")   '''
#Q4
'''a= int(input("Enter first number:"))
b= int(input("Enter second number:"))
c= int(input("Enter third number:"))
if(a>b):
    if(a>c):
        print("a is greater")
if(b>c):
    if(b>a):    
        print("b is greater")
if(c>a):
    if(c>b):
        print("c is greater")'''
#Q5
n=int(input("Enter the number:"))
if(n%7==0):
    print("the number", n ,"is multiple of 7")
else:
    print("the number", n ,"is not multiple of 7")    
#extra
a= int(input("Enter first number:"))
b= int(input("Enter second number:"))
c= int(input("Enter third number:"))
d= int(input("Enter fourth number:"))
if(a>b and  a>c and a>d):
    print(a, "is greatest")
elif(b>a and b>c and b>d):
    print(b, "is greatest")    
elif(c>a and c>b and c>d):
    print(c, "is the greatest")   
else:
    print(d, "is the greatest")                 
     

    
      
