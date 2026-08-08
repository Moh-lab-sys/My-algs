# Vector L Integer (VLI) Encoding

A Python implementation of **Vector L Integer Encoding** — a variable-length binary encoding for integers. Instead of storing every number as a fixed 32-bit value, VLI represents an integer as a compact string of 6-bit chunks, using only as many chunks as the value requires.

## Overview

Many systems need to store integers efficiently when values vary widely in magnitude. Fixed-width formats (e.g. always 32 bits) waste space for small numbers. VLI addresses this by:

1. Converting the integer to a 32-bit binary representation.
2. Reading the value in **6-bit segments**, starting from the least significant bits.
3. Stopping once all remaining higher-order bits are zero.

The result is a shorter binary string for small integers and a longer one only when the value needs more bits.

## How It Works

Given a non-negative integer `n`:

| Step | Action |
|------|--------|
| 1 | Convert `n` to a 32-bit binary string (zero-padded). |
| 2 | Extract the current **6-bit chunk** from the right side of the string. |
| 3 | Prepend that chunk to the encoded result. |
| 4 | Check the next 6 bits to the left — if they are all `0`, encoding is complete. |
| 5 | Otherwise, shift the window 6 bits to the left and repeat from step 2. |

**Negative numbers** are encoded by prefixing `-` to the encoding of the absolute value.

**Zero** is encoded as the string `"0"`.

### Example: `VLI(300)`

```
300 in binary (32-bit):  00000000000000000000000100101100
                                              └─ chunk 1 ─┘  →  010110
                                    └─ chunk 2 ─┘              →  000010

VLI(300) = "000010010110"
```

The lower 6 bits (`010110`) are taken first. The next 6 bits to the left (`000010`) contain the remaining significant data. All bits above that are zero, so encoding stops.

## Usage

```python
from VLI import VLI

encoded = VLI(300)
print(encoded)  # 000010010110

print(VLI(0))     # 0
print(VLI(-42))   # -<encoding of 42>
```

Run from this folder:

```bash
cd VLI
python VLI.py        # visualizes encoding for 300
python VLI.py 1024   # visualize any integer
```

### Visualization

`visualize_vli(number)` prints a step-by-step walkthrough: the 32-bit binary, each 6-bit chunk as it is extracted, the running encoded result, and when the algorithm stops.

```python
from VLI import visualize_vli, VLI

visualize_vli(300)
# Step 1 — extract 6-bit chunk ...
# Step 2 — extract 6-bit chunk ...
# Final encoding: 000010010110

print(VLI(300))  # 000010010110
```

## API

### `VLI(number) -> str`

| Parameter | Type | Description |
|-----------|------|-------------|
| `number`  | `int` | The integer to encode (supports negative values). |
| **Returns** | `str` | The VLI-encoded binary string. |

### `visualize_vli(number) -> str`

| Parameter | Type | Description |
|-----------|------|-------------|
| `number`  | `int` | The integer to encode and visualize. |
| **Returns** | `str` | The VLI-encoded binary string (same as `VLI`). Prints steps to stdout. |

## Complexity

| | |
|---|---|
| **Time** | O(number of 6-bit chunks) — at most 6 chunks for a 32-bit input |
| **Space** | O(1) relative to input size; output length is at most 36 characters (6 chunks × 6 bits) |

## Files

```
VLI/
├── VLI.py      # VLI encoding implementation
└── README.md   # This file
```

## Requirements

- Python 3.x
- No external dependencies

## Notes

- The implementation pads all values to 32 bits before encoding, so it is suited for 32-bit integer ranges.
- VLI is related in spirit to other variable-length integer encodings (such as LEB128), but uses fixed 6-bit chunks without continuation flags.
