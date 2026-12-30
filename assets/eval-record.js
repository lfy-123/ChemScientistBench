(() => {
  'use strict';

  const judges = ['GPT-6.1-sol', 'DeepSeek-v4.1-flash', 'Qwen4-max'];

  function scores(record) {
    const means = judgeMeans(record.panel);
    const rows = judges.map((judge,j)=>{
      const rounds = record.panel.slice(j*3,j*3+3);
      const average = means[j];
      const cells = rounds.map((v,i)=>
        '<td title="'+esc(v)+'"><small>'+l('Round ','第 ')+(i+1)+l('',' 轮')+'</small>'+
        '<span>'+fmt(v)+'</span><i aria-hidden="true" style="--mark:'+Math.max(0,Math.min(100,v))+'%"></i></td>'
      ).join('');
      return '<tr><th scope="row">'+judge+'</th>'+cells+'<td><small>'+l('Mean','均分')+'</small><b>'+fmt(average)+'</b></td></tr>';
    }).join('');
    return '<section class="er-grades"><div class="er-mean"><h2>'+l('Scientific score','科学得分')+'</h2>'+
      '<p><strong>'+fmt(record.score)+'</strong> / 100</p>'+
      '<div>'+l('Equal mean of nine ratings. Run status is reported separately.','九次评分等权平均，运行状态单独列示。')+'</div></div>'+
      '<div class="er-matrix"><table aria-label="'+l('Three rounds per judge','每位裁判的三次评分')+'"><thead><tr><th scope="col">'+l('Judge','裁判')+'</th>'+
      [1,2,3].map(n=>'<th scope="col">'+l('Round '+n,'第 '+n+' 轮')+'</th>').join('')+
      '<th scope="col">'+l('Mean','均分')+'</th></tr></thead><tbody>'+rows+'</tbody></table>'+
      '<p>'+l('Sample SD of judge means: ','本题三位裁判均分的样本标准差：')+fmt(judgeSD(means))+
      ' · '+l('Worksheet: ','来源工作表：')+esc(record.sheet)+'</p></div></section>';
  }

  function identity(record) {
    const task = STUDY.tasks.find(t=>t.id===record.task);
    const taskName = task ? (zh ? task.zh : task.title) : record.task;
    const id = encodeURIComponent(record.id);
    const facts = [
      record.name,
      record.mode==='mg' ? l('Method-guided','方法引导') : l('Autonomous','自主科研'),
      studyLabel(record),
      record.effort ? l('Effort: ','推理强度：')+record.effort : null
    ];
    return '<div class="er-title"><div class="er-links"><a href="tasks.html?id='+encodeURIComponent(record.task)+'">'+
      esc(record.task)+' · '+l('Task','研究题')+icon('up')+'</a>'+
      '<a href="reports.html?case='+id+'">'+l('Full report','完整报告')+icon('up')+'</a>'+
      (record.trace ? '<a href="traces.html?case='+id+'">'+icon('play')+l('Featured replay','精选回放')+'</a>' : '')+'</div>'+
      '<h1>'+esc(taskName)+'</h1><div class="er-meta">'+facts.filter(Boolean).map(v=>'<span>'+esc(v)+'</span>').join('')+
      '<span>'+l('Status: ','运行状态：')+esc(runStatusLabels[record.status]||record.status)+'</span></div>'+
      (record.sourceStatus==='suspended_infrastructure'?'<p class="er-budget-note">'+l(
        'The chemistry service failed to restart with about 12 seconds left in the 96-hour budget. This run counts as budget exhausted.',
        '96 小时的有效研究预算仅剩约 12 秒时，化学计算服务未能重启。本次按预算耗尽统计。')+'</p>':'')+'</div>';
  }

  const range = section=>'L'+section.start+(section.start===section.end?'':'–'+section.end);
  const number = i=>String(i+1).padStart(2,'0');

  function evidence(container,report) {
    const lines = report.original.split(/\r\n|\n|\r/);
    const sections = report.sections.length ? report.sections : [{start:1,end:lines.length,title:'',focus:null}];
    const heading = l('Report evidence','报告证据');
    const previous = l('Previous section','上一节'), next = l('Next section','下一节');
    container.innerHTML = '<h2>'+heading+'</h2><p>'+l('Sections follow the report, not the execution timeline.','按原报告顺序排列，不代表执行时序。')+'</p>'+
      '<div class="er-reader"><div class="er-contents" role="group" aria-label="'+heading+'"></div>'+
      '<div class="er-source"><div class="er-chooser"><button title="'+previous+'" aria-label="'+previous+'">'+icon('left')+'</button>'+
      '<select aria-label="'+l('Section','报告章节')+'"></select><button title="'+next+'" aria-label="'+next+'">'+icon('next')+'</button></div>'+
      '<h3 lang="en"></h3><div class="er-label"></div>'+
      '<div class="er-lines" role="region" lang="en" aria-label="'+l('Report text','报告原文')+'" tabindex="0"></div></div></div>';
    const contents = container.querySelector('.er-contents'), chooser = container.querySelector('select');
    const [back,forward] = container.querySelectorAll('.er-chooser button');
    const source = container.querySelector('.er-lines');
    const excerpts = document.createElement('ol');
    excerpts.className='er-excerpts';
    container.querySelector('.er-reader').before(excerpts);
    const entries = sections.map((section,i)=>{
      const entry = document.createElement('button');
      const name = section.title || range(section);
      const step=document.createElement('li'), jump=document.createElement('button');
      jump.innerHTML='<span>'+number(i)+'</span><b>'+esc(name)+'</b><span>'+range(section)+'</span>';
      jump.onclick=()=>{open(i);source.closest('.er-reader').scrollIntoView({block:'start'});source.focus({preventScroll:true})};
      step.append(jump);
      if(section.focus!=null){
        const excerpt=document.createElement('blockquote');
        const reference=document.createElement('small');
        reference.textContent='L'+section.focus+' · ';
        excerpt.append(reference,document.createTextNode(lines[section.focus-1]));
        excerpt.lang='en';
        step.append(excerpt);
      }
      excerpts.append(step);
      entry.innerHTML = '<span>'+number(i)+'</span><span lang="en">'+esc(name)+'</span>';
      entry.onclick = ()=>open(i);
      contents.append(entry);
      chooser.add(new Option(number(i)+' · '+name,i));
      return entry;
    });
    function open(i, init=false) {
      const section = sections[i];
      chooser.value = String(i);
      back.disabled = i===0;
      forward.disabled = i===sections.length-1;
      entries.forEach((entry,j)=>entry.setAttribute('aria-current',j===i?'true':'false'));
      const selected = entries[i];
      if(selected.offsetTop<contents.scrollTop || selected.offsetTop+selected.offsetHeight>contents.scrollTop+contents.clientHeight){
        contents.scrollTop=selected.offsetTop;
      }
      container.querySelector('h3').textContent = section.title || range(section);
      container.querySelector('.er-label').textContent = number(i)+' / '+sections.length+' · '+range(section);
      source.replaceChildren();
      const fragment = document.createDocumentFragment();
      for(let n=section.start;n<=section.end;n++) {
        const row = document.createElement('div');
        const index = document.createElement('span');
        index.textContent = String(n);
        row.append(index,document.createTextNode(lines[n-1]));
        if(n===section.focus)row.className='er-focus';
        fragment.append(row);
      }
      source.append(fragment);
      const highlight = source.querySelector('.er-focus');
      source.scrollTop = highlight ? Math.max(0,highlight.offsetTop-64) : 0;
      if(!init)save({section:i+1});
    }
    chooser.onchange = ()=>open(chooser.selectedIndex);
    back.onclick = ()=>open(chooser.selectedIndex-1);
    forward.onclick = ()=>open(chooser.selectedIndex+1);
    const requested = Number(new URLSearchParams(location.search).get('section'))-1;
    open(sections[requested]?requested:0,true);
    return line=>{
      const i=sections.findIndex(s=>s.start<=line&&s.end>=line);
      if(i<0)return;
      open(i);
      source.querySelector('.er-focus')?.classList.remove('er-focus');
      const row=source.children[line-sections[i].start];
      row.classList.add('er-focus');
      source.scrollTop=Math.max(0,row.offsetTop-48);
      source.closest('.er-reader').scrollIntoView({block:'start'});
    };
  }

  window.renderEvaluation = (container, record, report)=>{
    container.innerHTML = '<div class="er-detail">'+identity(record)+'</div>'+
      '<div id="research-tabs"></div><section id="science-results"></section><div id="eval-events"></div><div class="er-detail" id="research-scores">'+scores(record)+'</div><section class="er-evidence" id="research-source"></section>';
    const locate=evidence(container.querySelector('.er-evidence'),report);
    renderScience(container,record,report,locate);
  };
})();
