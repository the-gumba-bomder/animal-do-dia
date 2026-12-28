import * as v from './ver.mjs';import fs from 'node:fs';import {execFileSync} from 'node:child_process';
const J=JSON.parse(fs.readFileSync(new URL('./fotos.json',import.meta.url))),D='/home/claude/animal-do-dia/';
const perto=f=>{const n='img-'+f.replace(/[^a-zA-Z0-9.]/g,'_');if(!fs.existsSync(n))fs.copyFileSync(f,n);return n};
export const find=u=>{const m=u.match(/animal-do-dia\/.*?(fundos\/.*)$/);if(m)return perto(D+m[1]);for(const k in J)if(decodeURIComponent(u).includes(k))return perto('/home/claude/fg/w6/ver/fotos/'+J[k]+'.png');return null};
const H=['raw.githubusercontent.com','upload.wikimedia.org','thumb.wikimedia.org','inaturalist-open-data.s3.amazonaws.com'];
// uso: faz.mjs widget.js saida.png indice largura altura [zoom] [escala da fonte] [rolagem]
const [,,f,out,i,w,h,z=2.625,s=1,roll=0]=process.argv;let c=fs.readFileSync(f,'utf8');const rt=v.open(c,H);const e=v.tree(rt,+i,[+w,+h],+s);if(rt.wrongValues.size)console.log([...rt.wrongValues]);
const t=v.draw(e[0].tree,[+w,+h],+z,find);fs.writeFileSync(out+'.svg',t);execFileSync('rsvg-convert',['-u','-b','#1c1e20','-o',out,out+'.svg']);
