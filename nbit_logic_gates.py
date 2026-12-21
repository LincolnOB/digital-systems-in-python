from logic_gates import AND,OR,NOT,XOR,XNOR

def nbit_AND(A,B):
    val=[]
    for a,b in zip(A,B):
        y=AND(int(a),int(b))
        val.append(str(y))
    result=''.join(val)    
    return result

def nbit_OR(A,B):
    val=[]
    for a,b in zip(A,B):
        y=OR(int(a),int(b))
        val.append(str(y))
    result=''.join(val)    
    return result

def nbit_XOR(A,B):
    val=[]
    for a,b in zip(A,B):
        y=XOR(int(a),int(b))
        val.append(str(y))
    result=''.join(val)    
    return result

def nbit_XNOR(A,B):
    val=[]
    for a,b in zip(A,B):
        y=XNOR(int(a),int(b))
        val.append(str(y))
    result=''.join(val)    
    return result

def nbit_NOT(A):
    val=[]
    for a in A:
        y=NOT(int(a))
        val.append(str(y))
    result=''.join(val)    
    return result

