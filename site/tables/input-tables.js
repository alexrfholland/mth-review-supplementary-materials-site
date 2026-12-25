const $=s=>document.querySelector(s);
const table=$('table'), body=table.tBodies[0], rows=Array.from(body.rows);
const headings=[...table.tHead.rows[0].cells], popup=$('#preview');
const clean=t=>t.normalize('NFD').replace(/\p{M}/gu,'').toLowerCase().trim();
const [records,facets]=JSON.parse($('#records').textContent);
const form=$('form'), filters=[...form.querySelectorAll('select')], query=form.elements.namedItem('find');
const items=rows.map((r,i)=>{
  const values=[...r.cells].map((td,j)=>{
    td.dataset.head=headings[j].textContent.trim();
    let c=td.cloneNode(true);
    c.querySelectorAll('summary,button,template').forEach(n=>n.remove());
    return c.textContent.trim();
  });
  const record=records[i];
  return {row:r,i,values,record,facet:facets[i],search:clean(Object.values(record).join(' '))};
});
const collator=new Intl.Collator('en-GB',{numeric:true,sensitivity:'base'});
let order=-1,direction=1,owner=null,timer,pinned=false;
function closePreview(){
  clearTimeout(timer);
  if(owner) owner.querySelector('button').setAttribute('aria-expanded','false');
  popup.hidden=true; owner=null; pinned=false;
}
function show(cell,pin=false){
  if(!cell || !cell.querySelector('template')) return;
  closePreview(); owner=cell; pinned=pin;
  const btn=cell.querySelector('button');
  btn.setAttribute('aria-expanded','true');
  popup.querySelector('div').replaceChildren(cell.querySelector('template').content.cloneNode(true));
  popup.hidden=false;
  popup.scrollTop=0;
  const rect=cell.getBoundingClientRect(), w=popup.offsetWidth, h=popup.offsetHeight;
  popup.style.left=Math.max(10,Math.min(rect.right+5,innerWidth-w-10))+'px';
  popup.style.top=Math.max(10,Math.min(rect.top,innerHeight-h-10))+'px';
}
function leave(){
  if(!pinned) timer=setTimeout(closePreview,180);
}
popup.addEventListener('mouseenter',()=>clearTimeout(timer));
popup.addEventListener('mouseleave',leave);
popup.querySelector('button').onclick=closePreview;
document.addEventListener('keydown',e=>{if(e.key==='Escape')closePreview()});
document.addEventListener('pointerdown',e=>{if(owner && !owner.contains(e.target) && !popup.contains(e.target))closePreview()});
$('.wrap').addEventListener('scroll',closePreview);
window.addEventListener('resize',closePreview);
for(const btn of body.querySelectorAll('.summarybtn')){
  const cell=btn.parentElement;
  cell.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse' && !pinned)show(cell)});
  cell.addEventListener('pointerleave',leave);
  cell.addEventListener('focusin',e=>{if(e.target.matches(':focus-visible')) show(cell)});
  cell.addEventListener('focusout',e=>{if(!cell.contains(e.relatedTarget) && !popup.contains(e.relatedTarget))leave()});
  btn.onclick=()=>{if(pinned && owner===cell)closePreview();else show(cell,true)};
}
const url=new URL(location.href);
const aliases={Agent:'Agent taxonomy',Style:'Decision-style taxonomy',Both:'Both taxonomies'};
query.value=url.searchParams.get('find') || url.searchParams.get('filter') || '';
for(const f of filters){
  let value=url.searchParams.get(f.name);
  if(f.name==='comparison') value=aliases[value] || value;
  if(value && [...f.options].some(o=>o.value===value)) f.value=value;
}
function apply(){
  closePreview();
  const search=clean(query.value), active=filters.filter(f=>f.value);
  let n=0;
  for(const {row,facet,search:text} of items){
    row.hidden=!text.includes(search) || active.some(f=>!facet[f.name].includes(f.value));
    if(!row.hidden) n++;
  }
  const count=$('output');
  count.textContent=(n===items.length?'':n+' of ')+items.length+' '+count.dataset.unit;
  $('#none').hidden=n>0;
  $('.wrap').scrollTop=0;
  if(location.protocol.startsWith('http')){
    url.searchParams.delete('filter');
    for(const f of [query,...filters]){
      if(f.value) url.searchParams.set(f.name,f.value);
      else url.searchParams.delete(f.name);
    }
    if(url.href!==location.href) history.replaceState(null,'',url);
  }
}
function sort(i){
  direction=order===i?-direction:1;
  order=i;
  headings.forEach((th,j)=>th.setAttribute('aria-sort',j!==i?'none':direction===1?'ascending':'descending'));
  items.sort((a,b)=>i<0?a.i-b.i:direction*collator.compare(a.values[i],b.values[i]) || a.i-b.i);
  body.replaceChildren(...items.map(v=>v.row));
  apply();
}
headings.forEach((th,i)=>{
  const btn=document.createElement('button');
  btn.textContent=th.textContent.trim();
  btn.onclick=()=>sort(i);
  th.replaceChildren(btn);
});
const download=$('#download');
download.download=download.href.split('/').pop();
download.onclick=()=>{
  const keys=Object.keys(records[0]);
  const csvLine=values=>values.map(v=>'"'+v.replaceAll('"','""')+'"').join(',');
  const lines=[csvLine(keys)];
  for(const item of items) if(!item.row.hidden) lines.push(csvLine(keys.map(k=>item.record[k])));
  const blob=new Blob(['\ufeff',lines.join('\r\n'),'\r\n'],{type:'text/csv;charset=utf-8'});
  const target=URL.createObjectURL(blob);
  const original=download.getAttribute('href');
  download.href=target;
  setTimeout(()=>{ download.setAttribute('href',original); },0);
  setTimeout(()=>URL.revokeObjectURL(target),30000);
};
form.oninput=apply;
form.onsubmit=e=>e.preventDefault();
form.onreset=()=>requestAnimationFrame(()=>sort(-1));
apply();
