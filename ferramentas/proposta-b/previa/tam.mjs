import * as v from './ver.mjs';import fs from 'node:fs';
const c=fs.readFileSync(process.argv[2],'utf8').replace(/midnights\(ctx\.now, \d\)/,'midnights(ctx.now, 0)');const rt=v.open(c,['raw.githubusercontent.com','upload.wikimedia.org','thumb.wikimedia.org','inaturalist-open-data.s3.amazonaws.com']);
const o=[];for(let i=0;i<70;i++){let e;try{e=v.tree(rt,i,[373,640])}catch(x){console.log(i,x.message.match(/1 has \d+/)?.[0]??x.message);continue}const t=JSON.stringify(e);const q=[...t.matchAll(/\["path",/g)].length;o.push([t.length,i,q])}
o.sort((a,b)=>b[0]-a[0]);console.log('maior',o[0],'mediana',o[35],[...rt.wrongValues]);
