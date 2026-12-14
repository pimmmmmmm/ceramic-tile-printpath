t=open('film.tpl.html').read()
tpl=open('../src/page.tpl.html').read()
a=tpl.index('/* ---------- relief fields'); b=tpl.index('/* ---------- 3D ---------- */')
model=tpl[a:b]
c=tpl.index('var VPS = 18;'); d=tpl.index('function setDraw(){')
body=tpl[c:d]
three=open('../src/three.min.js').read()
out=t.replace('/*__THREE__*/',three).replace('/*__MODEL__*/',model).replace('/*__BODY__*/',body)
open('film.html','w').write(out)
print(len(out))
