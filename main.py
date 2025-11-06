def make_matrix(key):
    key=key.lower().replace("j","i")
    alpha="abcdefghiklmnopqrstuvwxyz"
    result=""
    for ch in key+alpha:
        if ch not in result:
            result+=ch
    return [list(result[i:i+5]) for i in range(0,25,5)]

def pos(m,ch):
    if ch=="j": ch="i"
    for r in range(5):
        for c in range(5):
            if m[r][c]==ch:
                return r,c
            
def playfair(text,key,mode="enc"):
    m=make_matrix(key)
    step=1 if mode=="enc" else  - 1 
    text=text.lower().replace("j","i")  
    if len (text)%2: text+="x"
    out=""
    for i in range(0,len(text),2):
        a,b=text[i],text[i+1]
        r1,c1=pos(m,a)
        r2,c2=pos(m,b)
        if r1==r2:
            out+=m[r1][(c1+step)%5]+m[r2][(c2+step)%5]
        elif c1==c2:
            out+=m[(r1+step)%5][c1]+m[(r2+step)%5][c2]
        else:
            out+=m[r1][c2]+m[r2][c1]
    return out  
pt="hide the gold in the tree stump"
key="playfair example"
ct=playfair(pt,key,mode="enc")
print("Plaintext:",pt)
print("Key:",key)
print("Ciphertext:",ct)
print("Decrypted:",playfair(ct,key,mode="dec"))