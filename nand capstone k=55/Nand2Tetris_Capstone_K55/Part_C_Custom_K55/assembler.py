"""Hack assembler used in Part B."""
import sys
from pathlib import Path

DEST={"":"000","M":"001","D":"010","MD":"011","A":"100","AM":"101","AD":"110","AMD":"111"}
JUMP={"":"000","JGT":"001","JEQ":"010","JGE":"011","JLT":"100","JNE":"101","JLE":"110","JMP":"111"}
COMP={"0":"0101010","1":"0111111","-1":"0111010","D":"0001100","A":"0110000",
"!D":"0001101","!A":"0110001","-D":"0001111","-A":"0110011","D+1":"0011111","A+1":"0110111",
"D-1":"0001110","A-1":"0110010","D+A":"0000010","D-A":"0010011","A-D":"0000111",
"D&A":"0000000","D|A":"0010101","M":"1110000","!M":"1110001","-M":"1110011",
"M+1":"1110111","M-1":"1110010","D+M":"1000010","D-M":"1010011","M-D":"1000111",
"D&M":"1000000","D|M":"1010101"}
SYMS={"SP":0,"LCL":1,"ARG":2,"THIS":3,"THAT":4,**{f"R{i}":i for i in range(16)},"SCREEN":16384,"KBD":24576}

def assemble(text):
    lines=[x.split("//")[0].strip() for x in text.splitlines()]
    lines=[x for x in lines if x]
    table=dict(SYMS); pc=0
    for x in lines:
        if x.startswith("("): table[x[1:-1]]=pc
        else: pc+=1
    var=16; out=[]
    for x in lines:
        if x.startswith("("): continue
        if x.startswith("@"):
            s=x[1:]
            if not s.isdigit():
                if s not in table: table[s]=var; var+=1
                n=table[s]
            else: n=int(s)
            out.append(f"{n:016b}")
        else:
            d=""; j=""; c=x
            if "=" in c: d,c=c.split("=",1)
            if ";" in c: c,j=c.split(";",1)
            out.append("111"+COMP[c]+DEST[d]+JUMP[j])
    return out

if __name__=="__main__":
    p=Path(sys.argv[1]); p.with_suffix(".hack").write_text("\\n".join(assemble(p.read_text()))+"\\n")
