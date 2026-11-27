charsDecDict={c:i for i,c in enumerate("0123456789ABCDEF")}

def Hex2Dec(hex:String)->String:
    d=0
    for h in hex:
        d=d*16+charsDecDict[h]
    return str(d)

print(Hex2Dec("12C"))