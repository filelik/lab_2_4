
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
HOST='127.0.0.1'; PORT=9090
def send_upload(path):
    data=open(path,'rb').read(); name=os.path.basename(path); s=socket.socket(); s.connect((HOST,PORT)); s.send(f'UPLOAD|{name}|{len(data)}'.encode()); s.sendall(data); print(s.recv(1024).decode()); s.close()
def get_file(name):
    s=socket.socket(); s.connect((HOST,PORT)); s.send(f'GET|{name}'.encode()); head=s.recv(1024).decode();
    if not head.startswith('OK|'): print(head); return
    size=int(head.split('|')[1]); s.send(b'OK'); data=b''
    while len(data)<size: data+=s.recv(min(4096,size-len(data)))
    open(name,'wb').write(data); print('Получен файл',name); s.close()
def main():
    clear(); title('Задание 6 — TCP клиент')
    ch=ask('1-загрузить json/xml, 2-получить файл','1')
    if ch=='1': send_upload(ask('Путь к файлу','sample.json'))
    else: get_file(ask('Имя файла на сервере','sample.json.bin.enc'))
if __name__=='__main__': main()
