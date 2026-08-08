# Vector L Integer Encoding
print("Vector L Integer Encoding")

def VLI(number):
    if number < 0:
        return "-" + VLI(-number)
    if number == 0:
        return "0"
    binary_value = bin(number)
    binary_value = f"{number:032b}"
    print(binary_value)
    result = bin(0)
    k=0
    rest_are_all_zeros = True

    while(True):
        sub_result = "" # (k+1)th 7-bit chunk 
        for i in range(len(binary_value) - 7 - k, len(binary_value) - k - 1, 1): 
            added_bit = (binary_value[i])
            sub_result = sub_result + added_bit + ""
        result = sub_result + result +"" # adding to new binary

        # print(k) for debugging
        #print(result) for debugging
        for j in range(len(binary_value)- 7 - k - 6, len(binary_value) - 7 - k):
                bit = int(binary_value[j])
                
                if(bit == 1):
                    rest_are_all_zeros = False
                    break
       # print(rest_are_all_zeros) # for debugging
       
        if(rest_are_all_zeros == True):
            return result
        else:
            k+=6
            rest_are_all_zeros = True
            
        

print(VLI(300))
