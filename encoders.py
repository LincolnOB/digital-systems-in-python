from logic_gates import AND, OR, NOT, XOR
#########################
## ENCODERS
#########################
def two_by_1(a,b):
    Y = OR(a,b)
    return Y

def four_by_2(i3,i2,i1,i0):
    Y1 = OR(i3,i2)
    Y0 = OR(i3,i1)
    
    return Y1, Y0

def eight_by_3():
    pass


def sixteen_by_4():
    pass

#################################
## DECODERS
#################################
def dec_two_by_four(s1,s0):
    y0 = AND(NOT(s1),NOT(s0)) 
    y1 = AND(NOT(s1),s0) 
    y2 = AND(NOT(s0),s1)
    y3 = AND(s1,s0) 

    return y0,y1,y2,y3


print(dec_two_by_four(1,1))
    