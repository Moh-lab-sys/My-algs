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


def _highlight(binary, start, end, left="[", right="]"):
    return binary[:start] + left + binary[start:end] + right + binary[end:]


def visualize_vli(number):
    """Print a step-by-step walkthrough of the VLI encoding."""
    print("Vector L Integer Encoding - Visualizer")
    print("=" * 40)

    if number < 0:
        print(f"Input: {number}  (negative -> encode |{number}|, then prefix '-')")
        print()
        encoded = VLI(-number)
        print(f"Final encoding: -{encoded}")
        return "-" + encoded

    if number == 0:
        print("Input: 0")
        print("Zero is encoded directly as: 0")
        return "0"

    binary_value = f"{number:032b}"
    result = bin(0)
    k = 0
    rest_are_all_zeros = True
    step = 0

    print(f"Input: {number}")
    print(f"Binary (32-bit): {binary_value}")
    print(f"                 {'MSB':>3}{' ' * 25}{'LSB':>3}")
    print()

    while True:
        step += 1
        chunk_start = len(binary_value) - 7 - k
        chunk_end = len(binary_value) - k - 1
        check_start = len(binary_value) - 7 - k - 6
        check_end = len(binary_value) - 7 - k

        sub_result = ""
        for i in range(chunk_start, chunk_end, 1):
            sub_result = sub_result + binary_value[i] + ""
        result = sub_result + result + ""

        print(f"Step {step} - extract 6-bit chunk (k={k})")
        print(f"  Bits [{chunk_start}:{chunk_end}): {_highlight(binary_value, chunk_start, chunk_end)}")
        print(f"  Chunk: {sub_result}")
        print(f"  Result so far: {result}")

        rest_are_all_zeros = True
        for j in range(check_start, check_end):
            bit = int(binary_value[j])
            if bit == 1:
                rest_are_all_zeros = False
                break

        if rest_are_all_zeros:
            print(f"  Check bits [{check_start}:{check_end}): all zeros -> stop")
            print()
            print(f"Final encoding: {result}")
            print(f"Length: {len(result)} chars")
            return result

        print(f"  Check bits [{check_start}:{check_end}): {_highlight(binary_value, check_start, check_end)}")
        print(f"  Not all zeros -> shift window left by 6 and continue")
        print()
        k += 6
        rest_are_all_zeros = True


print(VLI(300))
