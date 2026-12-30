'use strict';
(() => {
 if(params.get('view')==='traces'){
   const target=new URL('evaluations.html',location.href);
   for(const key of ['agent','q'])if(params.has(key))target.searchParams.set(key,params.get(key));
   location.replace(target.href);
   return;
 }
 const host=$('#tb-results'), picker=$('#experiment'), query=$('#tb-search'), agent=$('#tb-agent');
 const options=$('.tb-options'), choices=$('#col-choices'), panels=all('details',options);
 const columns={rank:l('Rank','排名'),agent:l('Agent','智能体'),mean:l('Mean score','平均分'),median:l('Median','中位数'),sd:l('Mean judge SD','平均标准差'),reports:l('Reports','报告'),traces:l('Traces','轨迹')};
 const effortLabel=l('Reasoning effort','推理强度');
 const optional=['median','sd','reports','traces'];
 const hidden=new Set((params.get('hide')||'').split(',').filter(k=>optional.includes(k)));
 const byName=name=>TRACE_DATA.runs.filter(r=>r.name===name);
 let mode=['mg','gain'].includes(params.get('mode'))?params.get('mode'):'ar';
 let view=['replays','waffle'].includes(params.get('view'))?params.get('view'):'table';
 let sort=['agent','mean','median','sd','traces'].includes(params.get('sort'))?params.get('sort'):'mean';
 let asc=params.get('dir')==='asc', data=[], timer;
 picker.value=mode;
 query.value=params.get('q')||'';
 function listAgents(value){
   agent.length=1;
   STUDY.agents.forEach((a,i)=>{
     if(view==='replays'?byName(a.name).length:a[mode])agent.add(new Option(a.name,i));
   });
   agent.value=value||'';
   if(agent.selectedIndex<0)agent.selectedIndex=0;
 }
 listAgents(params.get('agent'));
 const fmtScore=v=>fmt(v,mode==='gain');
 function rows(){
  const ranked=STUDY.agents.map((a,i)=>({...a,i})).filter(a=>a[mode]).sort((a,b)=>b[mode].mean-a[mode].mean);
  const result=ranked.map((a,j)=>{
    const {mean,values,sd}=a[mode], scores=[...values].sort((a,b)=>a-b);
    const count=values.length;
    const effort=mode==='gain'?(a.efforts.ar===a.efforts.mg?a.efforts.ar:''):a.efforts[mode];
    return {...a,agent:a.name,rank:j+1,mean,median:(scores[19]+scores[20])/2,sd,effort,
      reports:count,traces:count};
  }).filter(a=>(agent.value===''||a.i===Number(agent.value))&&a.name.toLowerCase().includes(query.value.trim().toLowerCase()));
  if(view==='table')result.sort((a,b)=>(asc?1:-1)*(sort==='agent'?a.name.localeCompare(b.name):a[sort]-b[sort]));
  return result;
 }
 function table(items){
   const gain=mode==='gain';
   columns.mean=gain?l('Mean gain','平均增益'):l('Mean score','平均分');
   const col=Object.keys(columns).filter(c=>!hidden.has(c));
   const heading=col.map(c=>{
     const sortable=!['rank','reports'].includes(c),active=sort===c;
     const attr=active?' aria-sort="'+(asc?'ascending':'descending')+'"':'';
     return '<th scope="col" data-column="'+c+'"'+attr+'>'+(sortable?'<button data-sort="'+c+'">'+columns[c]+icon(active?(asc?'asc':'desc'):'sort')+'</button>':columns[c])+'</th>';
   }).join('');
   const exportCols=col.flatMap(c=>c==='agent'?['agent','effort']:[c]);
   data=[exportCols.map(c=>c==='effort'?effortLabel:columns[c]+(gain&&['reports','traces'].includes(c)?l(' (pairs)','（对）'):''))];
   const body=items.map(a=>{
     const profile='explore.html?mode='+mode+'&agent='+a.i;
     const stats={...a,mean:fmtScore(a.mean),median:fmtScore(a.median),sd:fmt(a.sd)};
     data.push(exportCols.map(c=>stats[c]));
     const effort=a.effort?' <span class="tb-effort" title="'+effortLabel+'">'+esc(a.effort)+'</span>':'';
     const mark=a.logo?'<img src="'+(zh?'../':'')+'assets/brands/'+esc(a.logo)+'" alt="">':'<i aria-hidden="true" data-initial="'+esc(a.name[0])+'"></i>';
     const link=(key,href)=>{
       const count=a[key]+(gain?l(' pairs',' 对'):'');
       return '<a class="tb-run-link" href="'+href+'" aria-label="'+esc(a.name)+' · '+columns[key]+' · '+count+'">'+
         '<span class="tb-secondary">'+columns[key]+'</span><span>'+(key==='traces'?icon('layers'):'')+count+'</span></a>';
     };
     const cells={...stats,
       agent:'<a class="tb-model" href="'+profile+'">'+mark+'<span>'+esc(a.name)+'</span></a>'+effort,
       mean:'<a class="tb-mean" href="'+profile+'"><b>'+stats.mean+'</b><span class="tb-meter"><i style="width:'+Math.abs(a.mean)+'%"></i></span></a>',
       median:'<span class="tb-secondary">'+columns.median+'</span>'+stats.median,
       sd:'<span class="tb-secondary">'+columns.sd+'</span>'+stats.sd,
       reports:link('reports','reports.html?scope=main&agent='+a.i+(gain?'':'&mode='+mode)),
       traces:link('traces','evaluations.html?agent='+a.i+'&scope=main&'+(gain?'compare=1':'mode='+mode))};
     return '<tr>'+col.map(c=>'<td data-column="'+c+'">'+cells[c]+'</td>').join('')+'</tr>';
   }).join('');
   host.innerHTML='<div class="tb-scroller" tabindex="0" role="region" aria-label="'+l('Leaderboard','排行榜')+'"><table class="tb-table"><thead><tr>'+heading+'</tr></thead><tbody>'+body+'</tbody></table></div>';
   all('[data-sort]',host).forEach(button=>button.onclick=()=>{
     const key=button.dataset.sort;
     asc=sort===key?!asc:key==='agent';sort=key;
     const left=host.firstChild.scrollLeft;
     render();host.firstChild.scrollLeft=left;
     $('[data-sort="'+key+'"]',host).focus({preventScroll:true});
   });
 }
 function render(){
   const isTrace=view==='replays',isTable=view==='table';
   const full=$('#tb-more');
   const active=!!(agent.value||query.value);
   $('.tb-mode').hidden=isTrace;
   $('#column-panel').hidden=!isTable;
   $('#tb-search').placeholder=isTrace?l('Agent or task','智能体或题目'):l('Agent','智能体');
   $('#filter-panel summary').classList.toggle('active',active);
   $('#column-panel summary').classList.toggle('active',!!hidden.size);
   all('[data-display]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.display===view));
   const navTrace=$('#nav a[href="evaluations.html"]');
   if(isTrace)navTrace.setAttribute('aria-current','page');else navTrace.removeAttribute('aria-current');
   save({view:isTable?null:view,mode:mode==='ar'?null:mode,q:query.value,agent:agent.value,sort:sort==='mean'?null:sort,dir:asc?'asc':null,hide:[...hidden].join(',')});
   host.replaceChildren();
   let caption='',count;
   if(isTrace){
     const runs=renderRunIndex(host,{query:query.value,agent:agent.value===''?null:Number(agent.value)});
     count=runs.length;
     if(active){
       all('a[href^="traces.html"]',host).forEach(a=>{
         const dest=new URL(a.href);
         if(agent.value)dest.searchParams.set('fromAgent',agent.value);
         if(query.value)dest.searchParams.set('fromQuery',query.value);
         a.href=dest.href;
       });
     }
     data=[[columns.agent,effortLabel,l('Task','题目'),l('Mode','模式'),l('Question','研究问题'),l('Score','得分'),'ID'],
       ...runs.map(r=>[r.name,r.effort||'',r.task,r.mode,TRACE_DATA.questions[r.id][+zh],fmt(r.score),r.id])];
     caption=l(count+' of '+TRACE_DATA.runs.length+' runs · Steps reconstructed from the submitted reports.',count+' / '+TRACE_DATA.runs.length+' 条轨迹 · 步骤依据提交报告整理。');
     full.href='evaluations.html'+(agent.value!==''?'?agent='+agent.value:'');
     full.innerHTML=l('All evaluations','全部评估记录')+icon('right');
   }else{
     const items=rows();count=items.length;
     if(count&&isTable)table(items);
     if(count&&!isTable){
       const labels=items.map(a=>a.effort?{...a,name:a.name+' · '+a.effort}:a);
       renderBenchWaffle(host,labels,mode);
       data=[[columns.agent,effortLabel,...items[0][mode].values.map((_,i)=>'T'+String(i+1).padStart(2,'0'))],
         ...items.map(a=>[a.name,a.effort,...a[mode].values.map(fmtScore)])];
     }
     caption=mode==='gain'?l('Guided minus autonomous scores, paired across 40 tasks.','40 题逐题配对，方法引导分减去自主科研分。'):l('Scores on 40 tasks, out of 100.','40 道研究题，单题满分 100 分。');
     if(isTable&&!hidden.has('sd'))caption+=' '+sdNote(mode);
     full.href='leaderboard.html?mode='+mode;
     full.innerHTML=l('Compare agents','对比智能体')+icon('right');
   }
   $('#tb-caption').textContent=caption;
   if(!isTrace){
     const extra=document.createElement('a');
     extra.href='evaluations.html?scope=extra';
     extra.textContent=l('Supplementary experiments','补充实验');
     $('#tb-caption').append(' ',extra);
   }
   $('#copy-results').disabled=!count;
   if(!count){
     host.innerHTML='<div class="tb-blank">'+l('No matching results. ','没有匹配的结果。 ')+'<button>'+l('Clear filters','清除筛选')+'</button></div>';
     $('button',host).onclick=reset;
   }
 }
 function reset(){query.value='';agent.value='';render()}
 optional.forEach(key=>{
   const label=document.createElement('label'),input=document.createElement('input');
   input.type='checkbox';input.checked=!hidden.has(key);
   input.onchange=()=>{
     if(input.checked)hidden.delete(key);else hidden.add(key);
     if(hidden.has(sort)){sort='mean';asc=false}
     render();
   };
   label.append(input,columns[key]);choices.append(label);
 });
 picker.onchange=()=>{mode=picker.value;listAgents(agent.value);render()};
 query.oninput=render;agent.onchange=render;
 $('#tb-reset').onclick=reset;
 all('[data-display]').forEach(b=>b.onclick=()=>{
   view=b.dataset.display;listAgents(agent.value);render();
 });
 panels.forEach(panel=>panel.addEventListener('toggle',()=>{
   if(panel.open&&panel.id==='filter-panel')query.focus({preventScroll:true});
 }));
 function closePanels(event){
   for(const panel of panels)if(panel.open&&!panel.contains(event.target))panel.open=false;
 }
 document.addEventListener('click',closePanels);
 document.addEventListener('focusin',closePanels);
 document.addEventListener('keydown',e=>{
   for(const panel of panels)if(panel.open&&e.key==='Escape'){panel.open=false;$('summary',panel).focus()}
 });
 async function copy(value){
   const msg=$('#tb-notice');
   clearTimeout(timer);
   msg.textContent=l('Copied','已复制');
   try{await navigator.clipboard.writeText(value)}
   catch{
     const box=document.createElement('textarea');box.value=value;
     box.readOnly=true;box.setAttribute('aria-label',l('Copy manually','手动复制'));
     msg.replaceChildren(box);msg.hidden=false;box.select();
     if(!document.execCommand('copy')){box.onblur=()=>msg.hidden=true;return}
     msg.textContent=l('Copied','已复制');
   }
   msg.hidden=false;timer=setTimeout(()=>msg.hidden=true,1600);
 }
 $('#copy-results').onclick=()=>copy(data.map(row=>row.join('\t')).join('\n'));
 $('#copy-view').onclick=()=>copy(location.href);
 render();
 host.querySelector('.tb-table')?.classList.add('tb-entering');
})();
