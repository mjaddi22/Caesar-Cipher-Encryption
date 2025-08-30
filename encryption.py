import string 


so=input("the message :")
si=int(input("the number"))
def ti(t,b):
 alphapet=string.ascii_lowercase
 al=string.ascii_uppercase
 encryd=""
 for i in t:
    
    if i  in alphapet:
        
    
     o=(alphapet.index(i)+b)%26
    
   
     encryd+=alphapet[o]
    elif i in al:
      
     o=(al.index(i)+b)%26
    
   
     encryd+=al[o]
    else :
       encryd+=i
 print(encryd)    

ti(so,si)
