from rows import ROWS,B
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter as L
wb=Workbook(); ws=wb.active; ws.title="70 animais"
H=["Animal","Bioma","Curiosidade","Onde vive","Vive no Brasil?","Filo","Grupo","Nome científico","Observação","Fonte"]
ws.append(H)
for b,n,s,f,g,br,o,c,src,obs in ROWS: ws.append([n,B[b],c,o,br,f,g,s,obs or None,src])
for i,w in enumerate([24,24,52,34,14,14,18,26,36,40],1): ws.column_dimensions[L(i)].width=w
for c in ws[1]: c.font=Font(bold=True); c.fill=PatternFill("solid",fgColor="E8EFEA"); c.alignment=Alignment(vertical="center",wrap_text=True)
col={"Cordados":"DCE9F7","Moluscos":"EADCF3","Cnidários":"FBDDDD","Equinodermos":"FCEBCB"}
for r in ws.iter_rows(min_row=2):
    for c in r: c.alignment=Alignment(vertical="top",wrap_text=c.column!=10)
    r[0].font=Font(bold=True); r[7].font=Font(italic=True); r[5].fill=PatternFill("solid",fgColor=col[r[5].value])
ws.freeze_panes="B2"; ws.auto_filter.ref=f"A1:J{len(ROWS)+1}"
wb.save("animais.xlsx"); print(ws.dimensions)
