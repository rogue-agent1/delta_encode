#!/usr/bin/env python3
"""Delta encoding/decoding — zero dependencies."""

def delta_encode(data):
    if not data: return []
    return [data[0]] + [data[i]-data[i-1] for i in range(1, len(data))]

def delta_decode(deltas):
    if not deltas: return []
    result = [deltas[0]]
    for d in deltas[1:]: result.append(result[-1]+d)
    return result

def double_delta_encode(data):
    return delta_encode(delta_encode(data))

def double_delta_decode(dd):
    return delta_decode(delta_decode(dd))

def test():
    data = [100, 102, 105, 103, 110, 115]
    enc = delta_encode(data)
    assert enc == [100, 2, 3, -2, 7, 5]
    dec = delta_decode(enc)
    assert dec == data
    dd = double_delta_encode(data)
    assert double_delta_decode(dd) == data
    # Timestamps benefit from double delta
    timestamps = [1000, 1060, 1120, 1180, 1240]
    dd2 = double_delta_encode(timestamps)
    assert dd2 == [1000, 60, 0, 0, 0]  # constant interval → all zeros after 2nd
    print(f"Delta: {enc}")
    print(f"Double delta of timestamps: {dd2}")
    print("All tests passed!")

if __name__ == "__main__": test()
