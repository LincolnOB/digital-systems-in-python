from nbit_adder_subtractor import nbit_adder,nbit_subtractor
## INCREMENTER
def nbit_incrementer(a):
    val=nbit_adder(a,b="0"*(len(a)-1)+"1",cin=0)
    
    return val  ## returns a carry and the reuslt

## DECREMENTER
def nbit_decrementer(a):
    val=nbit_subtractor(a,b="0"*(len(a)-1)+"1")
    
    return val   ## returns a carry and the result..if carry is 1 no borrow occured and if its 0 borrow occured
    
