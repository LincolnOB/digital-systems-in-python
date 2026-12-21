from alu_arithmetic import alu_arithmetic
from alu_logic import alu_logic
from shifters import nbit_left_shifter, nbit_right_shifter

def ALU(A,B,opcode):
    if opcode == "000":
        y=alu_arithmetic(A,B,"0") ## Addition
    
    elif opcode == "001":
        y=alu_arithmetic(A,B,"1") ## Subtraction
    
    elif opcode == "010":
        y=(0,alu_logic(A,B,"00"))  ## AND
    
    elif opcode == "011":
        y=(0,alu_logic(A,B,"01")) ## OR
    
    elif opcode == "100":
        y=(0,alu_logic(A,B,"10"))  ## XOR
    
    elif opcode == "101":
        y=(0,alu_logic(A,B,"11"))  ## NOT A
    
    elif opcode == "110":
        y= nbit_left_shifter(A)  ## LEFT SHIFT A
    
    elif opcode == "111":
        y=nbit_right_shifter(A) ## RIGHT SHIFT A
    
    else:
        raise ValueError("Invalid opcode")   
    return y


## Opcodes
# 000 for Addition
# 001 for Subtraction
# 010 for AND
# 011 for OR
# 100 for XOR
# 101 for NOT A
# 110 for Left shift
# 111 for Right shift

