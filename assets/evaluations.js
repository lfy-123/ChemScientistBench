'use strict';
(() => {
 const tasks=new Map(STUDY.tasks.map(t=>[t.id,t]));
 const agents=STUDY.agents, models=agents.map(a=>a.name);
 const state=runStatusLabels;
 const fields={q:$('#ev-search'),mode:$('#ev-method'),effort:$('#ev-effort'),run:$('#ev-run'),scope:$('#ev-scope'),status:$('#ev-status'),proof:$('#ev-proof'),agent:$('#ev-select')};
 const main=$('#ev-rows');
 const taskName=r=>nameOf(tasks.get(r.task));
 const path=q=>'evaluations.html'+(q.size?'?'+q:'');
 function link(values, keep=true){
   const q=new URLSearchParams(keep?params:'');
   for(const [k,v] of Object.entries(values))if(v==null||v==='')q.delete(k);else q.set(k,v);
   return esc(path(q));
 }
 const configKey=r=>[r.mode,r.effort||'na',r.run,r.main?'main':'extra'].join('-');
 const scope=studyLabel;
 const mode=r=>r.mode==='ar'?l('Autonomous','自主科研'):l('Guided','方法引导');
 const condition=r=>[mode(r),r.effort].filter(Boolean).join(' · ');
 const tabLabel=r=>r.name==='Nex-N2.6'&&r.mode==='ar'?condition(r)+' · '+scope(r):condition(r);
 const buckets=agents.map(a=>a.configs.map(c=>({...c,name:a.name,key:configKey(c)})));
 const records=[...REPORT_INDEX].sort((a,b)=>a.task.localeCompare(b.task));
 const sample=items=>items.length+l(' runs',' 次运行');
 const average=items=>items.reduce((n,r)=>n+r.score,0)/items.length;
 const item=params.get('case'), twins=params.get('duo');
 if(twins){comparisonDetail(twins);return}
 if(item!==null){detail(records.find(r=>r.id===item));return}

 for(const [k,v] of Object.entries(state))fields.status.add(new Option(v,k));
 fields.agent.add(new Option(l('All models','全部模型'),''));
 models.forEach((n,i)=>fields.agent.add(new Option(n,i)));
 let active=params.get('group'), compare=params.get('compare')==='1', other=params.get('versus');
 const legacy={ar:{mode:'ar',scope:'main'},mg:{mode:'mg',scope:'main'},high:{effort:'High'},repeat:{mode:'ar',run:'repeat'}}[params.get('method')];
 if(legacy?.run)fields.run.add(new Option(l('Repeat trials','重复运行'),'repeat'));
 for(const [key,field] of Object.entries(fields)){
   field.value=params.get(key)??legacy?.[key]??'';
   if(field.tagName==='SELECT'&&field.selectedIndex<0){
     const matching=Array.from(field.options).find(o=>o.value.toLowerCase()===params.get(key)?.toLowerCase());
     field.value=matching?.value||'';
   }
 }
 function chart(row){
  return '<span class="ev-chart" aria-hidden="true">'+row.panel.map(v=>'<i style="height:'+v+'%"></i>').join('')+'</span>';
 }
 function row(r){
   const available=[r.geometries?icon('layers')+r.geometries+' '+l('structures','个构型'):'',
     r.investigations?icon('book')+r.investigations+' '+l('steps','个研究步骤'):'',
     r.plots?icon('chart')+esc(r.metric):''].join('');
   return '<a class="ev-row" href="'+link({case:r.id})+'"><span class="ev-task">'+r.task+'</span><span class="ev-research">'+esc(taskName(r))+(available?'<small class="ev-visuals">'+available+'</small>':'')+'</span>'+
    '<span class="ev-state '+(r.status==='completed'?'':'partial')+'">'+state[r.status]+'</span>'+
    '<span class="ev-grade">'+chart(r)+'<b>'+fmt(r.score)+'</b></span><span class="ev-calls">'+icon('pulse')+' '+r.events+' '+l('calls','次调用')+((r.unmatched||r.gaps.length)?' *':'')+'</span>'+icon('next')+'</a>';
 }
 const blank=()=>'<div class="ev-empty">'+l('No matching evaluations.','没有符合条件的评估。')+' <button data-reset>'+l('Reset','重置')+'</button></div>';
 function summary(c){
   return '<span>'+sample(c.rows)+' · '+l('Mean ','均分 ')+fmt(average(c.rows))+'</span>';
 }
 function modelBlock(i,groups,selected){
   const allGroups=selected&&groups.length>1;
   const tabs=allGroups?'<div class="ev-tabs" role="group" aria-label="'+l('Configuration','实验配置')+'">'+groups.map(c=>
     '<button data-group="'+c.key+'" aria-pressed="'+(!compare&&active===c.key)+'">'+(c.effort&&groups.every(g=>g.mode===c.mode)?c.effort:tabLabel(c))+' <small>('+c.rows.length+')</small></button>').join('')+
     '<button data-group="all" aria-pressed="'+(!compare&&active==='all')+'">'+l('All groups','全部分组')+'</button>'+
     '<button data-compare aria-pressed="'+compare+'">'+icon('compare')+l('Compare','对比')+'</button></div>':'';
   const allLink=selected&&groups.length<buckets[i].length?'<button data-expand>'+l('All configurations','查看全部配置')+icon('right')+'</button>':'';
   const head='<h2><a href="'+link({agent:i,group:null,compare:null,versus:null})+'">'+esc(models[i])+'</a>'+allLink+'<span>'+(groups.length>1?groups.length+l(' groups',' 组')+' · ':'')+sample(groups.flatMap(c=>c.rows))+'</span></h2>';
   const sections=groups.filter(c=>!allGroups||active==='all'||active===c.key).map(c=>{
     const title=condition(c);
     const label=selected?esc(title):'<a href="'+link({agent:i,group:c.key})+'">'+esc(title)+icon('right')+'</a>';
     return '<section class="ev-config"><h3>'+label+'<small>'+scope(c)+'</small>'+summary(c)+'</h3>'+c.rows.map(row).join('')+'</section>';
   }).join('');
   return '<section class="ev-group">'+head+tabs+(compare?compareBlock(groups):sections)+'</section>';
 }
 function matched(groups){
   const a=groups.find(g=>g.key===active), b=groups.find(g=>g.key===other);
   const rows=new Map(b.rows.map(r=>[r.task,r]));
   return a.rows.filter(r=>rows.has(r.task)).map(r=>[r,rows.get(r.task)]);
 }
 function compareBlock(groups){
   const pairs=matched(groups);
   const select=(label,key,code)=>'<label><b>'+label+'</b><select id="ev-'+code+'">'+groups.map(c=>
    '<option value="'+c.key+'"'+(key===c.key?' selected':'')+'>'+esc(condition(c))+' · '+scope(c)+'</option>').join('')+'</select></label>';
   const bar='<div class="ev-pickers">'+select('A',active,'first')+select('B',other,'second')+'</div>';
   if(!pairs.length)return bar+'<p class="ev-empty">'+l('No matching pairs.','当前筛选条件下没有可配对的题目。')+'</p>';
   const ma=average(pairs.map(p=>p[0])), mb=average(pairs.map(p=>p[1]));
   const up=pairs.filter(([a,b])=>b.score>a.score).length,down=pairs.filter(([a,b])=>b.score<a.score).length;
   const scores='<div class="ev-pair-summary"><b>A '+fmt(ma)+' '+icon('right')+' B '+fmt(mb)+'</b><b>'+l('Mean change ','平均变化 ')+fmt(mb-ma,true)+'</b><span>'+pairs.length+l(' pairs',' 道配对题')+' · '+up+l(' higher',' 道上升')+' · '+down+l(' lower',' 道下降')+(pairs.length>up+down?' · '+(pairs.length-up-down)+l(' tied',' 道持平'):'')+'</span></div>';
   return bar+scores+'<div class="ev-twins"><div><span>'+l('Task','题目')+'</span><span>A</span><span>B</span><span>B − A</span></div>'+
     pairs.map(([a,b])=>'<a href="'+link({duo:a.id+','+b.id})+'"><span>'+a.task+' · '+esc(taskName(a))+'</span><b>'+fmt(a.score)+'</b><b>'+fmt(b.score)+'</b><b class="'+(b.score>a.score?'up':b.score<a.score?'down':'')+'">'+fmt(b.score-a.score,true)+'</b>'+icon('next')+'</a>').join('')+'</div>';
 }
 function render(){
   const f=Object.fromEntries(Object.entries(fields).map(([k,el])=>[k,el.value]));
   const words=f.q.toLowerCase().trim().split(/\s+/);
   const match={steps:r=>r.investigations,plots:r=>r.plots,structures:r=>r.geometries,partial:r=>r.unmatched||r.gaps.length,featured:r=>r.trace,recovered:r=>r.recovered||r.completions};
   const filtered=records.filter(r=>(!f.mode||f.mode===r.mode)&&(!f.scope||r.main===(f.scope==='main'))&&
     (!f.effort||(r.effort||'none')===f.effort)&&(!f.run||(f.run==='repeat'?r.run>1:String(r.run)===f.run))&&
     (!f.status||f.status===r.status)&&(!f.proof||match[f.proof](r))&&
     words.every(w=>[r.task,r.id,r.name,tasks.get(r.task).title,tasks.get(r.task).zh,r.effort].some(v=>v.toLowerCase().includes(w))));
   const allGroups=buckets.map(gs=>gs.map(c=>({...c,rows:filtered.filter(r=>r.name===c.name&&configKey(r)===c.key)})).filter(g=>g.rows.length));
   const single=f.agent!=='',current=single?allGroups[+f.agent]:[];
   if(!single||current.length<2)compare=false;
   if(!current.some(c=>c.key===active)&&(compare||active!=='all'))active=current[0]?.key;
   if(compare&&(!current.some(c=>c.key===other)||other===active))other=current.find(c=>c.key!==active).key;
   const visible=compare?matched(current).flat():(single?current.filter(c=>active==='all'||c.key===active):allGroups.flat()).flatMap(c=>c.rows);
   save({...f,method:null,group:current.length>1?active:null,compare:compare?1:null,versus:compare?other:null});
   const nav=$('#ev-models');
   nav.replaceChildren(...['',...models].map((name,i)=>{
     const val=name?String(i-1):'',text=name||l('All models','全部模型'),count=name?allGroups[i-1].reduce((n,c)=>n+c.rows.length,0):filtered.length;
     fields.agent.options[i].text=text+' · '+count;
     const b=document.createElement('button');b.dataset.index=val;b.innerHTML='<span>'+esc(text)+'</span><span>'+count+'</span>';
     b.setAttribute('aria-pressed',f.agent===val);
     b.onclick=()=>{fields.agent.value=val;fields.agent.oninput();$('#ev-list').scrollIntoView({block:'start'});nav.children[i].focus({preventScroll:true})};
     return b;
   }));
   $('#ev-summary').textContent=[sample(visible),visible.filter(r=>r.main).length+l(' main',' 次主实验'),visible.filter(r=>!r.main).length+l(' supplementary',' 次补充实验'),visible.reduce((n,r)=>n+r.events,0).toLocaleString('en-US')+l(' calls',' 次调用')].join(' · ');
   $('#ev-featured').textContent=visible.filter(r=>r.status==='budget_exhausted').length+l(' budget exhausted',' 次预算耗尽');
   $('#ev-export').disabled=!visible.length;
   $('#ev-export').onclick=()=>download(visible);
   main.innerHTML=allGroups.map((groups,i)=>groups.length&&(!single||i===+f.agent)?modelBlock(i,groups,single):'').join('')||blank();
   all('[data-group]',main).forEach(b=>b.onclick=()=>{active=b.dataset.group;compare=false;render();$('[data-group="'+active+'"]',main)?.focus({preventScroll:true})});
   const toggle=$('[data-compare]',main);
   if(toggle)toggle.onclick=()=>{compare=!compare;render();$('[data-compare]',main).focus({preventScroll:true})};
   const expand=$('[data-expand]',main);
   if(expand)expand.onclick=()=>{for(const k of ['mode','effort','run','scope','status','proof','q'])fields[k].value='';active='all';compare=false;render()};
   if(compare){
     $('#ev-first').onchange=e=>{if(e.target.value===other)other=active;active=e.target.value;render();$('#ev-first').focus({preventScroll:true})};
     $('#ev-second').onchange=e=>{if(e.target.value===active)active=other;other=e.target.value;render();$('#ev-second').focus({preventScroll:true})};
   }
   if($('[data-reset]',main))$('[data-reset]',main).onclick=reset;
 }
 function reset(){for(const field of Object.values(fields))field.value='';active=other=null;compare=false;render()}
 for(const field of Object.values(fields))field.oninput=()=>{if(field===fields.agent){active=other=null;compare=false}render()};
 $('#ev-clear').onclick=reset;
 render();
 function download(items){
  const header=['case_id','model','task','mode','main','run','effort','status','scientific_score','worksheet',...['Sol','DeepSeek','Qwen'].flatMap(j=>[1,2,3].map(n=>j+' '+n)),'responses','evaluation_hours','jobs','jobs_normal','tool_calls','successes','report_sections','missing_returns','sequence_gaps','via_trace','returns_via_trace','log_span_seconds','structures','numeric_series','investigations','source_status'];
  const data=items.map(r=>[r.id,r.name,r.task,r.mode,r.main,r.run,r.effort,r.status,r.score,r.sheet,...r.panel,r.usage?.responses,r.usage?.hours,r.usage?.jobs,r.usage?.normal,r.events,r.success,r.sections,r.unmatched,r.gaps.join(' '),r.recovered,r.completions,r.seconds,r.geometries,r.plots,r.investigations,r.sourceStatus||r.status]);
  const body=[header,...data].map(row=>row.map(v=>'"'+String(v??'').replaceAll('"','""')+'"').join(',')).join('\r\n');
  const href=URL.createObjectURL(new Blob(['\ufeff'+body],{type:'text/csv;charset=utf-8'}));
  const link=document.createElement('a');link.href=href;link.download='ChemScientistBench-'+items.length+'.csv';link.click();
  setTimeout(()=>URL.revokeObjectURL(href),1000);
 }
 function loadRecord(r,done,fail){
   const script=document.createElement('script');
   script.src=(zh?'../':'')+'assets/library/'+r.id+'.js';
   script.onerror=fail;
   script.onload=()=>script.report?.id===r.id?done(script.report):fail();
   document.head.append(script);
 }
 function showDetail(r){
   $('#ev-list').hidden=true;$('#ev-detail').hidden=false;
   const model=$('#ev-model-link');
   if(!r){$('#ev-content').textContent=l('Evaluation unavailable.','无法读取该评估记录。');return}
   model.href=path(new URLSearchParams({agent:models.indexOf(r.name)}));model.textContent=r.name;
   document.title=r.name+' · '+r.task+' · ChemScientistBench';
   const back=new URLSearchParams(params);
   for(const k of ['case','duo','peer','section','tab','call','structure','plot','investigation','line','side'])back.delete(k);
   if(params.has('peer')){
     back.set('duo',params.get('peer'));
     if(params.get('side')==='b')back.set('side','b');
     $('#ev-return').lastChild.textContent=l(' Back to comparison',' 返回对比');
   }
   $('#ev-return').href=back.size?path(back):model.href;
   return $('#ev-content');
 }
 function comparisonDetail(ids){
   const pair=ids.split(',').map(id=>records.find(r=>r.id===id));
   const [a,b]=pair;
   if(pair.length!==2||!a||!b||a===b||a.task!==b.task||a.name!==b.name)return showDetail(null);
   const dest=showDetail(a);
   dest.innerHTML='<div class="ev-pair-title"><h1>'+a.task+' · '+esc(taskName(a))+'</h1><span>'+l('Score change','分数变化')+' '+fmt(b.score-a.score,true)+'</span></div><div class="ev-side"></div>';
   const side=$('.ev-side',dest);
   const toggle=document.createElement('div');
   toggle.className='ev-toggle';
   side.before(toggle);
   function setSide(key){
     side.dataset.visible=key;
     all('button',toggle).forEach(b=>b.setAttribute('aria-pressed',b.dataset.side===key));
   }
   pair.forEach((r,i)=>{
     const button=document.createElement('button');
     button.dataset.side=i?'b':'a';
     button.textContent=(i?'B':'A')+' · '+(r.effort||tabLabel(r))+' · '+fmt(r.score);
     button.onclick=()=>{
       setSide(button.dataset.side);
       save({side:i?'b':null});
       if(toggle.getBoundingClientRect().top<68)toggle.scrollIntoView({block:'start'});
     };
     toggle.append(button);
     const panel=document.createElement('section');
     side.append(panel);
     const target=additional=>{const q=new URLSearchParams({...Object.fromEntries(params),case:r.id,peer:ids,side:button.dataset.side,...additional});q.delete('duo');return path(q)};
     panel.innerHTML='<div class="ev-side-head"><h2>'+(i?'B':'A')+' · '+esc(condition(r))+'</h2><b>'+fmt(r.score)+'</b></div>'+
       '<div class="ev-side-meta">'+scope(r)+' · '+state[r.status]+' · '+r.events+l(' calls',' 次调用')+'</div>'+
       '<div class="ev-side-links"><a href="'+esc(target({}))+'">'+l('Full run','运行详情')+icon('right')+'</a>'+
       '<a href="'+esc(target({tab:'log'}))+'">'+l('Execution log','执行日志')+icon('right')+'</a></div>'+
       '<div class="ev-science"></div>';
     const host=$('.ev-science',panel);
     loadRecord(r,report=>renderScienceComparison(host,report.science,line=>location.href=target({tab:'source',line})),
       ()=>host.textContent=l('Evaluation unavailable.','无法读取该评估记录。'));
   });
   setSide(params.get('side')==='b'?'b':'a');
 }
 function detail(r){
   const dest=showDetail(r);
   if(!dest)return;
   loadRecord(r,report=>{
     renderEvaluation(dest,r,report);
     const destinations=all('a[href^="reports.html"],a[href^="traces.html"]',dest);
     for(const a of destinations){
       const update=()=>{const url=new URL(a.href);url.searchParams.set('fromEval',params.toString());a.href=url.href};
       update();a.addEventListener('click',update);
     }
     events(r);
   },()=>dest.textContent=l('Evaluation unavailable.','无法读取该评估记录。'));
 }
 function events(r){
  const container=$('#eval-events'),u=r.usage;
  if(u&&u.hours!=null&&u.responses!=null){
   const metrics=[[l('Model responses','模型响应'),u.responses],[l('Evaluation time','评估用时'),fmt(u.hours)+' h'],[l('Normal jobs / total','正常完成作业 / 全部作业'),u.jobs==null?l('Not recorded','无记录'):u.normal+' / '+u.jobs]];
   container.innerHTML='<div class="ev-use">'+metrics.map(([k,v])=>'<span>'+k+' <b>'+v+'</b></span>').join('')+'<span>'+esc(u.sheet)+'</span></div>';
  }
  if(!u||u.hours==null)container.innerHTML='<p>'+l('Final resource totals unavailable.','缺少可核验的最终资源统计。')+'</p>';
  if(r.events==null){
   container.insertAdjacentHTML('beforeend','<p>'+l('No verified tool-call log is available for this run.','本次运行暂无可核验的逐次调用日志。')+'</p>');
   return;
  }
  const log=document.createElement('div');container.append(log);
  const script=document.createElement('script');
  script.src=(zh?'../':'')+'assets/timeline/'+r.id+'.js';
  const error=()=>{log.textContent=l('Cannot verify this log.','未能验证调用日志。')};
  script.onerror=error;
  script.onload=()=>{
   const value=script.trace;
   if(!value||value.id!==r.id||value.events.length!==r.events)return error();
   renderExecutionLog(log,r,value.events);
  };
  document.head.append(script);
 }
})();
