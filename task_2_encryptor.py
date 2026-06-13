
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

def rol2(b): return ((b<<2)&255)|(b>>6)
def ror2(b): return (b>>2)|((b&3)<<6)
def encrypt_bytes(data,key): return bytes(rol2(b)^key for b in data)
def decrypt_bytes(data,key): return bytes(ror2(b^key) for b in data)
def process(src,dst,key,mode):
    with open(src,'rb') as f, open(dst,'wb') as g:
        while chunk:=f.read(8192): g.write(encrypt_bytes(chunk,key) if mode=='enc' else decrypt_bytes(chunk,key))
def main():
    clear(); title('Задание 2 — Бинарное шифрование')
    mode=ask('enc — шифровать, dec — расшифровать','enc')
    src=ask('Входной файл','sample.bin'); dst=ask('Выходной файл','encrypted.bin' if mode=='enc' else 'decrypted.bin')
    try: key=int(ask('Ключ 0-255','77')) & 255; process(src,dst,key,mode); ok(f'Готово: {dst}')
    except Exception as e: err(e)
if __name__=='__main__': main()
