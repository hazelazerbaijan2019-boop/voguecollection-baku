import opentype from 'opentype.js';
import fs from 'fs';
const F='node_modules/@fontsource/playfair-display/files/playfair-display-latin-';
const load=w=>opentype.parse(fs.readFileSync(F+w+'-normal.woff').buffer.slice(0));
const f4=load(400), f5=load(500), f6=load(600);
// fit glyph run into box [x,y,w,h] (centered), letterSpacing em
function run(font,text,cx,cy,height,ls=0,capRef='H'){
  const size=1000, cap=font.charToGlyph(capRef).getBoundingBox();
  const scale=height/((cap.y2-cap.y1)/font.unitsPerEm*size);
  const fs_=size*scale;
  let x=0; const glyphs=font.stringToGlyphs(text); const parts=[];
  glyphs.forEach((g,i)=>{ parts.push([g,x]); x+=g.advanceWidth/font.unitsPerEm*fs_ + ls*fs_; if(i<glyphs.length-1) x+=font.getKerningValue(g,glyphs[i+1])/font.unitsPerEm*fs_;});
  // measure real bbox
  let ps=parts.map(([g,gx])=>g.getPath(gx,0,fs_));
  let bb={x1:1e9,y1:1e9,x2:-1e9,y2:-1e9}; ps.forEach(p=>{const b=p.getBoundingBox(); if(b.x1<b.x2){bb.x1=Math.min(bb.x1,b.x1);bb.x2=Math.max(bb.x2,b.x2);bb.y1=Math.min(bb.y1,b.y1);bb.y2=Math.max(bb.y2,b.y2);}});
  const dx=cx-(bb.x1+bb.x2)/2, dy=cy-(bb.y1+bb.y2)/2;
  ps=parts.map(([g,gx])=>g.getPath(gx+dx,dy,fs_));
  return {d:ps.map(p=>p.toPathData(1)).join(''), w:bb.x2-bb.x1};
}
// monogram: V and C overlapping inside frame 403..851 x 257..708 (center 627,482)
const V=run(f4,'V',580,482,250), C=run(f4,'C',690,482,250);
const word=run(f6,'VOGUE COLLECTION',628,790,66,0.12);
const baku=run(f6,'B A K U',628,955,48,0.25);
const out={vc:V.d+C.d, word:word.d, baku:baku.d, wordW:word.w};
fs.writeFileSync('logo.json',JSON.stringify(out));
console.log('wordW',word.w.toFixed(0), 'len',out.vc.length,out.word.length,out.baku.length);
const svg=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="47 255 1162 740" width="1162" height="740"><rect x="47" y="255" width="1162" height="740" fill="#0E0D0C"/><g fill="#C9A456" fill-rule="evenodd"><path d="${fs.readFileSync('frame.txt','utf8')}"/><path d="${out.vc}"/><path d="${out.word}"/><path d="${out.baku}"/></g></svg>`;
fs.writeFileSync('logo-test.svg',svg);
