F='/home/claude/animais/pacote/animal-w2/widget.js';s=open(F).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
r('bs = Math.max(20, Math.min(30, h * 0.24))','bs = Math.min(Math.max(20, Math.min(30, h * 0.24)), w - 12)')
r('Math.max(36, Math.min(H * 0.3, H - 12 - E - top - 6 - 99 * fs))','Math.max(W < 150 ? 33 : 36, Math.min(H * 0.3, H - 12 - E - top - 6 - (W < 150 ? 106 : 99) * fs))')
r('body * (H < 380 ? 0.25 : 0.3)','body * (H < 380 ? 0.22 : 0.3)');r('body * (H < 380 ? 0.2 : 0.24)','body * (H < 380 ? 0.18 : 0.24)')
open(F,'w').write(s)
