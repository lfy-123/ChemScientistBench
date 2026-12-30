// Scientific chapters are indexed by the report. The event strip uses the separate observed clock.
function createJourney({choose,readMode,frame,halt,summary}){
  const el=k=>document.getElementById('arc-'+k);
  const nodes=el('nodes'),play=el('play'),seek=el('seek'),speed=el('speed'),clock=el('clock');
  const icons=TRACE_DATA.icons;
  let run,steps,point=0,total=0,raf=0,prev=0,playing=false,reading=false,tickStart=0,loaded='';
  const dwell=8000;
  const count=t=>String(t).padStart(2,'0');
  const label=t=>count(Math.floor(t/60000))+':'+count(Math.floor(t%60000/1000));
  function face(){
    const word=playing?l('Pause','暂停'):point>=total?l('Replay','重新播放'):l('Play all','全程回放');
    play.innerHTML=icons[playing?'pause':'play']+'<span>'+word+'</span>';
    play.title=word;play.setAttribute('aria-label',word);
    el('mode').querySelector('span').textContent=reading?l('Player','回放视图'):l('Read all','连续阅读');
    el('mode').setAttribute('aria-pressed',reading);
  }
  function pause(){
    if(raf)cancelAnimationFrame(raf);
    playing=false;raf=0;face();
  }
  function update(){
    seek.value=Math.round(point);
    seek.style.setProperty('--progress',100*point/total+'%');
    el('time').textContent=label(point)+' / '+label(total);
    seek.setAttribute('aria-valuetext',label(point));
    nodes.style.setProperty('--progress',100*point/total+'%');
  }
  function mark(i,align){
    for(const [n,b] of [...nodes.children].entries()){
      b.setAttribute('aria-current',n===i?'step':'false');
      b.classList.toggle('passed',n<i);
    }
    el('prev').disabled=i===0;
    el('next').disabled=i===steps.length-1;
    if(align){point=i*dwell;update()}
  }
  function mode(want){
    reading=want;
    document.body.classList.toggle('arc-reading',want);
    document.body.classList.toggle('arc-studio',!want);
    readMode(want);
    face();
  }
  function render(t){
    point=Math.min(total,Math.max(0,t));
    const n=Math.min(steps.length-1,Math.floor(point/dwell));
    const goal=point;choose(n,false);point=goal;
    frame(n,(point-n*dwell)/dwell);
    update();
    if(point>=total){pause();summary(true)}
    else summary(false);
  }
  function tick(now){
    if(!playing)return;
    const dt=Math.min(200,now-tickStart);tickStart=now;
    render(point+dt*Number(speed.value));
    if(playing)raf=requestAnimationFrame(tick);
  }
  function select(i){
    if(i<0||i>=steps.length)return;
    pause();halt();showMap(false);summary(false);
    choose(i,reading);mark(i,true);
  }
  play.onclick=()=>{
    if(playing){pause();choose(prev,false,true);return}
    halt();showMap(false);
    if(reading)mode(false);
    if(point>=total)render(0);
    tickStart=performance.now();playing=true;face();raf=requestAnimationFrame(tick);
  };
  seek.oninput=()=>{pause();halt();showMap(false);if(reading)mode(false);render(Number(seek.value))};
  el('prev').onclick=()=>select(prev-1);
  el('next').onclick=()=>select(prev+1);
  el('mode').onclick=()=>{
    pause();halt();summary(false);mode(!reading);select(prev);
  };
  document.addEventListener('visibilitychange',()=>{if(document.hidden)pause()});
  document.addEventListener('keydown',e=>{
    if(e.key==='Escape'&&playing)pause();
  });
  for(const event of ['pointerdown','keydown']){
    $('.notebook').addEventListener(event,pause,true);
  }
  function showMap(visible){
    document.body.classList.toggle('arc-wide',visible);
    if(visible)requestAnimationFrame(()=>all('.arc-thumb').forEach(c=>{
      if(c.width===300&&c.height===150&&c.render)c.render();
    }));
    el('overview').setAttribute('aria-pressed',visible);
    el('overview').querySelector('span').textContent=visible?l('Steps','查看步骤'):l('Map','研究全图');
    el('overview').title=el('overview').querySelector('span').textContent;
    save({map:visible?1:0});
  }
  el('overview').onclick=()=>{
    pause();halt();if(reading)mode(false);
    showMap(!document.body.classList.contains('arc-wide'));
  };
  function map(r,route){
    const [ids,a,b,c,d]=route.lanes;
    const deck=el('map');
    deck.innerHTML='';
    const index=r.id;
    for(const side of [0,1]){
      const row=document.createElement('div');
      row.className='arc-lane';
      row.innerHTML='<div class="arc-topic"><span>'+(['I','II'][side])+'</span><strong>'+(side?l(c,d):l(a,b))+'</strong></div>';
      for(const [j,s] of steps.entries()){
        if(ids.includes(String(j+1))===!!side)continue;
        const link=document.createElement('button');
        link.className='arc-step'+(j+1===route.turn?' arc-pivot':'');
        const vals=s.series,stamps=vals.length>4?[vals[0],vals[vals.length-1]]:vals.slice(0,3);
        const pair=stamps.map(([key,v])=>'<span>'+esc(zh?({Styrene:'苯乙烯',Major:'主要',Minor:'次要',Ketone:'酮',Alcohol:'醇'}[key]||key):key)+' <b>'+esc(v.replace('-','−'))+'</b></span>').join('');
        let metric='<div class="arc-nums">'+pair+'</div><span class="arc-unit">'+esc(s.unit)+'</span>';
        if(index==='9a50eb55af7d4ed7'&&j===3)metric='<div class="arc-return"><span>α / β · ΔE = 0.37 kcal/mol</span>'+icon('right')+'<b>'+l('Back to reactants','回到反应物')+'</b><span>ΔΔG‡ = ?</span></div>';
        link.innerHTML='<div class="arc-kind"><span>'+count(j+1)+'</span>'+esc(s.title[+zh])+'</div><strong>'+esc(route.steps[j][+zh])+'</strong>'+metric;
        link.onclick=()=>select(j);
        const art=s.models[0]?.split('@');
        if(art){
          const frames=STRUCTURES[art[0]].frames;
          const thumb=document.createElement('canvas');
          thumb.className='arc-thumb';
          link.prepend(thumb);
          thumb.render=()=>{
            if(!thumb.isConnected||!thumb.clientWidth)return;
            const viewer=makeViewer(thumb);
            viewer.show(frames,Number(art[1]||0));
            if(r.task==='T21')viewer.zoom(1.4);
            viewer.destroy();
          };
        }else if(s.images.length){
          const pics=document.createElement('div');pics.className='arc-mini';
          const keys=s.images.length===2&&s.images[0]==='DHN'?[s.images[j%2]]:s.images.slice(0,2);
          pics.innerHTML=keys.map(k=>'<img src="'+(zh?'../':'')+'assets/timeline/molecules/'+k+'.svg" alt="">').join('');
          link.prepend(pics);
        }
        row.append(link);
      }
      deck.append(row);
    }
    const foot=document.createElement('div');foot.className='arc-end';
    foot.innerHTML='<span>'+l('Key decision','关键转折')+' '+count(route.turn)+'</span><p>'+esc(TRACE_DATA.questions[index][2+Number(zh)])+'</p>';
    deck.append(foot);
  }
  function stamp(seconds){
    return [Math.floor(seconds/3600),Math.floor(seconds%3600/60),Math.floor(seconds%60)].map(count).join(':');
  }
  clock.ontoggle=()=>{
    if(!clock.open||loaded===run.id)return;
    const id=run.id,body=$('div',clock);
    const script=document.createElement('script');
    script.src=(zh?'../':'')+'assets/timeline/'+id+'.js';
    script.onerror=()=>{body.textContent=l('No execution log available.','无法读取运行日志。');script.remove()};
    script.onload=()=>{
      script.remove();
      if(run.id!==id||script.trace?.id!==id)return;
      loaded=id;
      const bins=Array.from({length:64},()=>0);
      script.trace.events.forEach(e=>bins[Math.min(63,Math.floor(64*e.at/run.seconds))]++);
      const max=Math.max(...bins);
      body.innerHTML='<div class="arc-bins">'+bins.map((n,j)=>'<i title="'+stamp(run.seconds*j/64)+' · '+n+'" style="height:'+100*n/max+'%"></i>').join('')+'</div>'+
        '<div class="clock-key"><span>00:00:00</span><span>'+l('Calls started per time interval','各时段发起的调用次数')+'</span><span>'+stamp(run.seconds)+'</span></div>'+
        '<p>'+l('Interval from the first observed call to the last return, not the workbook evaluation time. The walkthrough above is organized by research question, not clock time.','横轴为从首次调用到最后一次返回的日志跨度，不等同于工作簿评估用时。上方讲解按研究问题编排，与这些时间段没有一一对应关系。')+'</p>';
    };
    document.head.append(script);
  };
  function open(r,s,read){
    pause();run=TRACE_DATA.runs.find(x=>x.id===r.id);steps=s;point=0;total=steps.length*dwell;prev=0;
    const route=TRACE_DATA.routes[r.id];
    map(r,route);
    showMap(!read&&(params.get('map')==='1'||(!params.has('map')&&!params.has('frame')&&Number(params.get('part'))<=1)||params.get('case')!==r.id));
    seek.max=total;
    el('insight').textContent=route.insight[+zh];
    nodes.style.setProperty('--n',s.length);
    nodes.innerHTML=s.map((step,i)=>'<button class="'+(route.turn===i+1?'arc-turn':'')+'"><span class="arc-dot">'+count(i+1)+'</span><strong>'+esc(step.title[+zh])+'</strong><small>'+esc(route.steps[i][+zh])+'</small></button>').join('');
    [...nodes.children].forEach((b,i)=>b.onclick=()=>select(i));
    clock.open=false;loaded='';$('div',clock).replaceChildren();
    $('summary span',clock).textContent=l('Log span','日志时间跨度')+'　'+stamp(run.seconds)+'　·　'+run.count+l(' calls',' 次调用');
    reading=read;
    document.body.classList.toggle('arc-reading',read);
    document.body.classList.toggle('arc-studio',!read);
    face();update();
  }
  return {pause,open,mark(i){
    if(prev!==i||!playing){prev=i;mark(i,!playing)}
  },get reading(){return reading},get playing(){return playing}};
}
