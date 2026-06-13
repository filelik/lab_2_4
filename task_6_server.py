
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

import socket, os
from task_2_encryptor import encrypt_bytes
HOST='127.0.0.1'; PORT=9090; KEY=77; STORAGE='server_storage'
os.makedirs(STORAGE,exist_ok=True)
def valid(name,data):
    text=data.decode('utf-8','ignore')
    if name.endswith('.json'):
        from task_4_json import Parser; Parser(text).parse(); return True
    if name.endswith('.xml'):
        from task_5_xml import validate_xml; validate_xml(text); return True
    return False
def main():
    clear(); title('Задание 6 — TCP сервер')
    s=socket.socket(); s.bind((HOST,PORT)); s.listen(1); ok(f'Сервер запущен {HOST}:{PORT}')
    while True:
        c,a=s.accept(); cmd=c.recv(1024).decode().strip().split('|',2)
        try:
            if cmd[0]=='UPLOAD':
                name,size=cmd[1],int(cmd[2]); data=b''
                while len(data)<size: data+=c.recv(min(4096,size-len(data)))
                valid(name,data); out=name+'.bin.enc'; open(os.path.join(STORAGE,out),'wb').write(encrypt_bytes(data,KEY)); c.send(f'OK|{out}'.encode())
            elif cmd[0]=='GET':
                p=os.path.join(STORAGE,cmd[1]); data=open(p,'rb').read(); c.send(f'OK|{len(data)}'.encode()); c.recv(2); c.sendall(data)
            else: c.send(b'ERR|unknown command')
        except Exception as e: c.send(f'ERR|{e}'.encode())
        c.close()
if __name__=='__main__': main()
