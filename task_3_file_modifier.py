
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

import struct, os
def create_sample(path='numbers.bin'):
    nums=[1,7,14,20,21,49,50,70]
    open(path,'wb').write(b''.join(struct.pack('<i',n) for n in nums))
def main():
    clear(); title('Задание 3 — Изменение чисел в файле')
    path=ask('Файл int32 little-endian','numbers.bin')
    if not os.path.exists(path): create_sample(path); warn('Создан numbers.bin')
    changed=0; denom=73**2+29
    with open(path,'r+b') as f:
        while True:
            pos=f.tell(); raw=f.read(4)
            if not raw: break
            if len(raw)<4: break
            x=struct.unpack('<i',raw)[0]
            if x%7==0:
                y=int(x*100/denom); f.seek(pos); f.write(struct.pack('<i',y)); changed+=1
    ok(f'Изменено чисел: {changed}')
if __name__=='__main__': main()
