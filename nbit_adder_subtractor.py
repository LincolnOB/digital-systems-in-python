from adders import full_adder,NOT

##################################
# N-BIT ADDER
#############################

def nbit_adder(a,b,cin=0):
    A=reversed(a)
    B=reversed(b)
    
    carry=cin
    result=[]
    
    for a,b in zip(A,B):
        x=int(a)
        y=int(b)
        s,carry = full_adder(x,y,carry)
        result.append(str(s))
    result.reverse()       
             
    return carry,''.join(result)


#########################################
#N-BIT SUBTRACTOR
#######################################    

# TWO'S COMPLEMENT
def nbit_subtractor(a,b):
    c=[]                    # temporary list to store the inverse bits of B
    for z in (b):
        _b = NOT(int(z))    # _b stands for Not(B) in Digital systems
        c.append(str(_b))    #for every iteration the Not(B) is stored in C
    
    b = ''.join(c)           # i don't need a list I need the values in the list so I convert it into a string
      
    result = nbit_adder(a,b,1)
     
    return result
    
    
