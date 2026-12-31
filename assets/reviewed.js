'use strict';
(() => {
 const entries=(STUDY.reviewed||[]).filter(x=>x.details);
 if(!entries.length)return;
 const reportPage=page==='reports', base=zh?'../assets/':'assets/';
 const selection=entries.find(x=>x.issue===Number(params.get('submission')));
 const path=(a,task,tab)=>'evaluations.html?submission='+Number(a.issue)+'&task='+task+'&tab='+tab;
 const mode=a=>a.ar?'ar':'mg';
 const label=a=>[a.name,a.harness,mode(a).toUpperCase(),a.efforts[mode(a)],a.submitter].filter(Boolean).join(' · ');
 if(!selection){
  if(params.has('case')||params.has('duo'))return;
  const area=$(reportPage?'#library-index':'#ev-list');
  if(!area)return;
  const group=document.createElement('details');
  group.className='rv-list';
  group.innerHTML='<summary>'+l('Reviewed submissions','已审核的外部提交')+' · '+entries.length+' '+icon('down')+'</summary>';
  for(const a of entries){
   const link=document.createElement('a');link.textContent=label(a);
   link.href=path(a,'T01',reportPage?'report':'study');group.append(link);
  }
  area.prepend(group);return;
 }
 const a=selection, scores=a[mode(a)].values;
 const tasks=STUDY.tasks.filter(t=>/^T(0[1-9]|[1-3][0-9]|40)$/.test(t.id)).sort((x,y)=>x.id.localeCompare(y.id));
 const current=tasks.find(t=>t.id===params.get('task'))||tasks[0];
 const tabs={study:l('Research','研究过程'),tools:l('Tool calls','工具时间线'),report:l('Report','研究报告'),scores:l('Grading','评分详情')};
 const tab=Object.hasOwn(tabs,params.get('tab'))?params.get('tab'):'study';
 const root=$('#content');
 root.innerHTML='<section class="wrap ev-shell rv"><div class="rv-bar"><a href="leaderboard.html?mode='+mode(a)+'">'+icon('left')+l('Leaderboard','排行榜')+'</a><a href="https://github.com/lfy-123/ChemScientistBench/issues/'+a.issue+'">GitHub #'+a.issue+' '+icon('external')+'</a></div>'+
  '<h1>'+esc(label(a))+'</h1><select id="rv-task" aria-label="'+l('Task','题目')+'"></select><h2>'+current.id+' · '+nameOf(current)+'</h2><div id="rv-stat"></div>'+
  '<div class="rv-tabs" role="navigation">'+Object.entries(tabs).map(([id,title])=>'<a '+(id===tab?'aria-current="page"':'')+' href="'+esc(path(a,current.id,id))+'">'+title+'</a>').join('')+'</div><div id="rv-body">'+l('Loading…','加载中…')+'</div></section>';
 const chooser=$('#rv-task'), host=$('#rv-body');
 tasks.forEach((t,i)=>{if(Number.isFinite(scores[i]))chooser.add(new Option(t.id+'   '+fmt(scores[i])+' / 100',t.id))});
 chooser.value=current.id;chooser.onchange=()=>location.assign(path(a,chooser.value,tab));
 document.title=a.name+' · '+current.id+' · ChemScientistBench';
 function add(parent,tag,text,cls){
  const el=document.createElement(tag);if(text!=null)el.textContent=text;
  if(cls)el.className=cls;parent.append(el);return el;
 }
 const str=v=>Array.isArray(v)?v.map(str).join(' · '):v&&typeof v==='object'?Object.entries(v).map(([k,x])=>k+': '+str(x)).join(' · '):String(v??'');
 function line(parent,key,value){
  if(value==null||value==='')return;
  const p=add(parent,'p');add(p,'strong',key+'  ');p.append(str(value));
 }
 function study(record){
  const d=record.scientific||{}, media=record.media||{};
  const steps=[d.decision_log,d.investigations].find(x=>Array.isArray(x)&&x.length)||[];
  const grid=add(host,'div',null,'rv-grid');
  const main=add(grid,'div');
  if(steps.length){
   add(main,'h3',l('Research decisions','研究决策')+' · '+steps.length);
   for(const [i,s] of steps.entries()){
    const el=add(main,'details');el.open=i===0;
    add(el,'summary',String(i+1).padStart(2,'0')+'  '+str(s.purpose_or_prediction||s.purpose||s.id||s.investigation_id));
    line(el,l('Method','方法'),s.planned_discriminator||s.method);
    line(el,l('Result','结果'),s.observed_evidence||s.outcome);
    line(el,l('Decision','决策'),s.decision_after_evidence||s.next_decision);
    line(el,l('Records','记录'),s.record_ids);
   }
  }else{
   add(main,'h3',l('Research report','研究报告'));
   const text=add(main,'div',null,'rv-paper');text.innerHTML=record.report;
  }
  const side=add(grid,'aside');
  if(media.frames?.length){
   const panel=add(side,'section',null,'sc-molecule');
   const controls=add(panel,'div',null,'sc-tools');
   const sel=add(controls,'select');sel.setAttribute('aria-label',l('Molecular structure','分子构型'));
   media.frames.forEach((f,i)=>sel.add(new Option((i+1)+' · '+f.name,i)));
   const reset=add(controls,'button');reset.innerHTML=icon('rotate');reset.title=l('Reset orientation','恢复视角');
   const viewer=mountEvalMolecule(add(panel,'div',null,'sc-viewer'),media.frames);
   const caption=add(panel,'p',null,'sc-legend');
   sel.onchange=()=>{const f=media.frames[sel.selectedIndex];viewer.show(sel.selectedIndex);caption.textContent=f.ref+' · '+f.atoms.length+l(' atoms · bonds estimated',' 个原子 · 连线按距离估算')};
   reset.onclick=()=>viewer.reset();sel.onchange();
  }
  for(const figure of media.figures||[]){
   const img=add(side,'img');img.src='data:image/jpeg;base64,'+figure.jpeg;img.alt=figure.ref;
   add(side,'small',figure.ref);
  }
  const results=Array.isArray(d.results)?d.results:Array.isArray(d.evidence)?d.evidence:[];
  if(results.length){
   add(side,'h3',l('Computed results','计算结果')+' · '+results.length);
   for(const r of results){
    const el=add(side,'details');
    add(el,'summary',[r.observable||r.description||r.evidence_id||r.id,r.value!=null?str(r.value):'',r.unit].filter(Boolean).join(' '));
    line(el,l('Evidence','证据'),r.definition_and_reference);
    line(el,l('Conditions','条件'),r.conditions);
    line(el,l('Quantities','数值'),r.quantities);
    line(el,l('Records','记录'),r.record_ids||r.investigation_ids);
   }
  }
  if(!side.childElementCount)side.remove();
 }
 function tools(record){
  const field=add(host,'input');field.type='search';field.placeholder=l('Search tool, software or job ID','搜索工具、软件或作业编号');
  const count=add(host,'p'), list=add(host,'div');
  function render(){
   list.replaceChildren();
   const items=record.events.filter(e=>JSON.stringify(e).toLowerCase().includes(field.value.trim().toLowerCase()));
   count.textContent=items.length+' / '+record.events.length;
   for(const e of items){
    const el=add(list,'details'), req=e.request||{},result=e.outcome||{};
    add(el,'summary',[e.sequence,e.tool,req.software_id||req.label||req.backend_id,result.job_status||result.status||e.status,e.duration_seconds!=null?Number(e.duration_seconds).toFixed(2)+'s':''].filter(x=>x!=null&&x!=='').join(' · '));
    line(el,l('Started','开始'),e.started_at);
    for(const [k,v] of Object.entries(req))line(el,k,v);
    for(const [k,v] of Object.entries(result))line(el,k,v);
    line(el,l('Jobs','作业'),e.jobs?.join(', '));
   }
  }
  field.oninput=render;render();
 }
 function grading(record){
  Object.entries(record.judges).forEach(([judge,rounds],i)=>{
   add(host,'h3',judge+' · '+fmt(record.task.panel.judge_means[i]));
   for(const row of rounds){
    const el=add(host,'details');
    add(el,'summary',l('Round ','第 ')+row.round+l(' · ',' 轮 · ')+fmt(row.score)+' / 100');
    for(const c of row.criteria){
     add(el,'h4',c.id+' · '+c.score+' / '+c.max_score);
     if(c.rationale)add(el,'p',str(c.rationale));
     if(c.evidence_ids?.length)line(el,l('Evidence','证据'),c.evidence_ids);
    }
   }
  });
 }
 function display(r){
  const t=r.task, u=t.usage;
  $('#rv-stat').textContent=[fmt(t.panel.score)+' / 100','SD '+fmt(t.panel.judge_sd),runStatusLabels[t.status],u.calls+l(' calls',' 次调用'),u.jobs+l(' jobs',' 个作业'),u.time?.used_seconds!=null?Math.round(u.time.used_seconds)+'s':''].filter(Boolean).join(' · ');
  host.replaceChildren();
  if(tab==='report'){host.className='rv-paper';host.innerHTML=r.report}
  else if(tab==='tools')tools(r);
  else if(tab==='scores')grading(r);
  else study(r);
 }
 const script=document.createElement('script');
 script.src=base+'reviewed/'+Number(a.issue)+'/'+current.id+'.js';
 script.onload=()=>display(window.reviewRecord);
 script.onerror=()=>{host.textContent=l('Report data unavailable.','报告数据暂不可用。')};
 document.head.append(script);
})();
