from PIL import Image,ImageFilter
import glob,os
D='/mnt/user-data/uploads/biomas/versao 2/';O='/home/claude/animal-do-dia/fundos/vidro/';os.makedirs(O,exist_ok=True)
for f in sorted(glob.glob(D+'*/*.png')):
    n=int(f.split('Bioma ')[1].split(' ')[0])
    if n>3: continue
    a=Image.open(f).convert('RGB');v=a.height>a.width
    b=a.filter(ImageFilter.GaussianBlur(15.6 if v else 26.6)).resize((400,600) if v else (600,400),Image.LANCZOS)
    p=f'{O}bioma-{n:02d}-{"vertical" if v else "horizontal"}.jpg';b.save(p,quality=95,subsampling=0);print(p,os.path.getsize(p))
