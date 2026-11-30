'use strict';
/* SayfaSim Pro: tüm algoritma/analiz çıktıları web_app.py -> simulator/ üzerinden gelir. */
const $ = id => document.getElementById(id);
const COLORS = {FIFO:'#3978bd',LRU:'#da9558',OPT:'#1f997f',CLOCK:'#a480d5',LFU:'#cc6b89',AGING:'#5996a5'};
const RULES = {
 FIFO:['En önce belleğe yüklenen sayfa çıkarılır.','deque • yer değiştirmede O(1)'],
 LRU:['En uzun zamandır kullanılmayan sayfa çıkarılır.','OrderedDict • erişim güncelleme O(1)'],
 OPT:['Gelecekte en geç kullanılacak sayfa çıkarılır.','İleriye bakış • teorik kıyaslama alt sınırı'],
 CLOCK:['Referans biti 1 olan sayfaya ikinci şans verilir.','R biti + dairesel işaretçi'],
 LFU:['Erişim sayısı en az olan sayfa çıkarılır.','Erişim sayaçları • kurban seçimi O(k)'],
 AGING:['Yaşlanma sayacı en küçük olan sayfa çıkarılır.','R biti + periyodik sayaç güncelleme']
};
const fmt = new Intl.NumberFormat('tr-TR');
let current = null, analysisData = null, step = 0, timer = null, examples = null;
const node = (tag, cls = '', text) => { const e = document.createElement(tag); if(cls)e.className=cls; if(text !== undefined)e.textContent=String(text); return e; };
const clear = elem => elem.replaceChildren();
function notify(text, isError=false) { $('message').textContent=text; $('message').classList.toggle('error',isError); }
function controlsBusy(busy){ ['run','generate','load-preset','analyze-run'].forEach(id=>$(id).disabled=busy);['export-csv','export-json','download-report'].forEach(id=>$(id).disabled=busy||!current);}
async function api(path, payload){
 const response=await fetch(path,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
 let result;try{result=await response.json();}catch{throw new Error('API yanıtı JSON formatında değil.');}
 if(!response.ok)throw new Error(result.error||'İstek başarısız.');return result;
}
function getInput(){const raw=$('frames').value.trim();const frames=Number(raw);if(!raw||!Number.isInteger(frames))throw new Error('Çerçeve sayısı tam sayı olmalıdır.');return {references:$('refs').value,frames};}
function stop(){if(timer!==null){clearInterval(timer);timer=null;}$('play').textContent='▶';$('play').setAttribute('aria-label','Oynat');}
function setConnection(ok, text){$('connection').classList.toggle('offline',!ok);$('server-label').textContent=text;}
function summary(data){
 $('metric-total').textContent=fmt.format(data.total);$('metric-frames').textContent=data.frames;
 const opt=data.algorithms.find(x=>x.name==='OPT');const ranked=data.algorithms.filter(x=>x.name!=='OPT').sort((a,b)=>a.faults-b.faults||a.name.localeCompare(b.name));
 $('metric-opt').textContent=opt.faults;$('metric-best').textContent=ranked[0].faults;$('metric-best-algo').textContent=ranked[0].name+' · '+ranked[0].hits+' isabet';
 $('run-label').textContent=`${data.total} erişim · ${data.frames} çerçeve · ${data.algorithms.length} algoritma`;
}
function referenceStrip(){const wrap=$('ref-strip');clear(wrap);current.references.forEach((value,index)=>{
 const b=node('button','ref-chip',value);b.type='button';b.title=`${index+1}. erişim: ${value}`;b.setAttribute('aria-label',b.title);b.addEventListener('click',()=>{stop();goto(index);});wrap.append(b);});}
function frameCell(s){const wrap=node('div','frame-cell');s.frames.forEach((page,index)=>{
 const e=node('span','frame-item'+(page===null?' empty':'')+(s.loaded_into===index?' new':''),page===null?'·':page);wrap.append(e);});return wrap;}
function tableRow(values,cls=''){const tr=node('tr',cls);values.forEach(v=>{const td=node('td');if(v instanceof Node)td.append(v);else td.textContent=v===null?'—':String(v);tr.append(td);});return tr;}
function currentAlg(){return current?.algorithms.find(a=>a.name===$('algo-select').value)||null;}
function renderInspector(){const algo=currentAlg();if(!algo)return;const s=algo.steps[step];const [rule,complexity]=RULES[algo.name]||['—','—'];
 $('inspect-rule').textContent=rule;$('inspect-complexity').textContent=complexity;
 $('inspect-step').textContent=`Adım ${s.index} · sayfa ${s.page}`;
 $('inspect-event').textContent=s.hit?'HIT · Bellekte mevcut':s.evicted===null?'MISS · Boş çerçeveye yükleme':`MISS · ${s.evicted} çıkarıldı`;
 $('inspect-decision').textContent=s.note||'Bu adım için ek durum açıklaması yok.';
}
function goto(index){if(!current)return;step=Math.max(0,Math.min(current.total-1,index));$('slider').value=step;$('step-label').textContent=`${step+1} / ${current.total}`;
 [...$('ref-strip').children].forEach((b,i)=>{b.classList.toggle('current',i===step);b.classList.toggle('past',i<step);});
 const selected=$('ref-strip').children[step];if(selected)selected.scrollIntoView({inline:'nearest',block:'nearest'});
 const body=$('step-body');clear(body);current.algorithms.forEach(a=>{
  const s=a.steps[step],label=node('span','alg-name');const dot=node('i','alg-dot');dot.style.setProperty('--alg-color',COLORS[a.name]);label.append(dot,document.createTextNode(a.name));
  const state=node('span','result '+(s.hit?'hit':'miss'),s.hit?'HIT':'MISS');const faults=a.steps.slice(0,step+1).filter(x=>!x.hit).length;
  const decision=node('span','note',s.note||'—');decision.title=s.note||'—';
  const tr=tableRow([label,frameCell(s),state,s.evicted===null?'—':s.evicted,faults,decision]);tr.addEventListener('click',()=>{$('algo-select').value=a.name;renderInspector();});body.append(tr);
 });renderInspector();
}
function comparison(){const body=$('compare-body');clear(body);const minimum=Math.min(...current.algorithms.map(a=>a.faults));const worst=Math.max(1,...current.algorithms.map(a=>a.faults));
 current.algorithms.forEach(a=>{
  const name=node('span','alg-name');const dot=node('i','alg-dot');dot.style.setProperty('--alg-color',COLORS[a.name]);name.append(dot,document.createTextNode(a.name));
  const track=node('div','bar-track'),bar=node('div','bar-fill');bar.style.width=(a.faults/worst*100)+'%';bar.style.setProperty('--alg-color',COLORS[a.name]);track.append(bar);
  body.append(tableRow([name,a.faults,a.hits,'%'+(a.hit_ratio*100).toFixed(1).replace('.',','),a.gap_to_opt===0?'—':'+'+a.gap_to_opt,track],a.faults===minimum?'best-row':''));
 });
}
function svgNode(tag,attrs={},label){const e=document.createElementNS('http://www.w3.org/2000/svg',tag);for(const [key,val] of Object.entries(attrs))e.setAttribute(key,String(val));if(label!==undefined)e.textContent=String(label);return e;}
function renderChart(data){const host=$('chart');clear(host);
 const W=820,H=325,L=54,R=16,T=17,B=45,xs=data.frame_counts,sets=Object.values(data.series);
 const max=Math.max(1,...sets.flat()),xmin=xs[0],xmax=xs[xs.length-1];const X=x=>L+(xmin===xmax?.5:(x-xmin)/(xmax-xmin))*(W-L-R);const Y=v=>T+(max-v)/max*(H-T-B);
 const svg=svgNode('svg',{viewBox:`0 0 ${W} ${H}`,role:'img','aria-label':'Çerçeve sayısına göre algoritmaların sayfa hatası grafiği'});
 for(let i=0;i<=4;i++){const v=max*i/4,y=Y(v);svg.append(svgNode('line',{x1:L,x2:W-R,y1:y,y2:y,stroke:'#e8edf1'}),svgNode('text',{x:L-10,y:y+4,'font-size':11,'text-anchor':'end',fill:'#8999a6'},Math.round(v)));}
 xs.forEach(x=>svg.append(svgNode('text',{x:X(x),y:H-17,'font-size':11,'text-anchor':'middle',fill:'#8b98a5'},x)));
 svg.append(svgNode('text',{x:W/2,y:H-2,'font-size':11,'text-anchor':'middle',fill:'#7c8d9a'},'Çerçeve sayısı'));
 for(const [key,values] of Object.entries(data.series)){
  const color=COLORS[key]||'#555';const coords=values.map((v,i)=>[X(xs[i]),Y(v)]);
  svg.append(svgNode('polyline',{points:coords.map(c=>c.join(',')).join(' '),stroke:color,fill:'none','stroke-width':2.8,'stroke-linecap':'round','stroke-linejoin':'round'}));
  coords.forEach(([cx,cy],i)=>{const c=svgNode('circle',{cx,cy,r:4.3,fill:'#fff',stroke:color,'stroke-width':2});c.append(svgNode('title',{},`${key} · ${xs[i]} çerçeve · ${values[i]} hata`));svg.append(c);});
 }host.append(svg);
 const legend=$('legend');clear(legend);Object.entries(COLORS).forEach(([label,color])=>{const item=node('span','legend-item');item.style.setProperty('--alg-color',color);item.append(node('i'),document.createTextNode(label));legend.append(item);});
}
function showAnomalies(data){$('anomaly-count').textContent=data.anomalies.length;const wrap=$('anomaly-list');clear(wrap);
 if(data.anomalies.length===0)wrap.append(node('div','','Seçilen çerçeve aralığında artış bulunmadı.'));
 else data.anomalies.slice(0,25).forEach(a=>wrap.append(node('div','',`${a.algorithm} · ${a.frames_before}→${a.frames_after} çerçeve · ${a.faults_before}→${a.faults_after} hata`)));
 $('bound').textContent=data.optimal_lower_bound?'✓ Optimal teorik alt sınır kontrolü geçti.':'⚠ Optimal alt sınır kontrolü başarısız.';
}
async function analyze(data=null){if(!current)return;const x=$('range-min').value,y=$('range-max').value;
 if(!x||!y)throw new Error('Analiz aralığı boş bırakılamaz.');
 const lo=Number(x),hi=Number(y);if(!Number.isInteger(lo)||!Number.isInteger(hi))throw new Error('Analiz aralığı tam sayı olmalıdır.');
 const result=data||await api('/api/analyze',{references:current.references.join(' '),min_frames:lo,max_frames:hi});
 analysisData=result;renderChart(result);showAnomalies(result);return result;
}
async function run(){stop();controlsBusy(true);notify('Python motoru çalışıyor…');try{
 const payload=getInput();const result=await api('/api/simulate',payload);current=result;summary(result);referenceStrip();comparison();$('slider').max=result.total-1;goto(0);
 try{await analyze();}catch(err){clear($('chart'));$('chart').append(node('p','muted','Analiz hatası: '+err.message));}
 controlsBusy(false);notify(`✓ ${result.algorithms.length} algoritma ${result.total} erişimde hesaplandı. Python API aktif.`);
 }catch(err){notify('Hata: '+err.message,true);controlsBusy(false);}}
function play(){if(!current)return;if(timer!==null){stop();return;}if(step>=current.total-1)goto(0);
 $('play').textContent='Ⅱ';$('play').setAttribute('aria-label','Durdur');timer=setInterval(()=>{if(step>=current.total-1){stop();return;}goto(step+1);},Number($('speed').value));}
function download(blob,name){const url=URL.createObjectURL(blob),a=node('a');a.href=url;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);}
function csvExport(){if(!current)return;const rows=[['Algoritma','Erişim','Çerçeve','Hata','İsabet','İsabet oranı','OPT farkı']];current.algorithms.forEach(a=>rows.push([a.name,current.total,current.frames,a.faults,a.hits,a.hit_ratio,a.gap_to_opt]));
 const text='\ufeff'+rows.map(r=>r.map(v=>'"'+String(v).replace(/"/g,'""')+'"').join(';')).join('\r\n');download(new Blob([text],{type:'text/csv;charset=utf-8'}),'SayfaSim_karsilastirma.csv');}
function jsonExport(){if(!current)return;download(new Blob([JSON.stringify({simulation:current,frame_analysis:analysisData},null,2)],{type:'application/json;charset=utf-8'}),'SayfaSim_sonuclar.json');}
async function htmlReport(){if(!current)return;const payload=getInput();$('download-report').disabled=true;
 try{const res=await fetch('/api/report',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});if(!res.ok){const data=await res.json();throw new Error(data.error||'Rapor üretilemedi.');}
 download(await res.blob(),'SayfaSim_tam_rapor.html');notify('✓ Python motorundan HTML rapor indirildi.');}catch(err){notify('Rapor hatası: '+err.message,true);}finally{$('download-report').disabled=false;}}
function applyExample(){if(!examples)return;const key=$('presets').value;$('refs').value=examples[key].join(' ');$('frames').value=3;notify('✓ Örnek dizi yüklendi. Çalıştır butonuna bas.');}
async function generateRefs(){controlsBusy(true);try{
 const result=await api('/api/generate',{kind:$('workload').value,length:Number($('length').value),pages:8,seed:361});$('refs').value=result.references.join(' ');notify(`✓ ${result.references.length} erişimlik ${result.kind} örneği üretildi.`);
 }catch(err){notify('Hata: '+err.message,true);}finally{controlsBusy(false);}}
async function uploadTxt(ev){const f=ev.target.files?.[0];if(!f)return;
 if(f.size>10000){notify('Hata: TXT dosyası en fazla 10 KB olabilir.',true);ev.target.value='';return;}
 try{$('refs').value=await f.text();notify('✓ TXT yüklendi. Girdiyi kontrol edip simülasyonu başlat.');}catch(err){notify('TXT okunamadı: '+err.message,true);}ev.target.value='';}
async function init(){try{
 const r=await fetch('/api/examples');if(!r.ok)throw new Error('Örnekler yüklenemedi.');examples=await r.json();setConnection(true,'Python API bağlı');await run();
 }catch(err){setConnection(false,'Sunucuya ulaşılamıyor');notify('Bağlantı hatası: '+err.message+' — Python sunucusunu başlatın.',true);}}
$('run').addEventListener('click',run);$('load-preset').addEventListener('click',applyExample);$('generate').addEventListener('click',generateRefs);$('file-upload').addEventListener('change',uploadTxt);
$('prev').addEventListener('click',()=>{stop();goto(step-1);});$('next').addEventListener('click',()=>{stop();goto(step+1);});$('play').addEventListener('click',play);$('speed').addEventListener('change',()=>{if(timer!==null){stop();play();}});
$('slider').addEventListener('input',e=>{stop();goto(Number(e.target.value));});$('algo-select').addEventListener('change',renderInspector);
$('export-csv').addEventListener('click',csvExport);$('export-json').addEventListener('click',jsonExport);$('download-report').addEventListener('click',htmlReport);
$('analyze-run').addEventListener('click',async()=>{try{$('analyze-run').disabled=true;await analyze();notify('✓ Çerçeve analizi güncellendi.');}catch(err){notify('Analiz hatası: '+err.message,true);}finally{$('analyze-run').disabled=false;}});
document.addEventListener('keydown',e=>{if(['INPUT','TEXTAREA','SELECT'].includes(document.activeElement?.tagName))return;if(e.key==='ArrowRight'){stop();goto(step+1);}if(e.key==='ArrowLeft'){stop();goto(step-1);}});
init();
