from logic_gates import AND, OR, NOT, XOR
##################################
## MULTIPLEXERS
##################################

def two_by_1(s,a,b):
    Y = OR(AND(a,NOT(s)), AND(b,s))
    return Y

def four_by_1(s1,s0,a,b,c,d):
    Y0 = two_by_1(s0,a,b)
    Y1 = two_by_1(s0,c,d)
    
    Y = two_by_1(s1,Y0,Y1)
    return Y

def eight_by_1(s2,s1,s0,a,b,c,d,e,f,g,h):
    Y0 = two_by_1(s0,a,b)
    Y1 = two_by_1(s0,c,d)
    Y2 = two_by_1(s0,e,f)
    Y3 = two_by_1(s0,g,h)
    
    Y4 = two_by_1(s1,Y0,Y1)
    Y5 = two_by_1(s1,Y2,Y3)
    
    Y = two_by_1(s2,Y4,Y5)
    return Y

############################################
# DEMULTIPLEXERS
############################################
def one_by_four(a,s1,s0):
    s_0 = NOT(s0)
    s_1 = NOT(s1)
    
    temp0= AND(s_0,s_1)
    y0=AND(temp0,a)
    
    temp1=AND(s_1,s0)
    y1=AND(temp1,a)
    
    temp2=AND(s1,s_0)
    y2=AND(temp2,a)
    
    temp3=AND(s0,s1)
    y3=AND(temp3,a)
    
    return y0,y1,y2,y3

print(one_by_four(0,0,0))