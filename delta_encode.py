#!/usr/bin/env python3
"""delta_encode - Delta encoding for sequential data."""
import sys
def encode(data):
    if not data: return []
    result=[data[0]]
    for i in range(1,len(data)): result.append(data[i]-data[i-1])
    return result
def decode(deltas):
    if not deltas: return []
    result=[deltas[0]]
    for d in deltas[1:]: result.append(result[-1]+d)
    return result
def encode_xor(data):
    if not data: return []
    result=[data[0]]
    for i in range(1,len(data)): result.append(data[i]^data[i-1])
    return result
def decode_xor(encoded):
    if not encoded: return []
    result=[encoded[0]]
    for x in encoded[1:]: result.append(result[-1]^x)
    return result
if __name__=="__main__":
    data=[100,102,104,103,105,108,107,110,112,115]
    enc=encode(data); dec=decode(enc)
    print(f"Original: {data}"); print(f"Delta encoded: {enc}")
    print(f"Decoded: {dec} (match: {dec==data})")
    savings=sum(abs(x).bit_length() for x in enc)/sum(abs(x).bit_length() for x in data)
    print(f"Bit savings: {1-savings:.0%}")
