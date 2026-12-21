from nbit_logic_gates import nbit_AND,nbit_OR,nbit_XOR,nbit_NOT

def alu_logic(a,b,opcode):
    if opcode=="00":
        y=nbit_AND(a,b)  ## AND
    
    elif opcode == "01":
        y=nbit_OR(a,b)  ## OR
    
    elif opcode == "10":
        y=nbit_XOR(a,b)  ## XOR
    
    elif opcode == "11":
        y=nbit_NOT(a)  ## NOT A
    
    else:
        raise ValueError("Invalid Opcode")
    return y
    
## Opcodes 
# 00 for AND
# 01 for OR
# 10 for XOR
# 11 for NOT A
        