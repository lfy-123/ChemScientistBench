(() => {
  const get = id => document.getElementById('tr-'+id);
  const {runs,reports,chapters,icons} = TRACE_DATA;
  const menu=get('run'),jump=get('jump');
  const players=new Map();
  const mode=r=>r.mode==='mg'?l('Guided','方法引导'):l('Autonomous','自主科研');
  const label=r=>[r.name,mode(r),r.effort,r.name==='Nex-N2.6'?studyLabel(r):''].filter(Boolean).join(' · ');
  const title=step=>step.title[+zh];
  const pad=i=>String(i).padStart(2,'0');
  const origin=new URLSearchParams(params.get('fromEval')||'');
  const fromEval=reports.some(r=>r.id===origin.get('case'));
  const url=(r,page='traces')=>{
    const query=new URLSearchParams({case:r.id});
    if(fromEval)query.set('fromEval',origin.toString());
    return page+'.html?'+query;
  };
  let run,story,sections=[],active=-1;
  const targetView=Number(params.get('view'))-1,targetFrame=Number(params.get('frame'))-1;
  const requestedPart=Number(params.get('part'))-1;
  const back=$('.tr-index-link');
  if(fromEval){
    back.href='evaluations.html?'+origin;
    back.lastChild.textContent=' '+l('Back to run','返回运行轨迹');
  }else if(params.has('fromAgent')||params.has('fromQuery')){
    const from=new URLSearchParams({view:'replays'});
    if(params.has('fromAgent'))from.set('agent',params.get('fromAgent'));
    if(params.has('fromQuery'))from.set('q',params.get('fromQuery'));
    back.href='index.html?'+from;
    back.lastChild.textContent=' '+l('Back to traces','返回轨迹');
  }
  const journey=createJourney({
    choose(i,read,force=false){
      if(i<0||i>=sections.length)return;
      if(read)go(i);
      else activate(i,force);
    },
    readMode(read){activate(active,true)},
    halt(){players.forEach(p=>p.pause())},
    frame(i,t){players.get(i)?.storyFrame(t)},
    summary(end){get('content').classList.toggle('at-end',end)}
  });
  function activate(i,force=false){
    if(i===active&&!force)return;
    if(i!==active){
      const previous=players.get(active);
      if(previous)previous.pause();
      scenes.forEach((scene,n)=>scene.hidden=!mobile.matches&&n!==i);
      sections.forEach((item,n)=>item.classList.toggle('is-active',n===i));
    }
    if(active!==i)journey.mark(i);
    active=i;
    get('prev').disabled=i<=0;
    get('next').disabled=i>=sections.length-1;
    jump.value=String(i);
    all('button',get('steps')).forEach((b,j)=>b.setAttribute('aria-current',i===j?'step':'false'));
    save({case:run.id,part:i+1,layout:journey.reading?'read':null,step:null,id:null,agent:null,mode:null,frame:null,view:null,...players.get(i)?.state()});
  }
  function go(i){
    if(!sections[i])return;
    players.forEach(p=>p.stop());
    sections[i].scrollIntoView({block:'start',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});
    activate(i,true);
  }
  document.addEventListener('scroll',()=>{
    if(!sections.length||!journey.reading)return;
    const threshold=Math.min(innerHeight*.41,330);
    let n=sections.findLastIndex(el=>el.getBoundingClientRect().top<=threshold);
    if(innerHeight+scrollY>=document.documentElement.scrollHeight-2)n=sections.length-1;
    activate(Math.max(n,0));
  },{passive:true});
  get('prev').title=l('Previous calculation','上一项计算');
  get('next').title=l('Next calculation','下一项计算');
  get('prev').onclick=()=>go(active-1);
  get('next').onclick=()=>go(active+1);
  jump.onchange=()=>go(+jump.value);
  const mobile=matchMedia('(max-width: 860px)');
  let scenes=[];
  function layOut(){
    scenes.forEach((scene,i)=>{
      if(mobile.matches)sections[i].querySelector('.decision').after(scene);
      else get('scenes').append(scene);
      scene.hidden=!mobile.matches&&i!==active;
    });
  }
  mobile.addEventListener('change',layOut);
  function barrierFigure(s){
    const [[,a],[,b]]=s.series;
    return '<figure class="profile"><figcaption>'+l('Activation energy','电子能垒')+' · kcal/mol</figcaption>'+
      '<svg viewBox="0 0 354 140" aria-hidden="true">'+
      '<path d="M10 112H64" stroke="#5a757d" stroke-width="3"/>'+
      '<path d="M64 112L127 27M64 112L254 56" stroke-dasharray="3 4" stroke="#8199a3" fill="none"/>'+
      '<path d="M127 27H193" stroke="#b46130" stroke-width="4"/><path d="M254 56H320" stroke="#057969" stroke-width="4"/>'+
      '<path d="M200 27H234V56H247" stroke="#6a8188" fill="none" stroke-dasharray="3 2"/>'+
      '<text x="37" y="104">0.00</text><text x="37" y="133">RC</text>'+
      '<text x="160" y="16" class="level-a">+'+a+'</text><text x="160" y="48">'+l('H transfer','直接夺氢')+'</text>'+
      '<text x="287" y="45" class="level-b">+'+b+'</text><text x="287" y="77">'+l('O–O cleavage','O–O 断裂')+'</text></svg></figure>';
  }
  function special(s,i){
    if(run.id==='a18996213f1df68b'&&i===0)return barrierFigure(s);
    return window.traceFigure(run,s,i,zh)||chart(s);
  }
  function article(s,i){
    const item=document.createElement('article');
    item.className='calculation';
    const scene=document.createElement('div');
    scene.className='stage-scene';
    const main=s.models.length||s.images.length;

    scene.innerHTML=(s.models.length?'<div class="model-place"></div>':main?drawings(s):'<div class="data-stage">'+chart(s)+'</div>');
    if(!s.models.length){
      const first=s.images.join(' ')==='ketone alcohol';
      const tag=first?l('Acylsilane hydrogenation','酰基硅烷氢化'):title(s);
      scene.insertAdjacentHTML('afterbegin','<div class="plate-title"><span>'+run.task+' / '+pad(i+1)+'</span><strong>'+tag+'</strong></div>');
      scene.insertAdjacentHTML('beforeend','<div class="plate-method">'+esc(s.method)+'</div>');
    }
    scenes.push(scene);
    const primary=run.id==='a18996213f1df68b'&&i===0;
    const lead=primary?l('O–O cleavage is favored by 8.45 kcal/mol','先断 O–O 键，能垒低 8.45 kcal/mol'):headline(s,i);
    let finding=primary?l('The two barriers use the same encounter complex on the sextet surface. The IRC at left follows only the O–O path, at a different level of theory.','两条路径都以同一六重态相遇复合物为零点。IRC 仅追踪 O–O 断裂，采用另一套基组，曲线峰值与这里的单点能垒分开比较。'):s.note[+zh];
    if(finding.startsWith(lead))finding=finding.slice(lead.length).replace(/^[。.]\s*/,'');
    item.innerHTML='<div class="story-label"><span>'+pad(i+1)+' / '+pad(story.length)+'</span> '+(lead===title(s)?l('Research step','研究步骤'):title(s))+'</div>'+
      '<h2>'+lead+'</h2><p class="decision">'+s.action[+zh]+'</p>'+
      '<div class="analysis">'+(main?special(s,i):'')+(finding?'<div class="takeaway"><p>'+finding+'</p></div>':'')+'</div>'+
      '<details class="evidence-text"><summary>'+icon('book')+l('Method & evidence','计算方法与原文')+' <small>L'+s.refs[0][0]+'</small></summary><div><strong>'+esc(s.method)+'</strong>'+
      s.refs.map(([n,t])=>'<p><small>L'+n+'</small> '+esc(t)+'</p>').join('')+
      '<a href="'+get('report').href+'">'+l('Full report','完整报告')+icon('up')+'</a></div></details>';
    get('content').append(item);
    return item;
  }
  function headline(s,i){
    if(run.id==='d88c22f9ac72fbdf')return [
      l('Hydrogenation lowers the energy by 35.3 kcal/mol','氢化使电子能降低 35.3 kcal/mol'),
      l('Zero-point motion offsets 8.6 kcal/mol','零点振动抵消了 8.6 kcal/mol 的放能'),
      l('The reaction remains exothermic at 353 K','353 K 下氢化仍然放热'),
      l('An O–H vibration appears at 3523 cm⁻¹','3523 cm⁻¹ 处出现 O–H 特征振动'),
      l('The H₂ cleavage barrier is still unknown','H₂ 异裂能垒仍未确定'),
      l('The agent predicts R. The experiment leaves it open.','模型预测 R 为主，实验未指认构型')
    ][i];
    const pick=s.note[+zh].split(zh?'。':/\. /)[0];
    if(pick.length<(zh?30:76)&&pick.length<s.note[+zh].length-1)return pick;
    return title(s);
  }
  const labels={
    ketone:l('Acylsilane','酰基硅烷'),alcohol:l('Alcohol','醇产物'),alcoholR:'(R)',alcoholS:'(S)',
    S:l('Substrate S','底物 S'),P:l('Product P','产物 P'),AB:l('A/B connectivity','A、B 共用骨架'),
    amidine:l('Amidine','脒'),benzil:l('Benzil','苯偶酰'),imidazolone:l('Imidazolone','咪唑酮'),
    styrene:l('Styrene','苯乙烯'),ring0:'C1 / C2',ring1:'C10 / C13',ring2:'C16 / C20',
    dye0:'YBL-OH',dye1:'YBL',dye2:'YOL',ligand:'B(C₆F₅)₃'
  };
  function drawings(s){
    if(!s.images.length)return '';
    const route=s.images.join(' ')==='ketone alcohol';
    return '<figure class="diagrams">'+s.images.map((k,j)=>{
      const text=labels[k]||k;
      return (j&&route?'<span class="rxn">H₂'+icon('right')+'</span>':'')+
        '<button class="sketch" title="'+l('Enlarge ','放大 ')+text+'"><img alt="'+text+'" src="'+(zh?'../':'')+'assets/timeline/molecules/'+k+'.svg"><span>'+text+'</span></button>';
    }).join('')+'<figcaption>'+l('2D connectivity','二维结构示意')+'</figcaption></figure>';
  }
  const caption=k=>zh?({Ketone:'酮',Alcohol:'醇',Major:'主要产物',Minor:'次要产物',Same:'同手性',Opp:'异手性',Start:'起点',Scan:'扫描',Peak:'最高点',Intact:'完整',Split:'解离',Styrene:'苯乙烯',Reactants:'反应物',Open:'开环',Trap:'捕获',Ref:'参照',Retro:'裂解'}[k]||k):k;
  function chart(s){
    const values=s.series.map(([,v])=>Number(v));
    const lo=Math.min(0,...values),hi=Math.max(0,...values),span=hi-lo||1;
    const pos=n=>100*(n-lo)/span;
    let body='';
    const capped=s.series.length===12;
    const ratio=s.unit.includes('er ·')||s.unit==='298 K · %';
    if(capped){
      body='<div class="torsion">'+s.series.map(([key,n],j)=>
        '<div><i style="height:'+Math.max(1,pos(n))+'%" title="'+n+'"></i><small>'+key+'</small></div>').join('')+'</div>'+
        '<div class="scan-numbers">'+s.series.map(([k,v])=>'<span>'+k+' <b>'+v+'</b></span>').join('')+'</div>';
    }else if(ratio){
      body='<div class="ratio"><i style="width:'+values[0]+'%"></i></div><div class="ratio-label">'+s.series.map(([k,v])=>'<b>'+caption(k)+' '+v+'%</b>').join('')+'</div>';
    }else if(s.unit.includes('8 h →')||s.unit==='Yield · %'){
      const n=values.length/2,min=Math.min(...values),max=Math.max(...values);
      const pts=values.map((v,j)=>[45+230*Math.floor(j/2)/(n-1),118-95*(v-min)/(max-min)]);
      body='<svg class="cross" viewBox="0 0 320 159" role="img" aria-label="'+esc(s.series.join(' '))+'">'+[0,1].map(q=>{
        const color=q?'#a04c29':'#007976';
        return '<polyline points="'+pts.filter((p,j)=>j%2===q).join(' ')+'" stroke="'+color+'" stroke-width="2.5" fill="none"/>'+
          pts.map(([x,y],j)=>j%2===q?'<circle cx="'+x+'" cy="'+y+'" r="4" fill="'+color+'"/><text x="'+(x+(q?6:-6))+'" y="'+(y+(q?14:-8))+'" text-anchor="'+(q?'start':'end')+'" fill="'+color+'">'+(q?'E':'C')+' '+values[j]+'</text>':'').join('');
      }).join('')+[6,8,12].slice(-n).map((t,j)=>'<text x="'+(45+230*j/(n-1))+'" y="155" text-anchor="middle">'+t+' h</text>').join('')+'</svg>';
    }else{
      body=s.series.map(([key,v],j)=>'<div class="datum"><span>'+esc(caption(key))+'</span><div style="--zero:'+pos(0)+'%"><i style="left:'+pos(Math.min(0,+v))+'%;width:'+Math.abs(pos(v)-pos(0))+'%"></i></div><b>'+v.replace('-','−')+'</b></div>').join('');
    }
    const unit=s.unit.includes('er ·')?l('Observed ratio · configuration unassigned','实验比例 · 未指定绝对构型'):s.unit;
    return '<figure class="values"><figcaption>'+esc(unit)+'</figcaption>'+body+'</figure>';
  }
  function attachPlayer(section,current,part,initialView,initialFrame){
    const container=$('.model-place',section);
    container.append(get('template').content.cloneNode(true));
    const node=k=>$('.tr-'+k,container);
    const viewer=makeViewer(node('scene')),seek=node('seek');
    const lens=flag=>{
      viewer.setFocus(flag);
      node('focus').setAttribute('aria-pressed',flag);
      node('all').setAttribute('aria-pressed',!flag);
    };
    node('focus').onclick=()=>lens(true);
    node('all').onclick=()=>lens(false);
    let seriesY=[];
    let frames,index,timer,model,energies,variant,ready=false;
    const options=node('options'),s=story[current];
    const names={A_Cl1:'A·Cl⁻',B_Cl1:'B·Cl⁻',C_same_Cl0_plus:'C·Cl⁻',D_same_Cl2:'D·Cl⁻',E_Cl0:'E·Cl⁻',ts_opt_scan124:'TS',irc_q1_m6_IRC_F:'IRC'};
    options.hidden=s.models.length<2;
    options.innerHTML=s.models.map(k=>'<button>'+(names[k]||(run.task==='T30'?l('Compound ','分子 ')+k.match(/\d/)[0]:k))+'</button>').join('');
    all('button',options).forEach((b,n)=>b.onclick=()=>structure(n));
  function structure(n){
    stop();
    const [name,offset]=story[current].models[n].split('@');
    model=name;variant=n;
    all('button',node('options')).forEach((b,j)=>b.setAttribute('aria-pressed',j===n));
    frames=STRUCTURES[name].frames;
    const legend=[...new Set(frames[0].atoms.map(a=>a[0]))];
    node('legend').innerHTML=legend.map(k=>'<span style="--el:'+viewer.colors[k]+'">'+k+'</span>').join('');
    node('path').hidden=frames.length===1;
    if(frames.length>1){
      seek.max=frames.length-1;
      energies=frames.map(f=>(f.hartree-frames[0].hartree)*627.509474);
      node('scale').textContent=(name==='irc'?'IRC':l('Optimization','优化'))+l(' · SVP ΔE vs frame 1',' · SVP ΔE 相对首帧');
      const lo=Math.min(...energies),hi=Math.max(...energies);
      const line=energies.map((e,j)=>[600*j/+seek.max,66-60*(e-lo)/(hi-lo)]);
      seriesY=line.map(p=>100*p[1]/75);
      $('svg',node('plot')).innerHTML='<polygon points="0,75 '+line.join(' ')+' 600,75" fill="#203e40"/><polyline fill="none" stroke="#83efcf" stroke-width="2" points="'+line.join(' ')+'"/>';
    }
    const marks=node('markers');
    marks.hidden=frames.length<2;
    const points=name==='irc'?[[0,l('Peroxide','过氧侧')],[10,l('Saddle','鞍点')],[21,l('Cleaved','断裂侧')]]:[[0,l('Start','起点')],[57,l('Step 58','第 58 步')],[114,l('Optimized','优化终点')]];
    if(!marks.hidden){
      marks.innerHTML=points.map(([idx,label])=>'<button>'+label+' <b>'+frames[idx].measure[0].toFixed(2)+' Å</b></button>').join('');
      all('button',marks).forEach((b,j)=>b.onclick=()=>{stop();paint(points[j][0])});
    }
    paint(Number(offset||0));
    const canFocus=Boolean(frames[0].measure);
    node('lens').hidden=!canFocus;
    lens(canFocus&&run.task==='T21');
  }
  function paint(n){
    const f=frames[n];
    index=n;viewer.show(frames,n);
    if(!timer&&!journey.playing)syncFrame();
    if(f.measure){
      const [d,a,b]=f.measure;
      node('readout').innerHTML=[f.atoms[b][0],f.atoms[a][0]].join('···')+' <b>'+d.toFixed(3)+' Å</b>';
    }else node('readout').textContent=f.atoms.length+l(' atoms',' 个原子');
    node('file').textContent=f.file+'  ·  #'+f.number;
    if(frames.length===1)return;
    node('energy').textContent=fmt(energies[n],true)+' kcal/mol';
    node('absolute').textContent=f.hartree.toFixed(6)+' Eₕ';
    node('frame').textContent=(n+1)+' / '+frames.length;
    node('back').disabled=n===0;
    node('forward').disabled=n===frames.length-1;
    seek.value=n;
    node('plot').style.setProperty('--vertical',seriesY[n]+'%');
    node('plot').style.setProperty('--at',100*n/+seek.max+'%');
  }
  function syncFrame(){
    if(ready)activate(current,true);
  }
  function stop(){
    if(timer)syncFrame();
    clearInterval(timer);timer=null;
    node('play').innerHTML=icons.play;node('play').title=l('Play','播放');
  }
  node('play').onclick=()=>{
    if(timer)return stop(); players.forEach(p=>p.stop());activate(current,true);
    if(index===frames.length-1)paint(0);
    node('play').innerHTML=icons.pause;node('play').title=l('Pause','暂停');
    timer=setInterval(()=>{
      paint(index+1);
      if(index===frames.length-1)stop();
    },model==='irc'?280:90);
  };
  seek.oninput=()=>{stop();paint(+seek.value)};
  node('reset').onclick=viewer.reset;
  node('back').innerHTML=icons['skip-back'];
  node('forward').innerHTML=icons['skip-forward'];
  node('back').onclick=()=>{stop();paint(index-1)};
  node('forward').onclick=()=>{stop();paint(index+1)};
  node('download').onclick=()=>{
    stop();
    const f=frames[index],a=document.createElement('a');
    a.download=run.task+'-'+model+'-'+(index+1)+'.xyz';
    const xyz=[f.atoms.length,f.file+' #'+f.number+(f.hartree?' E '+f.hartree+' Eh':''),...f.atoms.map(v=>v.join(' '))].join('\n')+'\n';
    a.href=URL.createObjectURL(new Blob([xyz],{type:'text/plain'}));a.click();
    setTimeout(()=>URL.revokeObjectURL(a.href),1500);
  };
    stop();
    structure(current===part && s.models[initialView]?initialView:0);
    if(current===part && frames[initialFrame])paint(initialFrame);
    ready=true;
    players.set(current,{stop,storyFrame(t){
      if(frames.length>1){
        const n=Math.round(Math.min(1,Math.max(0,(t-.07)/.84))*(frames.length-1));
        if(index!==n)paint(n);
      }else if(s.models.length>1){
        const n=Math.min(s.models.length-1,Math.floor(t*s.models.length));
        if(variant!==n)structure(n);
      }
    },destroy:viewer.destroy,pause(){clearInterval(timer);timer=null;stop()},state:()=>({view:variant?variant+1:null,frame:frames.length>1?index+1:null})});
  }
  for(const r of runs)menu.add(new Option(r.task+' · '+label(r)+(chapters[r.id].some(x=>x.models.length)?'   / 3D':''),r.id));
  menu.onchange=()=>openRun(runs.find(r=>r.id===menu.value));
  function openRun(r,part=0){
    players.forEach(p=>{p.pause();p.destroy()});players.clear();sections=[];active=-1;
    get('scenes').replaceChildren();scenes=[];
    menu.value=r?.id||'';
    get('note').hidden=!!r&&!!chapters[r.id];
    get('reader').hidden=!get('note').hidden;
    if(get('reader').hidden){
      get('note').innerHTML=l('No trace available.','暂无此运行的计算轨迹。')+(r?' <a href="reports.html?case='+r.id+'">'+l('Read report','查看报告')+'</a>':'');
      return;
    }
    run=r;story=chapters[r.id];
    get('task').innerHTML=r.task+' · '+l('Task','研究题')+icon('up');
    get('task').href='tasks.html?id='+r.task;
    const score=get('score');
    score.textContent=l('Report score ','报告得分 ')+fmt(r.score);
    get('report').href=url(r,'reports');
    score.href=r.main?'tasks.html?id='+r.task+'&panel=scores&agent='+STUDY.agents.findIndex(a=>a.name===r.name)+'&mode='+r.mode:get('report').href;
    const others=runs.filter(a=>a.task===r.task&&a.id!==r.id);
    get('others').innerHTML=others.length?'<strong>'+l('Same task','同题研究')+'</strong>'+others.map(a=>'<a href="'+url(a)+'">'+label(a)+icon('up')+'</a>').join(''):'';

    get('question').textContent=TRACE_DATA.questions[r.id][+zh];
    journey.open(r,story,params.get('layout')==='read');
    get('content').classList.remove('at-end');
    get('content').replaceChildren();
    get('steps').innerHTML=story.map((s,i)=>'<button><span>'+pad(i+1)+'</span>'+title(s)+'</button>').join('');
    all('button',get('steps')).forEach((b,i)=>b.onclick=()=>go(i));
    jump.replaceChildren(...story.map((s,i)=>new Option(pad(i+1)+' / '+pad(story.length)+'  '+title(s),i)));
    sections=story.map(article);
    get('content').insertAdjacentHTML('beforeend','<section class="tr-verdict"><strong>'+l('What this run establishes','本次研究的结论与局限')+'</strong><p>'+esc(TRACE_DATA.questions[r.id][2+Number(zh)])+'</p><a href="'+get('report').href+'">'+l('Read the report','阅读全文')+icon('up')+'</a></section>');
    layOut();
    story.forEach((s,i)=>{if(s.models.length)attachPlayer(scenes[i],i,part,targetView,targetFrame)});
    const zoom=get('zoom');
    all('.sketch').forEach(b=>b.onclick=()=>{
      const img=$('img',b);
      $('img',zoom).src=img.src;$('img',zoom).alt=img.alt;
      zoom.showModal();
    });
    zoom.onclick=e=>{if(e.target===zoom)zoom.close()};
    if(journey.reading&&part>0&&sections[part])go(part);
    else{window.scrollTo(0,0);activate(sections[part]?part:0,true)}
  }
  const freeze=()=>{journey.pause();players.forEach(p=>p.stop());activate(active,true)};
  $('.tr-context .copy-link').addEventListener('click',freeze,true);
  $('.language').addEventListener('click',freeze,true);
  history.scrollRestoration='manual';
  const id=params.get('case')??(params.has('id')||params.has('agent')?
    PAPER_RUNS[STUDY.agents[params.get('agent')]?.name]?.[params.get('mode')||'ar']?.[Number(params.get('id')?.slice(1))-1]:'a18996213f1df68b');
  openRun(reports.find(r=>r.id===id),requestedPart);
  if(params.get('play')==='1'){
    save({play:null});
    document.getElementById('arc-play').click();
  }
})();
