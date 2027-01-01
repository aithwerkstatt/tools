// Languages for the AITH tools: one page, ?lang=xx, one text file per language. Nothing is stored or sent.
(()=>{
const LANGS={en:'English',de:'Deutsch',nl:'Nederlands',fr:'Français',es:'Español',it:'Italiano',pl:'Polski',pt:'Português (BR)',ja:'日本語'};
const q=(new URLSearchParams(location.search).get('lang')||'').toLowerCase().split('-')[0];
let lang=Object.hasOwn(LANGS,q)?q:'en';
const miss=new Set(), norm=s=>s.replace(/\s+/g,' ').trim();
let dict={};
const t=(s,v)=>{
  const plural=typeof s==='object', key=plural?s.other:s;
  let r=dict[key];
  if(r===undefined){if(lang!=='en'&&key)miss.add(key);r=s}
  if(typeof r==='object')r=r[new Intl.PluralRules(lang).select(v.n)]??r.other??r.many;
  return v?r.replace(/\{(\w+)\}/g,(m,k)=>v[k]??m):r;
};
const BLOCK='h1,h2,h3,p,li,label,button,legend,summary,option';
const ATTR=['aria-label','placeholder'];
const blocks=()=>[...document.body.querySelectorAll(BLOCK)].filter(e=>!e.parentElement.closest(BLOCK)&&/\p{L}/u.test(e.textContent));
const apply=()=>{
  document.documentElement.lang=lang;
  for(const e of blocks()){const k=norm(e.innerHTML);if(dict[k]!==undefined)e.innerHTML=dict[k];else miss.add(k)}
  for(const a of ATTR)for(const e of document.querySelectorAll(`[${a}]`))e.setAttribute(a,t(e.getAttribute(a)));
  document.title=t(document.title);
  const d=document.querySelector('meta[name=description]');if(d)d.content=t(d.content);
};
// set here and not in the HTML, so a language version is never declared a copy of the English one
const canonical=()=>{const x=document.querySelector('link[hreflang=x-default]');if(!x||document.querySelector('link[rel=canonical]'))return;
  const c=document.createElement('link');c.rel='canonical';c.href=x.href+(lang==='en'?'':'?lang='+lang);document.head.append(c)};
const switcher=()=>{
  const h=document.querySelector('h1');if(!h||location.protocol==='file:')return;
  const n=document.createElement('nav');n.id='langs';n.setAttribute('aria-label',{de:'Sprache',nl:'Taal',fr:'Langue',es:'Idioma',it:'Lingua',pl:'Język',pt:'Idioma',ja:'言語'}[lang]||'Language');
  n.style.cssText='display:flex;flex-wrap:wrap;gap:4px 14px;margin:0 0 14px;font:14px/1.9 system-ui,sans-serif';
  const here=[...document.querySelectorAll('link[rel=alternate][hreflang]')].map(x=>x.hreflang.split('-')[0]);
  n.innerHTML=Object.entries(LANGS).filter(([k])=>here.includes(k)).map(([k,v])=>k===lang?`<b aria-current="true">${v}</b>`:`<a style="color:inherit" lang="${k}" hreflang="${k}" href="${k==='en'?location.pathname:'?lang='+k}">${v}</a>`).join('');
  h.before(n);
};
// links between our own pages keep the language
const links=()=>{if(lang==='en')return;for(const a of document.querySelectorAll('a[data-same-lang]'))a.search='?lang='+lang};
const ready=f=>document.readyState==='loading'?addEventListener('DOMContentLoaded',f,{once:true}):f();
const start=main=>{
  if(lang==='en'){canonical();if(main)main();ready(switcher);return}
  let done=false;
  const go=ok=>{if(done)return;done=true;ready(()=>{if(ok&&window.SPRACHE){dict=window.SPRACHE;apply()}else lang='en';canonical();switcher();links();if(main)main()})};
  setTimeout(()=>go(false),6000); // a language file that never arrives must not block the tool
  const s=document.createElement('script');s.src='lang/'+lang+'.js';s.onload=()=>go(true);s.onerror=()=>go(false);document.head.append(s);
};
window.Sprache={t,start,miss,blocks,norm,get lang(){return lang}};
})();
