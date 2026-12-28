// Prévia fiel ao código: executa o widget.js no motor do verificador e troca cada Image pela imagem de verdade.
import fs from 'node:fs';import path from 'node:path';import {spawnSync} from 'node:child_process';
const K=fs.readdirSync('/root/.claude/skills/synced').map(d=>`/root/.claude/skills/synced/${d}/android-widget-builder`).find(d=>fs.existsSync(d));
const {Runtime}=await import(K+'/checker/runtime.mjs');const {svg}=await import(K+'/android.mjs');const icons=JSON.parse(fs.readFileSync(K+'/icons.json'));
const family=(w,h)=>h>=280?(w>=250?'large':'tall'):(w>=250?'wide':'small');
export function open(code,hosts){return new Runtime(code,{hosts:new Set(hosts),replies:{},ahead:0})}
export function tree(rt,skip,[w,h],fs_=1,now=Date.parse('2026-12-28T15:00:00Z')){
  const ctx={size:family(w,h),width:w,height:h,fontScale:fs_,locale:'pt-BR',timeZone:'America/Sao_Paulo',units:{temperature:'celsius',system:'metric',hours:24},process:'widget',now};
  const day=Math.floor((now-3*36e5)/864e5);return rt.timeline(JSON.stringify({day,skip}),ctx)}
export function draw(root,[w,h],zoom,find,only){
  const list=[];(function go(n){if(!n)return;if(n.type==='Image'){const i=list.length;list.push(n.props);n.type='Box';const m=[...(n.props.modifier??[])];m.push(['background','#01'+(0x2800+i).toString(16).toUpperCase(),0]);n.props={modifier:m};n.children=[]}(n.children??[]).forEach(go)})(root);
  let s=svg(root,{size:[w,h],now:Date.now(),scheme:'dark',growth:1},zoom,{scheme:'dark',icons,widthOf:()=>undefined});
  s=s.replace('<svg ','<svg xmlns:xlink="http://www.w3.org/1999/xlink" ');
  s=s.replace(/<path d="([^"]*)" fill="rgb\(1,40,(\d+)\)"[^>]*\/>/g,(m,d,c)=>{const p=list[+c],q=d.match(/-?[\d.]+/g).map(Number);const X=q.filter((_,i)=>i%2===0),Y=q.filter((_,i)=>i%2);const x=Math.min(...X),y=Math.min(...Y),W=Math.max(...X)-x,H=Math.max(...Y)-y,f=find(p.url);return f?`<image x="${x}" y="${y}" width="${W}" height="${H}" preserveAspectRatio="none" xlink:href="${f}"/>`:`<rect x="${x}" y="${y}" width="${W}" height="${H}" fill="#777"/>`});
  return s}
