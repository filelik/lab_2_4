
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

import struct, time, os
def create_sample(path='data.bin'):
    records=[(1710000000,1,2350,3),(1710001000,2,1925,1),(1710002000,3,-550,0)]
    with open(path,'wb') as f:
        f.write(b'DATA'); f.write(struct.pack('<HI',1,len(records)))
        for r in records: f.write(struct.pack('<QIiB',r[0],r[1],r[2],r[3])[:15])
def main():
    clear(); title('Задание 1 — Парсер DATA')
    path=ask('Файл','data.bin')
    if not os.path.exists(path): create_sample(path); warn('Создан тестовый data.bin')
    with open(path,'rb') as f:
        if f.read(4)!=b'DATA': err('Неверная сигнатура'); return
        version,count=struct.unpack('<HI',f.read(6)); temps=[]; flags=0
        print(f'Версия: {version}, записей: {count}')
        for i in range(count):
            raw=f.read(15)
            ts,id_,temp,flag=struct.unpack('<QihB', raw)
            temps.append(temp/100); flags+=bin(flag).count('1')
            print(f'{i+1}. timestamp={ts}, ID={id_}, temp={temp/100:.2f}°C, flag={flag:08b}')
        ok(f'Средняя температура: {sum(temps)/len(temps):.2f}°C')
        ok(f'Количество активных флагов: {flags}')
if __name__=='__main__': main()
