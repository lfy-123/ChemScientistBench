(() => {
  'use strict';
  const pageSize = 12;
  const clock = s => {
    if (!Number.isFinite(s)) return '—';
    const t=Math.round(Math.abs(s)*1000);
    const h=Math.floor(t/3600000), m=Math.floor(t/60000)%60;
    return (s<0?'−':'')+[h,m,Math.floor(t/1000)%60].map(n=>String(n).padStart(2,'0')).join(':')+
      (t%1000?'.'+String(t%1000).padStart(3,'0'):'');
  };
  const duration = s => Number.isFinite(s) ? (s<60?s+' s':clock(s)) : '—';
  const compute = e => /^(?:submit_|execute_|optimize_|calculate_|generate_|derive_|locate_|scan_|search_reaction_|trace_intrinsic_)/.test(e.tool);
  const issue = e => e.status!=='success';
  const long = e => Number.isFinite(e.duration)&&e.duration>=60;
  const kind = e => e.tool.startsWith('submit_') ? l('Submit','提交') :
    compute(e)?l('Compute / action','计算或操作'):e.tool.startsWith('wait_')?l('Wait','等待'):
    e.tool.startsWith('validate_')?l('Validate','校验'):l('Other','其他');
  const state = e => e.status==='unpaired'?l('No return','缺少返回'):e.status;
  const files = list => list?.length ? '<ul>'+list.map(f=>'<li>'+esc(f)+'</li>').join('')+'</ul>' : '—';

  window.renderExecutionLog = (container,record,events) => {
    const total=events.length;
    if(!total){
      container.textContent=l('No archived tool calls.','暂无工具调用记录。');
      return;
    }
    const modes=[
      [l('All','全部'),()=>true],
      [l('Compute / submit','计算与提交'),compute],
      [l('Non-success','非成功'),issue],
      [l('≥ 60 s','≥ 60 秒'),long]
    ];
    const counts=modes.map(([,test])=>events.filter(test).length);
    const tools=[...new Set(events.map(e=>e.tool))].sort();
    const terms=events.map(e=>[e.seq,e.tool,e.detail,e.status,...(e.inputs||[]),...(e.outputs||[])].join(' ').toLowerCase());
    const root=document.createElement('section');
    container.replaceChildren(root);
    root.className='xl-log';
    const el = name=>root.querySelector('.xl-'+name);
    const buttons = modes.map(([label],i)=>'<button type="button" data-mode="'+i+'">'+label+' <span>'+counts[i]+'</span></button>').join('');
    const jump=l('Go to call number','定位到调用序号'),search=l('Tool, file or status','工具、文件或状态');
    const prev=l('Previous call','上一条'),next=l('Next call','下一条');
    const missing=events.filter(e=>e.status==='unpaired').length;
    root.innerHTML='<div class="xl-heading"><h2>'+l('Execution trace','执行轨迹')+'</h2><span>'+
      l(total+' calls · '+(total-counts[2])+' successful returns',total+' 次调用 · '+(total-counts[2])+' 次成功返回')+
      (missing?l(' · '+missing+' missing returns',' · '+missing+' 次缺少返回'):'')+'</span></div>'+
      '<div class="xl-overview"><div class="xl-axis"><span>'+l('Return time','返回耗时')+'<small>'+l('log scale','对数尺度')+'</small></span>'+
      '<span>'+l('Compute / submit','计算与提交')+'</span><span>'+l('Non-success','非成功')+'</span></div>'+
      '<div class="xl-chart"><svg preserveAspectRatio="none" viewBox="0 0 1200 104" aria-hidden="true"></svg>'+
      '<span class="xl-crosshair"></span><output class="xl-tip" hidden></output>'+
      '<input type="range" min="0" max="'+(total-1)+'" step="1" value="0" aria-label="'+l('Call sequence','调用序列')+'"></div></div>'+
      '<div class="xl-scale"><span>#'+events[0].seq+'</span><span>'+l('Call sequence','调用序号')+'</span><span>#'+events[total-1].seq+'</span></div>'+
      '<div class="xl-filters"><div class="xl-modes">'+buttons+'</div>'+
      '<select class="xl-tools" aria-label="'+l('Filter by tool','按工具筛选')+'"></select>'+
      '<label class="xl-search">'+icon('search')+'<input type="search" aria-label="'+search+'" placeholder="'+search+'"></label></div>'+
      '<div class="xl-context"><output class="xl-count" aria-live="polite"></output><button type="button" class="xl-clear">'+l('Clear filters','清空筛选')+'</button>'+
      '<form class="xl-locate"><label># <input inputmode="numeric" pattern="[0-9]+" aria-label="'+jump+'" required></label><button title="'+jump+'" aria-label="'+jump+'">'+icon('right')+'</button></form></div>'+
      '<div class="xl-split"><div class="xl-list"><div class="xl-rows"></div><div class="xl-pages"><button title="'+l('Previous page','上一页')+'">'+icon('left')+'</button><output></output><button title="'+l('Next page','下一页')+'">'+icon('next')+'</button></div></div>'+
      '<div class="xl-detail"><div class="xl-controls"><b></b><button title="'+prev+'" aria-label="'+prev+'">'+icon('left')+'</button><button title="'+next+'" aria-label="'+next+'">'+icon('next')+'</button></div><div class="xl-event"></div></div></div>'+
      '<p class="xl-note">'+l('Time is relative to the first call. Durations describe interface calls, including waits. Success does not establish job completion or scientific validity. File lists are requests, not verified outputs.',
      '时间相对首次调用。耗时仅指接口调用，包含等待。成功返回不代表作业完成或科学结论成立。文件清单来自请求，不代表产物已生成。')+'</p>';
    const provenance=[];
    if(record.gaps?.length)provenance.push(l('No event at #','未记录的调用序号：#')+record.gaps.join(', #'));
    if(record.recovered||record.completions)provenance.push(l('Secondary log: '+record.recovered+' calls and '+record.completions+' returns recovered.','独立工具记录补回 '+record.recovered+' 次调用和 '+record.completions+' 条返回。'));
    if(provenance.length){
      const message=document.createElement('p');message.className='xl-note';message.textContent=provenance.join(' · ');
      el('heading').after(message);
    }
    const modesBar=el('modes'),tool=el('tools'),query=el('search').querySelector('input');
    const chart=el('chart'),seek=chart.querySelector('input'),tip=el('tip');
    const pages=el('pages'),controls=el('controls'),rows=el('rows');
    const [back,forward]=controls.querySelectorAll('button');
    const [older,newer]=pages.querySelectorAll('button');
    const locate=el('locate'),sequence=locate.querySelector('input');
    tool.add(new Option(l('All tools','全部工具'),''));
    tools.forEach(name=>tool.add(new Option(name,name)));
    let mode=0,filtered=[],position=0,lastPage=-1;
    // Aggregate only the overview when there are more calls than pixels.
    const width=Math.min(total,1200),bins=Array.from({length:width},()=>({time:-1,calc:false,bad:false}));
    let peak=1;
    events.forEach((e,i)=>{
      const bin=bins[Math.floor(i*width/total)];
      if(Number.isFinite(e.duration))bin.time=Math.max(bin.time,e.duration);
      if(compute(e))bin.calc=true;
      if(issue(e))bin.bad=true;
      peak=Math.max(peak,bin.time);
    });
    const xstep=1200/width;
    chart.querySelector('svg').innerHTML=bins.map((bin,i)=>{
      const x=(i+.5)*xstep, bar=Math.max(.9,Math.min(16,xstep*.78));
      const line=(top,height,color)=>'<rect x="'+(x-bar/2)+'" y="'+top+'" width="'+bar+'" height="'+height+'" fill="'+color+'"/>';
      const h=2+50*Math.log1p(bin.time*1000)/Math.log1p(peak*1000);
      return (bin.time<0?'':line(54-h,h,bin.time>=60?'#09090b':'#96969e'))+
        (bin.calc?line(64,13,'#18181b'):'')+(bin.bad?line(87,13,'#18181b'):'');
    }).join('');
    function refresh(index){
      const text=query.value.trim().toLowerCase();
      filtered=[];
      events.forEach((e,i)=>{
        if(modes[mode][1](e)&&(!tool.value||tool.value===e.tool)&&terms[i].includes(text))filtered.push(i);
      });
      Array.from(modesBar.children).forEach((b,i)=>b.setAttribute('aria-pressed',i===mode));
      el('count').textContent=filtered.length?l(filtered.length+' of '+total+' calls',filtered.length+' / '+total+' 次调用'):l('No matching calls','没有匹配的调用');
      el('split').hidden=!filtered.length;
      el('crosshair').hidden=!filtered.length;
      lastPage=-1;
      if(filtered.length)show(Math.max(0,filtered.indexOf(index)));
    }
    function show(at){
      if(at<0||at>=filtered.length)return;
      position=at;
      const i=filtered[at],e=events[i],page=Math.floor(at/pageSize);
      seek.value=i;
      seek.setAttribute('aria-valuetext','#'+e.seq+' '+e.tool);
      chart.style.setProperty('--at',100*(i+.5)/total+'%');
      if(page!==lastPage){
        lastPage=page;
        rows.innerHTML=filtered.slice(page*pageSize,(page+1)*pageSize).map((idx,j)=>{
          const row=events[idx];
          return '<button data-row="'+(page*pageSize+j)+'" title="'+esc(row.tool+' · '+state(row))+'"><span>#'+esc(row.seq)+'</span>'+
            '<span class="'+(compute(row)?'xl-key':'')+'">'+esc(row.tool)+'</span><span>'+duration(row.duration)+'</span>'+
            '<span aria-label="'+esc(state(row))+'">'+(issue(row)?'<b>!</b>':'✓')+'</span></button>';
        }).join('');
        pages.querySelector('output').textContent=(page+1)+' / '+Math.ceil(filtered.length/pageSize);
        older.disabled=page===0;newer.disabled=(page+1)*pageSize>=filtered.length;
      }
      Array.from(rows.children).forEach((row,j)=>row.setAttribute('aria-current',j===at%pageSize));
      back.disabled=at===0;forward.disabled=at===filtered.length-1;
      controls.querySelector('b').textContent='#'+e.seq+' · '+kind(e);
      if(ready)save({call:e.seq});
      const item=(key,val)=>'<dt>'+key+'</dt><dd>'+val+'</dd>';
      el('event').innerHTML='<h3>'+esc(e.tool)+'</h3>'+
        (e.detail?'<p>'+esc(e.detail)+'</p>':'')+'<dl>'+
        item(l('Return','返回状态'),esc(state(e)))+
        (e.source?item(l('Source','来源'),e.source==='trace'?l('Separate tool log','独立工具记录'):l('Return from separate tool log','返回来自独立工具记录')):'')+
        (e.resultStatus?item(l('Result file','独立结果文件'),esc(e.resultStatus)+l(' · no end timestamp',' · 无返回时间')):'')+
        item(l('Start offset','相对起点'),clock(e.at))+
        item(l('Call duration','接口耗时'),duration(e.duration))+
        item(l('Requested inputs','请求输入'),files(e.inputs))+
        item(l('Requested outputs','请求输出'),files(e.outputs))+'</dl>';
    }
    function jumpTo(i){
      const at=filtered.indexOf(i);
      if(at!==-1)return show(at);
      mode=0;tool.value='';query.value='';
      refresh(i);
    }
    modesBar.onclick=e=>{
      const b=e.target.closest('button');
      if(b){mode=Number(b.dataset.mode);refresh(filtered[position])}
    };
    query.oninput=tool.onchange=()=>refresh(filtered[position]);
    el('clear').onclick=()=>{
      mode=0;tool.value='';query.value='';sequence.value='';
      sequence.setCustomValidity('');
      refresh(filtered[position]);
    };
    rows.onclick=e=>{
      const b=e.target.closest('button');
      if(b)show(+b.dataset.row);
    };
    older.onclick=()=>show((lastPage-1)*pageSize);
    newer.onclick=()=>show((lastPage+1)*pageSize);
    back.onclick=()=>show(position-1);
    forward.onclick=()=>show(position+1);
    sequence.oninput=()=>sequence.setCustomValidity('');
    locate.onsubmit=e=>{
      e.preventDefault();
      const idx=events.findIndex(x=>x.seq===Number(sequence.value));
      if(idx>=0)jumpTo(idx);
      else{
        sequence.setCustomValidity(l('No call with this number','未找到这个序号'));
        sequence.reportValidity();
      }
    };
    function hover(e){
      const box=chart.getBoundingClientRect();
      const x=Math.min(1,Math.max(0,(e.clientX-box.left)/box.width));
      const index=Math.min(total-1,Math.floor(x*total)), call=events[index];
      tip.hidden=false;
      tip.textContent='#'+call.seq+' · '+call.tool+' · '+duration(call.duration)+' · '+state(call);
      tip.style.left=Math.max(0,Math.min(x*box.width-tip.offsetWidth/2,box.width-tip.offsetWidth))+'px';
      return index;
    }
    seek.onpointermove=hover;
    seek.onpointerleave=()=>tip.hidden=true;
    seek.oninput=()=>jumpTo(+seek.value);
    seek.onclick=e=>{if(e.detail)jumpTo(hover(e))};
    let ready=false;
    refresh();
    const target=events.findIndex(e=>e.seq===Number(params.get('call')));
    if(target>=0)jumpTo(target);
    ready=true;
  };
})();
