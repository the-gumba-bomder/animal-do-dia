from PIL import Image
import glob,os,sys
D='/mnt/user-data/uploads/biomas/versao 2/';O='/home/claude/animal-do-dia/fundos/partes-v2/';os.makedirs(O,exist_ok=True)
for f in sorted(glob.glob(D+'*/*.png')):
    n=int(f.split('Bioma ')[1].split(' ')[0]);a=Image.open(f).convert('RGB');v=a.height>a.width
    assert a.size==((1024,1536) if v else (1536,1024)),(f,a.size)
    cx,cy=(2,3) if v else (3,2)
    for r in range(cy):
        for c in range(cx):
            a.crop((max(0,c*512-8),max(0,r*512-8),min(a.width,c*512+520),min(a.height,r*512+520))).save(f'{O}bioma-{n:02d}-{"vertical" if v else "horizontal"}-{r*cx+c+1}.jpg',quality=94,subsampling=0,optimize=True)
