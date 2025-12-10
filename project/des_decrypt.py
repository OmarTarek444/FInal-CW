from main import *
from des_encrypt import generate_keys , feistel

def des_rounds(b, keys):
    b = permute(b, IP)
    Left, Right = b[:32], b[32:]
 
    for Key in keys:
        Left, Right = Right, xor(Left, feistel(Right, Key))
    final = Right + Left
    return permute(final, FP)

def decrypt_block(b, k):
    k = generate_keys(k)[::-1]
    return des_rounds(b, k)

def decrypt_text(c, k):
    blocks = split_blocks(c)
        
    bits = ""
    for b in blocks:
        bits += decrypt_block(b, k)
    return bits_to_text(bits).rstrip("\x00")