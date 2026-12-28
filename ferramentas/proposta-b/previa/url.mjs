import * as v from './ver.mjs';import fs from 'node:fs';import {execSync} from 'node:child_process';
const H=['raw.githubusercontent.com','upload.wikimedia.org','thumb.wikimedia.org','inaturalist-open-data.s3.amazonaws.com'];const old=execSync('git -C /home/claude/animal-do-dia show checkpoint-pre-proposta-b:widget/widget.js',{maxBuffer:1e8}).toString();
const f=(c)=>{const r=v.open(c,H),o=[];for(let i=0;i<70;i++){const t=JSON.stringify(v.tree(r,i,[180,300])[0].tree);o.push(t.match(/"url":"(https:\/\/(?:upload|thumb|inat)[^"]+)"/)[1])}return o};
const a=f(old),b=f(fs.readFileSync('../out/widget.js','utf8'));let d=0;a.forEach((u,i)=>{if(u!==b[i]){d++;console.log(u,'\n ',b[i])}});console.log('endereços diferentes:',d);
