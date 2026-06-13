
# -*- coding: utf-8 -*-
import os, sys
RESET="\033[0m"; BOLD="\033[1m"; CYAN="\033[96m"; GREEN="\033[92m"; YELLOW="\033[93m"; RED="\033[91m"; DIM="\033[2m"
def clear(): os.system('cls' if os.name=='nt' else 'clear')
def title(t):
    print(CYAN+BOLD+"╔"+"═"*(len(t)+4)+"╗")
    print("║  "+t+"  ║")
    print("╚"+"═"*(len(t)+4)+"╝"+RESET)
def ok(t): print(GREEN+"✓ "+str(t)+RESET)
def warn(t): print(YELLOW+"! "+str(t)+RESET)
def err(t): print(RED+"✗ "+str(t)+RESET)
def ask(prompt, default=None):
    val=input(CYAN+prompt+(f' [{default}]' if default is not None else '')+': '+RESET).strip()
    return val if val else default
def pause(): input(DIM+'Нажмите Enter...'+RESET)

class JSONError(Exception):
    def __init__(self,msg,pos,text): self.msg=msg; self.line=text[:pos].count('\n')+1; super().__init__(f'{msg}, строка {self.line}')
class Parser:
    def __init__(self,s): self.s=s; self.i=0
    def ws(self):
        while self.i<len(self.s) and self.s[self.i] in ' \t\r\n': self.i+=1
    def parse(self):
        v=self.val(); self.ws()
        if self.i!=len(self.s): raise JSONError('Лишние символы',self.i,self.s)
        return v
    def val(self):
        self.ws()
        if self.i>=len(self.s): raise JSONError('Неожиданный конец',self.i,self.s)
        c=self.s[self.i]
        if c=='{': return self.obj()
        if c=='[': return self.arr()
        if c=='"': return self.str()
        if c=='t' and self.s.startswith('true',self.i): self.i+=4; return True
        if c=='f' and self.s.startswith('false',self.i): self.i+=5; return False
        if c=='n' and self.s.startswith('null',self.i): self.i+=4; return None
        if c=='-' or c.isdigit(): return self.num()
        raise JSONError('Ожидалось значение',self.i,self.s)
    def str(self):
        self.i+=1; out=''
        while self.i<len(self.s):
            c=self.s[self.i]; self.i+=1
            if c=='"': return out
            if c=='\\':
                if self.i>=len(self.s): break
                esc=self.s[self.i]; self.i+=1; out += {'n':'\n','t':'\t','r':'\r','"':'"','\\':'\\'}.get(esc,esc)
            else: out+=c
        raise JSONError('Строка не закрыта',self.i,self.s)
    def num(self):
        st=self.i
        if self.s[self.i]=='-': self.i+=1
        while self.i<len(self.s) and self.s[self.i].isdigit(): self.i+=1
        if self.i<len(self.s) and self.s[self.i]=='.':
            self.i+=1
            while self.i<len(self.s) and self.s[self.i].isdigit(): self.i+=1
        raw=self.s[st:self.i]; return float(raw) if '.' in raw else int(raw)
    def arr(self):
        self.i+=1; a=[]; self.ws()
        if self.i<len(self.s) and self.s[self.i]==']': self.i+=1; return a
        while True:
            a.append(self.val()); self.ws()
            if self.i<len(self.s) and self.s[self.i]==',': self.i+=1; continue
            if self.i<len(self.s) and self.s[self.i]==']': self.i+=1; return a
            raise JSONError('Ожидалась , или ]',self.i,self.s)
    def obj(self):
        self.i+=1; d={}; self.ws()
        if self.i<len(self.s) and self.s[self.i]=='}': self.i+=1; return d
        while True:
            self.ws()
            if self.i>=len(self.s) or self.s[self.i]!='"': raise JSONError('Ожидался ключ-строка',self.i,self.s)
            k=self.str(); self.ws()
            if self.i>=len(self.s) or self.s[self.i] != ':': raise JSONError('Ожидалось :',self.i,self.s)
            self.i+=1; d[k]=self.val(); self.ws()
            if self.i<len(self.s) and self.s[self.i]==',': self.i+=1; continue
            if self.i<len(self.s) and self.s[self.i]=='}': self.i+=1; return d
            raise JSONError('Ожидалась , или }',self.i,self.s)
def dumps(v,indent=2,l=0):
    sp=' '*indent*l; sp2=' '*indent*(l+1)
    if v is None: return 'null'
    if v is True: return 'true'
    if v is False: return 'false'
    if isinstance(v,(int,float)): return str(v)
    if isinstance(v,str): return '"'+v.replace('\\','\\\\').replace('"','\\"')+'"'
    if isinstance(v,list): return '[\n'+',\n'.join(sp2+dumps(x,indent,l+1) for x in v)+'\n'+sp+']'
    if isinstance(v,dict): return '{\n'+',\n'.join(sp2+dumps(str(k),indent,0)+': '+dumps(val,indent,l+1) for k,val in v.items())+'\n'+sp+'}'
def main():
    clear(); title('Задание 4 — JSON без библиотек')
    path=ask('JSON файл','sample.json')
    if not __import__('os').path.exists(path): open(path,'w',encoding='utf-8').write('{"name":"Anna","marks":[5,4,5],"active":true}')
    text=open(path,encoding='utf-8').read()
    try:
        obj=Parser(text).parse(); ok('JSON валиден'); print(dumps(obj, int(ask('Отступы','2'))))
    except JSONError as e: err(e)
if __name__=='__main__': main()
