# Run with the FreeCAD Python interpreter, from this checkout.
import FreeCAD as App, Part
from pathlib import Path
d=App.openDocument(str(Path(__file__).resolve().parents[1]/'PLOT02_R15.FCStd'))
s=[d.getObject('R15PartN%03d'%i).Shape for i in range(253)]
for i in [131,147,252]:
 assert s[i].isValid() and len(s[i].Solids)==1
V=App.Vector
def shaft(z,h,r=1.5):return Part.makeCylinder(r,h,V(0,173.8,z))
# Shift both tips by 0.50 mm each for insertion. Check external space along the approach.
approach=shaft(25.851,130)
for i,a in enumerate(s):
 if i not in [147,252] and a.BoundBox.intersect(approach.BoundBox):assert a.common(approach).Volume<.0001,i
for sign in [-1,1]:
 tip=s[147].common(Part.makeBox(4,8,15,V(-4 if sign<0 else 0,169.8,60)))
 for dx in (0,.25,.50):
  q=tip.copy();q.translate(V(dx*sign,0,0))
  for i in [110,121,131]:
   assert q.common(s[i]).Volume<.0001,(i,dx)
  v=q.common(approach).Volume
  print('tip',sign,dx,'overlap mm3',round(v,5))
  assert (v>.0001)==(dx<.42)
for dz in [0,3.41,4.5]:
 for end in [25.85+dz,31.35]:
  rod=shaft(end,40)
  q=s[131].copy();q.translate(V(0,0,dz))
  for a in (q,s[147],s[121]):assert rod.common(a).Volume<.0001
  print('lift',dz,'pin bottom',end,'engagement',36.35+dz-end,end+40-54.85)
assert shaft(31.55,40).common(s[147]).Volume>.0001
assert shaft(25.65,40).common(s[131]).Volume>.0001
print('PASS - both end stops obstruct axial escape. No elastic response simulated.')
