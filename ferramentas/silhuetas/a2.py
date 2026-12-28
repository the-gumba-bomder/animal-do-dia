F='/home/claude/animais/pacote/animal-w2/widget.js';s=open(F).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
r('?? [15, 13].find(s =>','?? [15, 13].find(s => (s < 15 || room > 100) &&')
r('say(where, 13, SemiBold, INK, M, { maxLines: 4 })','say(where, sized(where, 13, room), SemiBold, INK, M, { maxLines: 7 })')
r('"Sapinho-pingo-de-ouro"','"Pingo-de-ouro"')
open(F,'w').write(s)
