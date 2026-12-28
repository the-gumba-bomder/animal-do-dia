F='/home/claude/animais/pacote/animal-w/widget.js'
s=open(F).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r('top - 6 - 92 * fs','top - 6 - 99 * fs')
r('W < 150 ? 15 : 17, 13, {','W < 150 || wrap(name, 17, (R - 20) / fs) > 1 ? 15 : 17, 13, {')
r('Math.min(17, Math.floor(room * 0.98','Math.min(15, Math.floor(room * 0.98')
r('// words: 0 só o desenho, 1 o tamanho embaixo, 2','// words: 0 só o desenho, 1 o tamanho ao lado ou embaixo, 2')
r('      return Column(M.size(w, h).background(GLASS, G)','''      if (words === 1 && w >= 130 * fs) return Row(M.size(w, h).background(GLASS, G).border(1, RIM, G).padding({ horizontal: 10, vertical: 6 }), { verticalAlignment: Alignment.CenterVertically }, compare(w - 26 - 48 * fs, h - 12), side(6), Box(M.weight(1), { contentAlignment: Alignment.Center }, mine));
      return Column(M.size(w, h).background(GLASS, G)''')
r('scale(pw, body - ph - 8, body > 165 ? 1 : 0)','scale(pw, body - ph - 8, pw >= 130 * fs ? 1 : 0)')
r('scale(R, sh, sh > 76 ? 1 : 0)','scale(R, sh, R >= 130 * fs ? 1 : 0)')
r('body * 0.22) : ph','body * 0.19) : ph')
open(F,'w').write(s)
