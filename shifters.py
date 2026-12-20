## LEFT SHIFTER
def nbit_left_shifter(a):
    val=a[1:]+"0"
    
    return (a[0],val)  ## returns the left shifted value and its carry


## RIGHT SHIFTER
def nbit_right_shifter(a):
    val="0" + a[:-1]
    
    return (a[-1],val)  ## returns the right shifted value and its carry

