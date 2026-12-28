F='/home/claude/animais/pacote/animal-w/widget.js'
s=open(F).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r('Math.max(40, Math.min(H * 0.32, H - 12 - E - top - 6 - 78 * fs))','Math.max(36, Math.min(H * 0.3, H - 12 - E - top - 6 - 92 * fs))')
r('sw = stack ? pw : Math.round(R * 0.2)','sw = stack ? pw : H < 130 ? 0 : Math.round(R * 0.2)')
r('rw = R - pw - (stack ? 0 : sw + 8) - 8','rw = R - pw - (stack || !sw ? 0 : sw + 8) - 8')
r('[photo(pw, ph), side(8), scale(sw, body, 0)]','[photo(pw, ph), sw ? [side(8), scale(sw, body, 0)] : null]')
r('say(name, nameSize(name, room / fs, most), Bold, INK, M, { maxLines: 3 })','most < 14 ? say(name, Math.max(11, Math.min(17, Math.floor(room * 0.98 / fs / name.length / 0.57))), Bold, INK) : say(name, nameSize(name, room / fs, most), Bold, INK, M, { maxLines: 3 })')
r('H < 130 ? 15 : 17, rw','H < 130 ? 13 : 17, rw')
r('horizontal: 12, vertical: 8 }, body','horizontal: 12, vertical: H < 130 ? 5 : 8 }, body')
r('body * 0.3, R / 1.2)','body * (H < 380 ? 0.25 : 0.3), R / 1.2)')
r('body * 0.24, 110)','body * (H < 380 ? 0.2 : 0.24), 110)')
r('high ? 0.42 : 0.46','high ? (R < 260 ? 0.34 : 0.42) : 0.46')
open(F,'w').write(s)
