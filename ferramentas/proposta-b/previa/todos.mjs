import * as v from './ver.mjs';import fs from 'node:fs';
const c=fs.readFileSync('../out/widget.js','utf8');const rt=v.open(c,['raw.githubusercontent.com','upload.wikimedia.org','thumb.wikimedia.org','inaturalist-open-data.s3.amazonaws.com']);let n=0,m=0,dobra=0,fora=[];
for(const s of [[373,640,1],[373,640,1.3],[373,640,1.5],[374,419,1],[374,204,1],[640,300,1],[179,204,1],[179,419,1],[130,160,1],[250,99,1],[700,500,1],[600,900,1]])for(let i=0;i<70;i++){try{const e=v.tree(rt,i,[s[0],s[1]],s[2]);const l=JSON.stringify(e).length;m=Math.max(m,l);n++;}catch(x){fora.push([s.join('x'),i,x.message.slice(0,140)])}}
console.log(n,'desenhos sem erro; maior',m,'; avisos',[...rt.wrongValues],'; falhas',fora.length,fora.slice(0,5));
