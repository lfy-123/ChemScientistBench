'use strict';
const $=(q,el=document)=>el.querySelector(q), all=(q,el=document)=>[...el.querySelectorAll(q)];
const zh=document.documentElement.lang==='zh-CN', l=(en,cn)=>zh?cn:en;
const page=document.body.dataset.page, params=new URLSearchParams(location.search);
const runStatusLabels={
  completed:l('Completed','正常结束'),
  budget_exhausted:l('Budget exhausted','预算耗尽')
};
const fmt=(x,gain=false)=>(gain&&x>0?'+':'')+x.toFixed(2);
// Supplementary Data 1: three consecutive rounds per judge, in Sol / DeepSeek / Qwen order.
function judgeMeans(panel){
  if(panel.length!==9||!panel.every(Number.isFinite))throw new Error('Expected nine numeric ratings');
  return [0,3,6].map(i=>(panel[i]+panel[i+1]+panel[i+2])/3);
}
function judgeSD(means){
  const mean=means.reduce((sum,x)=>sum+x,0)/means.length;
  return Math.sqrt(means.reduce((sum,x)=>sum+(x-mean)**2,0)/(means.length-1));
}
function sdNote(mode){
  return mode==='gain'
    ?l('Mean judge SD averages the 40 sample SDs of the three judges’ individual gains (guided mean minus autonomous mean).','每题按同一裁判的两种模式均分之差计算增益，求三位裁判增益的样本标准差，再对 40 题取算术平均。')
    :l('For each task, take the sample SD of three judges’ means (three rounds each). Mean judge SD is the arithmetic mean of these 40 SDs.','每位裁判的三次评分先取均分，每题计算三位裁判均分的样本标准差，再对 40 题取算术平均。');
}
const icon=s=>'<svg class="icon" aria-hidden="true"><use href="#i-'+s+'"/></svg>';
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const nameOf=t=>esc(zh?t.zh:t.title);
const label=t=>esc(t.theme[+zh]);
const alt=$('.language'), altPath=alt.getAttribute('href');
function language(){alt.setAttribute('href',altPath+location.search+location.hash)}
function save(changes){
  for(const [k,v] of Object.entries(changes)){
    if(v===null||v==='')params.delete(k);else params.set(k,v);
  }
  const link=location.pathname+(params.size?'?'+params:'')+location.hash;
  try{history.replaceState(null,'',link)}catch{}
  language();
}
language();
if((page==='reports'||page==='evaluations')&&params.get('status')==='suspended_infrastructure'){
  // Old links selected only this one evaluation.
  save({status:'budget_exhausted',q:params.get('q')||'T07 GPT-6-astra Medium'});
}
window.addEventListener('hashchange',language);
setAppearance(document.documentElement.dataset.choice);
all('[data-appearance]').forEach(btn=>btn.onclick=()=>setAppearance(btn.dataset.appearance,true));
const menu=$('#menu'),navigation=$('#nav');
const resources=$('.resources',navigation);
function setNav(open){
  resources.open=false;
  navigation.classList.toggle('open',open);
  menu.setAttribute('aria-expanded',open);
  menu.setAttribute('aria-label',open?l('Close menu','关闭菜单'):l('Menu','菜单'));
  menu.innerHTML=icon(open?'close':'down');
}
menu.onclick=()=>{
  const open=!navigation.classList.contains('open');
  setNav(open);
  if(open)navigation.querySelector('a').focus({preventScroll:true});
};
function closeMenus(event){
  if(!resources.contains(event.target))resources.open=false;
  // The toggle replaces its SVG during the click, so use the original event path.
  if(navigation.classList.contains('open')&&!navigation.contains(event.target)&&!event.composedPath().includes(menu))setNav(false);
}
document.addEventListener('click',closeMenus);
document.addEventListener('focusin',closeMenus);
document.addEventListener('keydown',e=>{
  if(e.key==='Escape'&&resources.open){resources.open=false;$('summary',resources).focus();return}
  if(e.key==='Escape'&&navigation.classList.contains('open')){setNav(false);menu.focus()}
});
matchMedia('(max-width:1023px)').addEventListener('change',()=>setNav(false));
all('.copy-link,[data-copy-command]').forEach(btn=>btn.onclick=async()=>{
  const target=new URL(location.href);
  if(btn.closest('#comparison'))target.hash='comparison';
  const value=btn.hasAttribute('data-copy-command')?$('pre code',btn.closest('.run-command')).textContent:target.href;
  const old=btn.innerHTML;
  try{await navigator.clipboard.writeText(value)}
  catch{
    const box=document.createElement('textarea');
    box.value=value;box.readOnly=true;box.rows=4;
    box.setAttribute('aria-label',l('Copy manually','手动复制'));
    btn.after(box);box.select();box.onblur=()=>box.remove();return;
  }
  btn.style.minWidth=btn.offsetWidth+'px';
  btn.setAttribute('aria-live','polite');btn.textContent=l('Copied','已复制');
  setTimeout(()=>{btn.innerHTML=old;btn.style.minWidth='';btn.removeAttribute('aria-live')},1600);
});
all('[data-answer]').forEach(b=>b.onclick=()=>{
  const wrap=b.closest('.quiz');
  wrap.dataset.focus=b.dataset.answer;
  all('button',wrap).forEach(o=>o.setAttribute('aria-pressed',o===b));
  $('.answer',wrap).textContent=b.dataset.answer==='barrier'?
    l('Yes. Comparing activation barriers tests which route is faster. The report measured the energy change between endpoints instead.', '正确。比较活化能垒才能判断路径快慢，而报告给出了起点与终点的能量变化。'):
    l('Reaction energy compares endpoints. Even a lower-energy product can form more slowly if the pathway has a higher barrier.', '反应能比较的是起点与终点。即便产物能量更低，如果路径能垒更高，形成速度仍可能更慢。');
});
if(page==='cases'){
  const entries=all('[data-id="T08"] article:first-child .scroll-table:first-of-type tbody tr');
  for(const row of entries){
    const i=[13,2,0].find(n=>document.getElementById('T08-'+n).querySelector('summary').textContent.includes(row.cells[0]?.textContent.trim()));
    if(i===undefined||row.cells.length!==4)continue;
    for(const k of [0,2,3]){
      const link=document.createElement('a');
      link.href=k?'tasks.html?id=T08&panel=scores&agent='+i:'#T08-'+i;
      link.append(...row.cells[k].childNodes);row.cells[k].append(link);
    }
  }
  const evidence=Array.from(document.querySelectorAll('#T22-7 article strong')).find(n=>n.textContent.startsWith('Evidence base'));
  if(evidence)evidence.parentElement.id='T22-7-evidence';
  for(const report of all('.report')){
    const article=report.querySelector('article');
    const toc=document.createElement('details');
    const summary=document.createElement('summary');
    summary.textContent=l('Report sections','报告章节');toc.append(summary);
    Array.from(article.querySelectorAll('h1,h2,h3')).forEach((h,i)=>{
      h.id=report.id+'-section-'+(i+1);
      const a=document.createElement('a');a.href='#'+h.id;
      a.textContent=h.textContent;toc.append(a);
    });
    if(toc.children.length>1){toc.className='chapters';article.before(toc)}
    const btn=document.createElement('button');
    btn.className='text-link';btn.textContent=l('Collapse report','收起本报告');
    btn.onclick=()=>{
      report.open=false;report.querySelector('summary').focus();
      if(location.hash.startsWith('#'+report.id))history.replaceState(null,'','#'+report.id.split('-')[0]);
      language();
    };
    article.after(btn);
  }
  function showCase(){
    const ref=location.hash.slice(1);
    const id=['T08','T22'].includes(ref.split('-')[0])?ref.split('-')[0]:'T03';
    all('.case-entry').forEach(a=>a.hidden=a.dataset.id!==id);
    const report=document.getElementById(ref);
    const parent=report?.closest('.report');
    if(parent){parent.open=true;report.scrollIntoView()}
    all('#cases a').forEach(a=>a.setAttribute('aria-current',a.hash==='#'+id?'page':'false'));
  }
  showCase();window.addEventListener('hashchange',showCase);
}
if($('#ranking'))board();
if(page==='tasks'){
  const t=STUDY.tasks.find(t=>t.id===params.get('id'));
  if(t){
    $('#catalog').hidden=true;
    const script=document.createElement('script');
    script.src=(zh?'../assets/tasks.zh.js':'assets/tasks.js')+'?v='+STUDY.blob.split('/').at(-2).slice(0,12);
    script.onload=()=>showTask(t);
    script.onerror=()=>{$('#catalog').hidden=false;catalog()};
    document.head.append(script);
  }else catalog();
}

function studyLabel(record){
  if(record.main)return l('Main study','主实验');
  if(record.name==='Nex-N2.6'&&record.mode==='ar'&&record.run>1)
    return l('Repeat '+record.run,'重复实验第 '+record.run+' 次');
  return l('Supplementary','补充实验');
}
function rankSetting(agent,mode){
  return agent.efforts?.[mode==='gain'?'ar':mode]||'';
}
function rankName(agent,mode){
  return [agent.name,rankSetting(agent,mode)].filter(Boolean).join(' · ');
}

function board(){
  const {agents,tasks}=STUDY,short=page==='index';
  const toggle=$('#compare'), search=$('#search');
  let mode=['gain','mg'].includes(params.get('mode'))?params.get('mode'):'ar';
  let selected=[...new Set((params.get('pair')||'').split(',').filter(x=>/^\d+$/.test(x)&&agents[x]?.[mode]).map(Number))].slice(0,2);
  const rank=()=>agents.concat(STUDY.reviewed||[]).map((a,i)=>({...a,i})).filter(a=>a[mode]).sort((a,b)=>b[mode].mean-a[mode].mean);
  const ar=l('Autonomous','自主科研'),mg=l('Guided','方法引导'),gain=l('Gain','增益');
  const store=()=>save({mode:mode==='ar'?null:mode,pair:selected.join(','),q:search?.value||null,order:selected.length===2&&$('#order')?.value==='diff'?'diff':null});
  const change=()=>{render();store()};
  all('[data-mode]').forEach(b=>b.onclick=()=>{
    mode=b.dataset.mode;
    const absent=selected.filter(i=>!agents[i][mode]).map(i=>agents[i].name);
    if(!short)$('#unavailable').textContent=absent.length?l('No guided results for: ','以下智能体未参与方法引导评测：')+absent.join(', '):'';
    selected=selected.filter(i=>agents[i][mode]);
    if(absent.length)$('#unavailable').textContent+=l(' · Selected: ',' · 已选 ')+selected.length;
    if(search)search.value='';
    change();
  });
  if(!short){
    search.value=params.get('q')||'';
    search.oninput=change;
    $('#clear').onclick=()=>{search.value='';change();search.focus()};
    if(params.get('order')==='diff')$('#order').value='diff';
    toggle.onclick=()=>{
      if(selected.length<2){
        const comparable=rank().filter(a=>!a.issue);
        const defaults=mode==='ar'?[3,4]:comparable.map(a=>a.i);
        const matching=comparable.filter(a=>[a.name,a.harness,a.submitter].join(' ').toLowerCase().includes(search.value.trim().toLowerCase())).map(a=>a.i);
        selected=[...new Set([...selected,...(search.value?matching:[]),...defaults])].slice(0,2);
        change();
      }
      $('#comparison').scrollIntoView({block:'start'});
    };
    [$('#first'),$('#second')].forEach((s,i)=>s.onchange=()=>{
      if(selected[1-i]===+s.value)selected.reverse();else selected[i]=+s.value;
      change();
    });
    $('#order').onchange=change;
  }
  function render(){
    const list=rank(),isGain=mode==='gain';
    all('[data-mode]').forEach(b=>b.setAttribute('aria-pressed',mode===b.dataset.mode));
    $('#summary-label').textContent=short?{ar:l('Top 5 of 14 · Mean across 40 tasks','14 位中前 5 名 · 40 题平均分'),mg:l('6 agents · Mean across 40 tasks','6 个智能体 · 40 题平均分'),gain:l('Mean gain +9.21 · 40 tasks','平均提升 9.21 分 · 40 题')}[mode]:{
      ar:l('14 agents · 560 reports','14 个智能体 · 560 份自主科研报告'),
      mg:l('6 agents · 240 guided reports','6 个智能体 · 240 份方法引导报告'),
      gain:l('Guided − autonomous · Orange indicates a decrease','方法引导分 − 自主科研分 · 橙色表示下降')
    }[mode];
    if(!short){
      const path=(zh?'../':'')+'assets/'+(mode==='ar'?'autonomous-research':'method-guidance')+'.png';
      const title=mode==='ar'?l('Mean scores range from 13.54 to 64.67. Error bars in panel a show ± mean judge SD.','14 个智能体的自主科研均分介于 13.54 和 64.67 之间。图 a 的误差线为均分上下各一个裁判间平均标准差。'):l('The same six agents averaged 40.21 without a plan and 49.42 with one. The three highest-ranked autonomous agents were not tested with plans.', '同一组 6 个智能体的均分从 40.21 提高至 49.42。自主榜前三名未参与方法引导评测。');
      $('#finding').textContent=title;
      $('#study-figure').alt=title;
      $('#study-figure').src=path;
      $('#figure-link').href=path;
      $('#open-image').href=path;
      $('#study-label').textContent=mode==='ar'?l('Autonomous research · 14 agents · Paper figure','自主科研 · 14 个智能体 · 论文原图'):l('Method guidance · 6 agents · Paper figure','方法引导 · 6 个智能体 · 论文原图');
    }
    if(!short)$('#rank-sd-note').textContent=sdNote(mode);
    if(!short)$('#rank-atlas').href='explore.html?mode='+mode;
    const heading=[l('Rank','排名'),l('Agent','智能体'),(isGain?l('Gain','增益'):l('Mean','均分'))+'<br><span class="rank-sd">'+l('Mean SD','平均标准差')+'</span>',
      isGain?l('Autonomous → Guided','自主 → 引导'):l('Score / 100','得分 / 100'),
      l('By task','逐题表现')+'　T01 – T40',l('Harness','运行框架'),l('Submitter','提交者'),l('Compare','对比')];
    $('#headers').innerHTML='<tr>'+heading.map(x=>'<th scope="col">'+x+'</th>').join('')+'</tr>';
    const rows=list.filter(a=>[a.name,a.harness,a.submitter].join(' ').toLowerCase().includes(search.value.trim().toLowerCase()));
    $('#empty').hidden=rows.length!==0;$('.rank-list').hidden=!rows.length;
    $('#matches').textContent=search.value?rows.length+'/'+list.length:'';
    if(!rows.length){
      const term=search.value.trim().toLowerCase();
      const missing=agents.filter(a=>[a.name,a.harness,a.submitter].join(' ').toLowerCase().includes(term)&&!a[mode]);
      $('#empty-label').textContent=missing.length?
        l('Only evaluated autonomously: ','仅参加自主科研评测：')+missing.map(a=>a.name).join(', '):
        l('No matching agents.','未找到智能体。');
      $('#ar-match').hidden=!missing.length;
      $('#ar-match').href='leaderboard.html?q='+encodeURIComponent(search.value.trim());
    }
    $('#ranking').innerHTML=rows.map(a=>{
      const p=a[mode].mean,n=list.indexOf(a)+1,img=BRAND_IMAGES[a.i];
      const profile='explore.html?mode='+mode+'&agent='+a.i+'&id=';
      const issue=a.issue?'https://github.com/lfy-123/ChemScientistBench/issues/'+Number(a.issue):'';
      const destination=id=>a.details?'evaluations.html?submission='+Number(a.issue)+'&task='+id:issue||profile+id;
      const mark=img?'<img alt="" src="'+(zh?'../':'')+'assets/brands/'+img+'">' :'<i>'+esc(a.name[0])+'</i>';
      const setting=rankSetting(a,mode);
      const label=esc(rankName(a,mode));
      const plot=isGain?'<span class="rank-shift">'+fmt(a.ar.mean)+' '+icon('right')+' '+fmt(a.mg.mean)+'</span>':
        '<span class="rank-meter"><i style="width:'+p+'%"></i></span>';
      const bars=a[mode].values.map((v,j)=>{
        const id=tasks[j].id;
        return '<a tabindex="-1" href="'+destination(id)+'" title="'+id+' · '+fmt(v,isGain)+'" style="--size:'+Math.max(4,Math.abs(v))+'%;--tone:'+(v<0?'#ce693e':'#3e958c')+'"></a>';
      });
      return '<tr class="'+(n===1?'leader':'')+'"><td><span class="rank-num">'+n+'</span></td><th scope="row"><a class="agent-brand" href="'+destination('T01')+'">'+mark+'<span>'+esc(a.name)+(setting?'<small>'+esc(setting)+'</small>':'')+'<small class="mobile-meta">'+esc(a.harness)+' · '+esc(a.submitter)+'</small></span></a></th>'+
        '<td><strong>'+fmt(p,isGain)+'</strong><small class="rank-sd">'+fmt(a[mode].sd)+'</small></td><td>'+plot+'</td><td><div class="rank-mini">'+bars.join('')+'</div></td>'+
        '<td title="'+esc(a.harnessVersion)+'">'+esc(a.harness)+'</td><td>'+esc(a.submitter)+'</td>'+
        (a.issue?'<td><a href="'+issue+'" title="GitHub #'+Number(a.issue)+'">'+icon('external')+'</a></td></tr>':'<td><input type="checkbox" aria-label="'+l('Compare ','对比 ')+label+'" data-agent="'+a.i+'" '+(selected.includes(a.i)?'checked':'')+'></td></tr>');
    }).join('');
    all('[data-agent],[data-select]').forEach(b=>b.onclick=()=>{
      $('#unavailable').textContent='';
      const i=Number(b.dataset.agent??b.dataset.select);
      selected=selected.includes(i)?selected.filter(x=>x!==i):[...selected.slice(-1),i];
      change();
      document.querySelector('['+(b.dataset.agent===undefined?'data-select':'data-agent')+'="'+i+'"]')?.focus({preventScroll:true});
    });
    $('span',toggle).textContent=selected.length===2?l('View comparison','查看对比'):selected.length?l('Compare · 1/2','对比 · 1/2'):l('Compare agents','对比智能体');
    $('#comparison').hidden=selected.length!==2;
    if(selected.length)$('#summary-label').textContent=selected.map(i=>rankName(agents[i],mode)).join(' vs. ');
    else if(mode==='ar'&&matchMedia('(max-width:760px)').matches)$('#summary-label').textContent=l('14 agents · 40 tasks','14 个智能体 · 40 道题');
    if(!selected.length&&list.some(a=>a.issue))$('#summary-label').textContent=list.length+l(' entries · 40 tasks',' 条成绩 · 40 道题');
    if(selected.length===2)pair(list.filter(a=>!a.issue));
  }
  function pair(list){
    const [a,b]=selected.map(i=>agents[i]);
    ['#first','#second'].forEach((sel,i)=>{
      $(sel).innerHTML=list.map(r=>'<option value="'+r.i+'">'+esc(rankName(r,mode))+'</option>').join('');
      $(sel).value=selected[i];
    });
    const scoring=mode==='gain';
    $('#pair-heading').textContent={ar:l('Autonomous','自主科研'),mg:l('Method-guided','方法引导'),gain:l('Guided − autonomous','引导减自主')}[mode]+l(' · 40 tasks',' · 40 道题');
    const vals=tasks.slice(0,40).map((t,i)=>({t,x:a[mode].values[i],y:b[mode].values[i]}));
    const means=[a,b].map(agent=>fmt(agent[mode].mean,scoring));
    const meanGap=fmt(vals.reduce((sum,v)=>sum+Math.abs(v.x-v.y),0)/vals.length);
    $('#comparison-summary').textContent=l('Means across 40 tasks: '+means.join(' vs. ')+'. Mean absolute gap per task: '+meanGap+' points. Gaps use unrounded scores.', '40 道题的平均'+(scoring?'增益':'得分')+'分别为 '+means.join(' 和 ')+'，逐题分差的绝对值平均为 '+meanGap+' 分。分差按未舍入的分数计算。');
    if($('#order').value==='diff')vals.sort((a,b)=>Math.abs(b.x-b.y)-Math.abs(a.x-a.y));
    $('#export-pair').onclick=()=>{
      const cols=['version','task','mode','agent_a','score_a','agent_b','score_b','absolute_difference'];
      if(scoring)cols.push('a_autonomous','a_guided','b_autonomous','b_guided');
      const rows=vals.map(({t,x,y})=>{
        const record=['v1.0.0',t.id,mode,a.name,x,b.name,y,Math.abs(x-y)];
        if(scoring){
          const i=tasks.indexOf(t);
          for(const agent of [a,b])record.push(agent.ar.values[i],agent.mg.values[i]);
        }
        return record;
      });
      const csv=[cols,...rows].map(row=>row.map(cell=>'"'+String(cell).replaceAll('"','""')+'"').join(',')).join('\r\n');
      const link=document.createElement('a');
      link.href=URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8'}));
      link.download='CSB-'+mode+'-'+a.name+'-vs-'+b.name+'.csv';
      link.click();
      setTimeout(()=>URL.revokeObjectURL(link.href),1000);
    };
    const rows=vals.map(({t,x,y})=>{
      const url='tasks.html?id='+t.id+'&panel=scores&mode='+mode+'&pair='+selected.join(',')+'&order='+$('#order').value+'&agent=';
      const value=(v,i,bold)=>'<td><a class="'+(bold?'positive':'')+'" href="'+url+i+'">'+fmt(v,scoring)+'</a></td>';
      return '<tr><th scope="row"><a href="tasks.html?id='+t.id+'"><span class="tid">'+t.id+'</span> '+nameOf(t)+'</a></th>'+
        value(x,selected[0],x>y)+value(y,selected[1],y>x)+'<td>'+fmt(Math.abs(x-y))+'<span class="tick"><i style="left:0;width:'+Math.abs(x-y)/(scoring?2:1)+'%"></i></span></td></tr>';
    });
    $('#pairs').innerHTML='<thead><tr><th scope="col">'+l('Task','任务')+'</th><th scope="col">'+esc(rankName(a,mode))+'</th><th scope="col">'+esc(rankName(b,mode))+'</th><th scope="col">'+(scoring?l('Gain gap','增益差'):l('Score gap','得分差'))+' / '+(scoring?200:100)+'</th></tr></thead><tbody>'+rows.join('')+'</tbody>';
  }
  render();
}

function matchesTask(t,theme,query){
  return (!theme||theme===t.theme[0])&&[t.id,t.paper,t.title,t.zh,...t.theme].join(' ').toLowerCase().includes((query||'').trim().toLowerCase());
}
function catalog(){
  let extra=params.get('set')==='extra';
  const q=$('#search'),sel=$('#theme');
  q.value=params.get('q')||'';
  const group=()=>STUDY.tasks.filter(t=>t.id.startsWith('T')!==extra);
  function choices(){
    all('[data-set]').forEach(b=>b.setAttribute('aria-pressed',(b.dataset.set==='extra')===extra));
    sel.innerHTML='<option value="">'+l('All themes','全部主题')+'</option>'+[...new Map(group().map(t=>[t.theme[0],t])).values()].map(t=>'<option value="'+esc(t.theme[0])+'">'+label(t)+'</option>').join('');
  }
  function render(){
    const items=group().filter(t=>matchesTask(t,sel.value,q.value));
    const note=extra?l('Outside the main study · no scores','未用于主实验，无榜单成绩'):l('Main evaluation','主实验');
    $('#n-tasks').textContent=note+' · '+items.length+' / '+(extra?47:40);
    const themes=$('#themes');
    const buttons=[...sel.options];
    if(themes.dataset.extra!==String(extra)){
      themes.dataset.extra=extra;
      themes.replaceChildren(...buttons.map(o=>{
        const n=group().filter(t=>!o.value||t.theme[0]===o.value).length;
        const b=document.createElement('button');
        b.innerHTML='<span>'+esc(o.textContent)+'</span><b>'+n+'</b>';
        if(o.value)b.style.setProperty('--share',n/group().length*100+'%');
        b.onclick=()=>{sel.value=o.value;change()};
        return b;
      }));
    }
    Array.from(themes.children).forEach((b,i)=>b.setAttribute('aria-pressed',i===sel.selectedIndex));
    const query=new URLSearchParams(params);
    const highlight=label=>{
      const term=q.value.trim(),i=label.toLowerCase().indexOf(term.toLowerCase());
      return !term||i<0?esc(label):esc(label.slice(0,i))+'<mark>'+esc(label.slice(i,i+term.length))+'</mark>'+esc(label.slice(i+term.length));
    };
    $('.catalog-key').hidden=extra;
    $('.task-list').innerHTML=items.map((t,i)=>{
      query.set('id',t.id);
      const topic=items[i-1]?.theme[0]===t.theme[0]?'':'<h3 class="topic-label">'+label(t)+' <small>'+items.filter(x=>x.theme[0]===t.theme[0]).length+'</small></h3>';
      const image=['T03','T21','T27'].includes(t.id)?'<img class="thumb" alt="" src="'+(zh?'../':'')+'assets/'+t.id+'.webp">':'';
      const bars=extra?'':STUDY.agents.map(a=>{
        const score=a.ar.values[Number(t.id.slice(1))-1];
        return '<i style="height:'+score+'%" title="'+esc(a.name)+' · '+fmt(score)+'"></i>';
      }).join('');
      return topic+'<a class="task-row '+(extra?'extra':'')+'" href="tasks.html?'+esc(query.toString())+'">'+
        (extra?'':'<span class="tid">'+t.id+'</span>')+'<strong>'+highlight(zh?t.zh:t.title)+'</strong>'+
        (extra?'':'<div class="task-thumb">'+image+'</div><div class="task-distribution">'+bars+'</div>')+icon('next')+'</a>';
    }).join('')||'<p>'+l('No tasks match these filters.','没有符合筛选条件的任务。')+'</p>';
    $('#reset-catalog').hidden=!(sel.value||q.value);
    if(!items.length&&q.value){
      const clear=document.createElement('button');
      clear.className='text-link';clear.textContent=l('Clear keyword','清除关键词');
      clear.onclick=()=>{q.value='';change();q.focus()};
      $('.task-list').append(clear);
    }
  }
  function change(){save({q:q.value,set:extra?'extra':null,theme:sel.value});render()}
  function reset(){q.value='';choices();change()}
  all('[data-set]').forEach(b=>b.onclick=()=>{extra=b.dataset.set==='extra';reset()});
  $('#reset-catalog').onclick=reset;
  choices();
  if([...sel.options].some(o=>o.value===params.get('theme')))sel.value=params.get('theme');
  q.oninput=change;sel.onchange=change;render();
}

function showTask(t){
  if(['T03','T21','T27'].includes(t.id)){
    const base=zh?'../assets/':'assets/';
    const box=$('.task-molecule');
    box.hidden=false;
    box.style.background='center / contain no-repeat url("'+base+t.id+'.webp")';
    for(const path of ['molecules.js','model.js']){
      const script=document.createElement('script');
      script.async=false;script.src=base+path;
      if(path==='model.js')script.onload=()=>{box.style.background=''};
      document.head.append(script);
    }
  }
  const data=DETAILS[t.id],{tasks,blob,agents}=STUDY,extra=!data.scores;
  const filtered=tasks.filter(x=>x.id.startsWith('T')!==extra&&matchesTask(x,params.get('theme'),params.get('q')));
  const idx=filtered.indexOf(t),article=$('#prompt');
  const catalogParams=new URLSearchParams();
  for(const key of ['theme','q'])if(params.has(key))catalogParams.set(key,params.get(key));
  if(extra)catalogParams.set('set','extra');
  $('#back').href='tasks.html'+(catalogParams.size?'?'+catalogParams:'');
  $('#question').hidden=false;
  $('#topic').textContent=(extra?l('Additional task','附加任务'):t.id)+'  /  '+t.theme[+zh];
  $('#task-title').textContent=zh?t.zh:t.title;
  document.title=$('#task-title').textContent+' · ChemScientistBench';
  if(['T03','T08','T22'].includes(t.id))$('#case-link').innerHTML='<a class="text-link" href="cases.html#'+t.id+'">'+l('Read case study','阅读案例')+icon('right')+'</a>';
  let panel=['mg','plan','scores'].includes(params.get('panel'))?params.get('panel'):'ar';
  if(extra){if(panel==='scores')panel='ar';$('[data-panel="scores"]').hidden=true}
  let mode=['mg','gain'].includes(params.get('mode'))?params.get('mode'):'ar';
  let chosen=params.has('agent')?Number(params.get('agent')):agents.findIndex(a=>a[mode]);
  const origin=params.get('from')||mode;
  const pair=(params.get('pair')||'').split(',').filter(x=>/^\d+$/.test(x)&&agents[x]?.[origin]).map(Number);
  if(!extra&&pair.length===2&&pair[0]!==pair[1]){
    const back=$('#return-pair'),query=new URLSearchParams({mode:origin,pair:pair.join(','),order:params.get('order')||'id'});
    back.hidden=false;
    back.href='leaderboard.html?'+query+'#comparison';
    params.set('from',origin);
  }
  all('[data-panel]').forEach(b=>b.onclick=()=>{panel=b.dataset.panel;render()});
  function ruleSource(){
    const guided=panel==='mg'||panel==='plan'||(panel==='scores'&&mode==='mg');
    return blob+(guided?t.rules.replace('/autonomous_research/','/method_guided/'):t.rules);
  }
  function render(){
    all('[data-panel]').forEach(b=>b.setAttribute('aria-pressed',panel===b.dataset.panel));
    const source=(href,s)=>'<a href="'+href+'">'+s+' '+icon('external')+'</a>';
    const inputs=(panel==='mg'||panel==='plan'||(panel==='scores'&&mode==='mg')?t.files.mg:t.files.ar).replace('task.md','');
    $('#inputs').innerHTML='<h3>'+l('Original materials','原始材料')+'</h3><code id="paper">'+esc(t.paper)+'</code>'+
      (panel==='scores'?'':source(blob+t.files[panel],l('Read on GitHub','在 GitHub 上查看')))+
      source(blob.replace('/blob/','/tree/')+inputs,l('Input files','输入文件'))+
      source(ruleSource(),l('Scoring rubric','英文评分标准'))+
      (extra?'<p>'+l('Outside the main study. The main launcher accepts only the 40 main tasks.','该题未用于主实验。主实验启动器仅支持 40 道主实验题。')+'</p>'+
        source(blob+'tasks/'+l('README.md#additional-tasks','README_zh.md#附加任务'),l('Check an additional task','附加题单独预检'))+
        '<p>'+l('Generic CLI argument:','通用 CLI 参数：')+' <code>--paper-id '+esc(t.paper)+'</code></p>':
        source(blob+'docs/'+(zh?'zh/':'')+'run.md',l('Run guide','运行指南')));
    if(!extra)$('#inputs').insertAdjacentHTML('beforeend','<a href="reports.html?task='+t.id+'">'+l('All reports for this task','本题全部报告')+icon('right')+'</a>');
    if(panel==='scores')scoreDetails();
    else article.innerHTML='<div lang="'+l('en','zh-CN')+'">'+data[panel]+'</div>';
    for(const i of ({T03:[0],T08:[13,2,0],T22:[7]})[t.id]||[]){
      $('#inputs').insertAdjacentHTML('beforeend','<a href="cases.html#'+t.id+'-'+i+'">'+agents[i].name+l(' · Autonomous report',' · 自主科研报告')+icon('right')+'</a>');
    }
    save({panel:panel==='ar'?null:panel,mode:panel==='scores'||params.has('pair')?mode:null,agent:panel==='scores'||params.has('pair')?chosen:null});
    for(const [el,dir,txt] of [['#prev',-1,l('Previous task','上一题')],['#next',1,l('Next task','下一题')]]){
      const x=filtered[idx+dir];$(el).hidden=!x;
      if(x){
        const next=new URLSearchParams(params);
        const caption=extra?txt:txt+' · '+x.id;
        next.set('id',x.id);$(el).href='tasks.html?'+next;
        $(el).innerHTML=dir<0?icon('left')+caption:caption+icon('next');
      }
    }
  }
  function scoreDetails(){
    const paired=mode==='gain';
    const rows=data.scores.filter(r=>r.mode===(paired?'mg':mode)).map(r=>{
      if(!paired)return r;
      const ar=data.scores.find(x=>x.mode==='ar'&&x.name===r.name);
      return {...r,ar,mg:r,score:r.score-ar.score};
    }).sort((a,b)=>b.score-a.score);
    const requested=agents[chosen]?.name;
    const r=rows.find(r=>r.name===requested);
    if(!r){
      const unavailable=l('No result in this mode for ','该模式未评测：')+(requested||l('unknown agent','未知智能体'));
      article.innerHTML='<p role="status">'+esc(unavailable)+'</p><button id="switch-ar" class="text-link">'+l('See autonomous result','自主科研成绩')+'</button>';
      $('#switch-ar').onclick=()=>{chosen=requested?chosen:0;mode='ar';render()};
      return;
    }
    chosen=agents.findIndex(a=>a.name===r.name);
    const title=paired?fmt(r.score,true)+l(' points',' 分'):fmt(r.score)+' / 100';
    const info=paired?l('Autonomous (AR): ','自主科研（AR）：')+fmt(r.ar.score)+l(' · Method-guided (MG): ',' · 方法引导（MG）：')+fmt(r.mg.score):
      r.normal+' / '+r.jobs+' '+l('jobs completed normally','项作业正常完成');
    const cols=paired?['AR','MG',l('Gain','增益')]:[l('Score','得分'),l('Max','满分')];
    const peerIndex=pair.find(i=>i!==chosen);
    const peer=pair.length===2&&pair.includes(chosen)&&rows.find(x=>x.name===agents[peerIndex]?.name);
    const display=i=>esc(rankName(agents[i],mode));
    if(peer)cols.splice(0,cols.length,display(chosen),display(peerIndex),...(paired?[]:[l('Max','满分')]));
    const options=rows.map(x=>{
      const i=agents.findIndex(a=>a.name===x.name);
      return '<option value="'+i+'">'+display(i)+' · '+fmt(x.score,paired)+'</option>';
    }).join('');
    article.innerHTML='<div class="controls"><select aria-label="'+l('Mode','模式')+'" id="condition"><option value="ar">'+l('Autonomous','自主科研')+'</option><option value="mg">'+l('Method-guided','方法引导')+'</option><option value="gain">'+l('Paired gain','配对增益')+'</option></select><select id="submission" aria-label="'+l('Agent','智能体')+'">'+options+'</select></div>'+
      '<h2>'+title+'</h2><p>'+info+'</p>'+
      (peer?'<p class="note">'+(paired?l('Paired gains: ','配对增益：'):l('Task scores: ','单题得分：'))+display(chosen)+' '+fmt(r.score,paired)+' · '+display(peerIndex)+' '+fmt(peer.score,paired)+'</p>':'')+
      '<table><thead><tr><th>'+l('Criterion','评分项')+'</th><th>'+cols.join('</th><th>')+'</th></tr></thead><tbody>'+
      Object.keys(data.rubric).map(key=>{
        const [score,max]=r.items[key];
        const base=paired?r.ar.items[key][0]:null;
        const values=paired?[fmt(base),fmt(score),fmt(score-base,true)]:[fmt(score),max];
        if(peer){
          const other=peer.items[key][0];
          values.splice(0,values.length,paired?values[2]:fmt(score),fmt(other-(paired?peer.ar.items[key][0]:0),paired),...(paired?[]:[max]));
        }
        const bars=peer?[paired?score-base:score,peer.items[key][0]-(paired?peer.ar.items[key][0]:0)]:(paired?[base,score,score-base]:[score]);
        bars.forEach((v,i)=>{
          const delta=paired&&(peer||i===2);
          const size=Math.abs(v)/max*(delta?50:100);
          values[i]+='<span class="tick'+(delta?' delta':'')+'"><i style="left:'+(delta?50-(v<0?size:0):0)+'%;width:'+size+'%"></i></span>';
        });
        const [label,explanation]=data.rubric[key];
        const rule=ruleSource()+'#L'+data.rubricLines[key];
        return '<tr><td><details class="criterion"><summary><span>'+esc(label)+'</span>'+icon('down')+'</summary>'+
          '<p>'+esc(explanation).replaceAll('\n\n','</p><p>')+'</p><a href="'+rule+'">'+l('View on GitHub','查看英文原文')+icon('external')+
          '</a></details></td><td>'+values.join('</td><td>')+'</td></tr>';
      }).join('')+
      '</tbody></table><p class="note">'+l('Totals use unrounded scores.','中文说明概述评分要求，具体以英文原文为准。总分按未舍入的分项成绩计算。')+'</p>';
    const caseLinks=document.createElement('div');
    caseLinks.className='run-evidence';
    for(const model of [r,peer].filter(Boolean)){
      for(const which of (paired?['ar','mg']:[mode])){
        const id=PAPER_RUNS[model.name][which][Number(t.id.slice(1))-1];
        const prefix=(peer?model.name+' · ':'')+(paired?which.toUpperCase()+' · ':'');
        caseLinks.innerHTML+='<a href="reports.html?case='+id+'">'+prefix+l('Original report','原始报告')+'</a>';
        if(id)caseLinks.innerHTML+='<a href="evaluations.html?case='+id+'">'+prefix+l('Run details','运行轨迹')+'</a>';
        if(NATIVE_RUNS.has(id))caseLinks.innerHTML+='<a href="traces.html?case='+id+'">'+prefix+l('Replay trace','精选回放')+'</a>';
      }
    }
    article.querySelector('table').before(caseLinks);
    $('#condition').value=mode;$('#submission').value=chosen;
    $('#condition').onchange=e=>{mode=e.target.value;render();($('#condition')||$('#switch-ar')).focus()};
    $('#submission').onchange=e=>{chosen=+e.target.value;render();$('#submission').focus()};
  }
  render();
}
$('.to-top').onclick=()=>{window.scrollTo(0,0);$('header .brand').focus({preventScroll:true})};
if((page==='reports'||page==='evaluations')&&STUDY.reviewed?.some(a=>a.details)){
  window.addEventListener('DOMContentLoaded',()=>{
    const base=(zh?'../':'')+'assets/';
    const style=document.createElement('link');style.rel='stylesheet';style.href=base+'reviewed.css';
    const view=document.createElement('script');view.src=base+'reviewed.js';
    document.head.append(style,view);
  });
}

