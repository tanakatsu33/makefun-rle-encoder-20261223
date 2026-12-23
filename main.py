import os
from itertools import groupby


def encode(data):
    """Run-length encode a bytes line of a-z (no line end): aaabbc -> a3b2c1."""
    n = len(data)
    if n == 0:
        return b""
    # Adjacent-duplicate check in C: XOR each byte with its left neighbour.
    # y[0] is the first letter (never 0), so a 0 in y[1:] means a repeat.
    x = int.from_bytes(data, "big")
    y = (x ^ (x >> 8)).to_bytes(n, "big")
    if 0 not in y[1:]:
        # All runs have length 1: interleave letters with b"1" via slicing.
        out = bytearray(2 * n)
        out[0::2] = data
        out[1::2] = b"1" * n
        return out
    return b"".join([bytes((k,)) + b"%d" % len(list(g)) for k, g in groupby(data)])


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    # Strip the line end: LF, CR LF, or none.
    if data.endswith(b"\n"):
        data = data[:-1]
    if data.endswith(b"\r"):
        data = data[:-1]
    out = encode(data)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, os.path.splitext(name)[0] + ".out"), "wb") as f:
        f.write(out)  # two writes avoid copying a large output just to add \n
        f.write(b"\n")


if __name__ == "__main__":
    main()
