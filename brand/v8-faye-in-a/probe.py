import sys; sys.path[:0]=['/home/claude/brand/v7','/home/claude/brand/v4','/home/claude/brand/v2','/home/claude/brand/v3','/home/claude/brand/work']
from marks7 import *
from sil import sil_path
for fn in (BS,BR):
    capH=70; size=capH/(cap_height(fn,1000)/1000)
    for t in 'HARLEM':
        print(fn,t,round(text_path(t,fn,size)[1],1))
d,w,h=sil_path(HIFI,70,0,0); print('faye w at h70',w)
