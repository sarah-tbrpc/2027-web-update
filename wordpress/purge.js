// Collects only the concept CSS that applies to the header markup, scoped under #tbx-header.
// usage: node purge.js <concept page url> <header.html> <out.css>
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [url,hf,out]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
await p.goto(url);const html=fs.readFileSync(hf,'utf8');
const css=await p.evaluate((html)=>{
  const old=document.querySelector('header.site');const box=document.createElement('div');box.innerHTML=html;const root=box.querySelector('header.site');old.replaceWith(root);
  const P='#tbx-header ';
  const strip=s=>(s.replace(/::?(before|after|placeholder|marker|selection|-webkit-[a-z-]+|-moz-[a-z-]+)/g,'').replace(/:(hover|focus-visible|focus-within|focus|active|visited|checked|disabled)/g,'').replace(/\[(aria-[a-z]+|data-[a-z-]+|hidden)([~|^$*]?=[^\]]*)?\]/g,'').replace(/:not\(\s*\)/g,'').trim())||'*';
  const hit=s=>{try{return [...document.querySelectorAll(strip(s))].some(e=>root.contains(e))}catch(e){return false}};
  const split=s=>{const o=[];let d=0,c='';for(const ch of s){if(ch==='('||ch==='[')d++;if(ch===')'||ch===']')d--;if(ch===','&&!d){o.push(c.trim());c=''}else c+=ch}if(c.trim())o.push(c.trim());return o};
  let vars='';const kf=[];
  const walk=rules=>{let o='';for(const r of rules){
    if(r.type===1){ if(/^(:root|html)$/.test(r.selectorText.trim())){for(const n of r.style){if(n.startsWith('--'))vars+=n+':'+r.style.getPropertyValue(n)+';'}continue}
      const keep=split(r.selectorText).filter(hit); if(keep.length&&r.style.cssText) o+=keep.map(s=>P+s).join(',')+'{'+r.style.cssText+'}\n'; }
    else if(r.type===4||r.type===12){const inner=walk(r.cssRules); if(inner) o+='@'+(r.type===4?'media ':'supports ')+r.conditionText+'{\n'+inner+'}\n';}
    else if(r.type===7) kf.push(r);
  }return o};
  let o='';for(const sh of document.styleSheets){let rules;try{rules=sh.cssRules}catch(e){continue}o+=walk(rules)}
  for(const k of kf) if(o.includes(k.name)) o+=k.cssText+'\n';
  return '#tbx-header{'+vars+'}\n'+o;
},html);
const empty=css.match(/[a-z-]+:\s*;/g); if(empty) console.log('WARNING: declarations lost their value:',[...new Set(empty)].join(' '));
fs.writeFileSync(out,css);console.log('css bytes',css.length);await b.close()})();
