"""Join the 196 tiles into 49 files of 2 x 2 tiles: four lengths, then the four tiles, each padded to 4 bytes.
Written as base64 text, because a page may not serve raw binary files to everyone."""
import base64,os,struct
os.makedirs('out/map',exist_ok=True); tot=0
for x in range(7):
    for y in range(7):
        p=[open(f'out/t/{2*x+i}_{2*y+j}.bin','rb').read() for i in(0,1) for j in(0,1)]; p=[a+b'\0'*(-len(a)%4) for a in p]
        b=struct.pack('<4I',*map(len,p))+b''.join(p); open(f'out/map/{x}{y}.txt','wb').write(base64.b64encode(b)); tot+=len(b)
open('out/ground.txt','wb').write(base64.b64encode(open('out/ground.bin','rb').read())); print(tot/1e6)
