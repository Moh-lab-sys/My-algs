# Vector L Integer Encoding

def _encode_positive(number):
    """Encode a non-negative integer. Returns (result, steps) for visualization."""
    binary_value = f"{number:032b}"
    result = ""
    k = 0
    steps = []

    while True:
        chunk_start = len(binary_value) - 7 - k
        chunk_end = len(binary_value) - k - 1
        sub_result = ""
        for i in range(chunk_start, chunk_end, 1):
            sub_result += binary_value[i]

        result = sub_result + result

        check_start = len(binary_value) - 7 - k - 6
        check_end = len(binary_value) - 7 - k
        rest_are_all_zeros = True
        for j in range(check_start, check_end):
            if int(binary_value[j]) == 1:
                rest_are_all_zeros = False
                break

        steps.append({
            "k": k,
            "binary": binary_value,
            "chunk_start": chunk_start,
            "chunk_end": chunk_end,
            "chunk": sub_result,
            "check_start": check_start,
            "check_end": check_end,
            "rest_are_all_zeros": rest_are_all_zeros,
            "result": result,
        })

        if rest_are_all_zeros:
            return result, steps
        k += 6


def VLI(number):
    if number < 0:
        return "-" + VLI(-number)
    if number == 0:
        return "0"
    result, _ = _encode_positive(number)
    return result


def _highlight(binary, start, end, left="[", right="]"):
    """Wrap the bit range [start, end) with markers."""
    return binary[:start] + left + binary[start:end] + right + binary[end:]


def visualize_vli(number):
    """Print a step-by-step ASCII visualization of the VLI encoding."""
    print("Vector L Integer Encoding - Visualizer")
    print("=" * 40)

    if number < 0:
        print(f"Input: {number}  (negative -> encode |{number}|, then prefix '-')")
        print()
        encoded = VLI(number)
        print(f"Final encoding: {encoded}")
        return encoded

    if number == 0:
        print("Input: 0")
        print("Zero is encoded directly as: 0")
        return "0"

    result, steps = _encode_positive(number)
    binary = steps[0]["binary"]

    print(f"Input: {number}")
    print(f"Binary (32-bit): {binary}")
    print(f"                 {'MSB':>3}{' ' * 25}{'LSB':>3}")
    print()

    for i, step in enumerate(steps, start=1):
        chunk_start = step["chunk_start"]
        chunk_end = step["chunk_end"]
        check_start = step["check_start"]
        check_end = step["check_end"]

        print(f"Step {i} - extract 6-bit chunk (k={step['k']})")
        print(f"  Bits [{chunk_start}:{chunk_end}): {_highlight(binary, chunk_start, chunk_end)}")
        print(f"  Chunk: {step['chunk']}")
        print(f"  Result so far: {step['result']}")

        if step["rest_are_all_zeros"]:
            print(f"  Check bits [{check_start}:{check_end}): all zeros -> stop")
        else:
            check_bits = binary[check_start:check_end]
            print(f"  Check bits [{check_start}:{check_end}): {_highlight(binary, check_start, check_end)}")
            print(f"  Not all zeros -> shift window left by 6 and continue")
        print()

    print(f"Final encoding: {result}")
    print(f"Length: {len(result)} bits  (vs 32 bits fixed-width)")
    return result


if __name__ == "__main__":
    import sys

    n = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    visualize_vli(n)
