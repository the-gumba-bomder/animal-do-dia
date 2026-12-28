F='/home/claude/animais/pacote/animal-w/widget.js'
s=open(F).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r('part.length * 0.6 * size','part.length * 0.57 * size')
r('rows = words === 2 ? (roomy ? 1 : 2) : words','two = w < 150 * fs, rows = words === 2 ? (roomy ? 1 : two ? 3 : 2) : words')
r('dim + " " + what : dim, 13, SemiBold, "#F2B95C")','dim + (two ? "\\n" : " ") + what : dim, 13, SemiBold, "#F2B95C", M, { maxLines: words === 2 && two ? 2 : 1, textAlign: TextAlign.Center })')
r('const sheet = (m, room, most, size, pad) =>','const sheet = (m, room, most, size, pad, tight) =>')
r('{ maxLines: 3 }), science(room), gap(4), LazyColumn(M.weight(1).fillMaxWidth(),','{ maxLines: 3 }), tight ? null : science(room), gap(tight ? 2 : 4), LazyColumn(M.weight(1).fillMaxWidth(), tight ? item({ key: "latim" }, Box(M.padding({ bottom: 4 }), science(room))) : null,')
r('ph = Math.max(44, Math.min(H * 0.32, H - 12 - E - th - 11 - 88 * fs)), sw = Math.round(R * 0.4);','flat = H < 190, top = flat ? 0 : th + 6, ph = Math.round(Math.max(40, Math.min(H * 0.32, H - 12 - E - top - 6 - 78 * fs))), sw = Math.round(R * 0.4);')
r('header(R, th), gap(5), Row','flat ? null : [header(R, th), gap(5)], Row')
r('sheet(M.fillMaxWidth().weight(1), R - 20, 17, 13, { horizontal: 10, vertical: 6 })','sheet(M.fillMaxWidth().weight(1), R - 20, W < 150 ? 15 : 17, 13, { horizontal: 10, vertical: 6 }, true)')
r('rw > 230 ? 15 : 13, { horizontal: 12, vertical: 8 })','rw > 230 ? 15 : 13, { horizontal: 12, vertical: 8 }, body < 165)')
r('R - 22, 17, 13, { horizontal: 11, vertical: 8 })','R - 22, 17, 13, { horizontal: 11, vertical: 8 }, H < 380)')
r('{ horizontal: 14, vertical: 10 })','{ horizontal: 14, vertical: 10 }, H < 360)')
open(F,'w').write(s)
