from main import *

SHIFT_SCHEDULE = [1,1,2,2,2,2,2,2,1,2,2,2,2,2,2,1]
def generate_keys(key):
    key56 = permute(key, PC1)
    X,Y = key56[:28], key56[28:]
    keys = []
    for shift in SHIFT_SCHEDULE:
        X = left_shift(X, shift)
        Y = left_shift(Y, shift)
        keys.append(permute(X + Y, PC2))
    return keys
    
    
def sbox_substitution(b):
    result = ""
    for i in range(8):
        block = b[i*6:(i + 1)*6]
        r = int(block[0] + block[5], 2)
        c = int(block[1:5], 2)
        result += format(SBOX[i][r][c],"04b")
    return result

def feistel(R, K):
    ER = permute(R, E)
    x = xor(ER , K)
    s = sbox_substitution(x)
    return permute(s, P)    

def des_rounds(block, keys):
    block = permute(block, IP)
    L, R = block[:32], block [32:]
 
    for K in keys:
        L, R = R, xor(L, feistel(R, K))         
        f = R + L
    return permute(f, FP)
     
def encrypt_block(block, k):
    keys = generate_keys(k)
    return des_rounds(block, keys)
    
def encrypt_text(text, k):
    
    bits = pad_to_64(text_to_bits(text))
    blocks = split_blocks(bits)
        
    c = ""
    for b in blocks:
        c += encrypt_block(b, k)
    return c