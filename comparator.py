from logic_gates import AND, OR, NOT, XOR
################
## COMPARATOR
###############
def comparator(a,b):
    # A = B
    EQ = NOT(XOR(a,b))
    # A > B
    GT = AND(a,(NOT(b)))
    # A < B  
    LT = AND(b,(NOT(a)))
    
    return GT, EQ, LT 

##############################
## FOUR BIT COMPARATOR
###############################
def four_bit(A,B):
    GT=0
    EQ=1
    LT=0
    
    for a,b in zip(A,B):
       g,e,l= comparator(int(a),int(b))
       
       GT=OR(GT,AND(EQ,g))
       LT=OR(LT,AND(EQ,l))
       EQ=AND(EQ,e)    
    return GT,EQ,LT
    
#A="1001"
#B="1101"
#print(four_bit(A,B))

A="1011"
B="1000"

c=[]
for z in B:
    b=NOT(int(z))
    c.append(str(b))
a=''.join(c)
print(a)

r=int(a)+1
print(r)