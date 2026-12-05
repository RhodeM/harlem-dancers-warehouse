import json
# composite = 0.35 safety + 0.30 creative director + 0.20 parent + 0.15 legibility
# safety = mean(hostile red-team score, earlier blind reads mapped Low 9 / Low-med 7 / Medium 4.5 / High 2)
D = [
 # key, name, svg file, hostile, prior, cd, parent, legib, worst, verdict
 ('gatea','The Gate A (sloped)','gatea-B',3.1,8.0,8.1,6.6,8,'A woman in a lit spotlight “tent” under blinds (hostile reader: plausible to strong). Three earlier neutral reads: Low, Low, Low-medium.','The best idea in the set and the creative director’s hero. The one thing to fix: the slats read as venetian blinds. Make the shutter solid, so the bar and light become pure spotlight, and enlarge her ~30%.'),
 ('stencil','The Stencil','stencil-B',7.4,9.0,5.2,7.6,6,'The A tile can read as a warning-sign triangle.','The parent’s favourite: “a place for kids”. Safe. The creative director found it busy: three ideas, two typefaces.'),
 ('barre','Barre H (wave 4)','barre-B',8.6,9.0,5.5,4.3,8,'“A hot dog on a towel rail.”','The safest in the set, but it says little about dance or Harlem. The parent saw a dumbbell.'),
 ('harlem','Har·lem','harlem-B',8.1,9.0,4.8,5.8,6,'A dancer squeezed between letters; a smudge at small sizes.','Safe and clearly dance, but generic, and it splits the word.'),
 ('gatesup','Gates Up (wave 2, no dancer)','gatesup-B',6.2,8.5,6.6,2.7,9,'The red version reads as a red-light door; the yellow as a battery or floppy disk.','Beautifully reduced and very legible, but cold: “nobody’s child”. Drop the red colourway.'),
 ('gufaye','Gates Up with Ms. Faye','gufaye-B',1.6,7.0,7.6,7.1,6,'A woman on display in a lit shuttered doorway (hostile reader: strong).','The best story (the gate rolls up, she steps into the light) and the second-best idea, but the riskiest on its own. It only works next to the name.'),
 ('square','The square A (thick roof)','square2-B',2.4,4.5,6.2,4.9,6,'“H▯RLEM”, plus the lit-window reading.','The thicker roof helped a little (legibility 5 → 6), but the letter still reads as a door, not an A. At 40 px it reads “H▯RLEM”.'),
 ('street','Gate Street (all gates)','street-B',4.8,5.0,5.7,3.6,4,'Pried-open shutters or bars on Harlem storefronts.','Strong as headline lettering on posters and banners. As a logo it’s noisy, has no dancer, and is mush at small sizes.'),
]
out=[]
for k,n,sv,h,p,c,pa,l,w,v in D:
    s=(h+p)/2; comp=0.35*s+0.30*c+0.20*pa+0.15*l
    out.append(dict(key=k,name=n,svg=sv,safety=round(s,2),cd=c,parent=pa,legib=l,score=round(comp,2),worst=w,verdict=v))
out.sort(key=lambda d:-d['score'])
assert len({d['score'] for d in out})==len(out)
json.dump(out,open('rank.json','w'),indent=1)
for i,d in enumerate(out,1): print(i,d['name'],d['score'],d['safety'],d['cd'],d['parent'],d['legib'])
