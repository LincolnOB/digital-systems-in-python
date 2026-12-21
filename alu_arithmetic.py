from nbit_adder_subtractor import nbit_adder, nbit_subtractor

def alu_arithmetic(a,b,opcode):
    if opcode == "0":
        val=nbit_adder(a,b)
        
    elif opcode=="1":
        val = nbit_subtractor(a,b)
        
    return val
## for the carry of the subtractor 1 means no borrow while 0 means there's a borrow
## all values are in string form not integer
## Opcodes = 0 for addition 1 for subtraction