(() => {
  'use strict';
  const form = $('#library-filter');
  const tasks = STUDY.tasks.filter(t => /^T\d\d$/.test(t.id));
  const modes = {ar: l('Autonomous', '自主科研'), mg: l('Method-guided', '方法引导')};
  const states = runStatusLabels;
  const flag = r => r.status === 'completed' ? '' :
    '<em class="library-status">'+states[r.status]+'</em>';
  const records = REPORT_INDEX.map(r => {
    const agent = STUDY.agents.findIndex(a => a.name === r.name);
    const taskInfo = tasks.find(t => t.id === r.task);
    const score = r.main ? STUDY.agents[agent][r.mode].values[tasks.indexOf(taskInfo)] : r.score;
    const search = [r.name, r.id, r.task, taskInfo.title, taskInfo.zh, ...taskInfo.theme,
      r.mode, r.effort, taskInfo.paper, r.status, states[r.status]].join(' ').toLowerCase();
    return {...r, agent, taskInfo, score, search};
  }).sort((a,b) => a.task.localeCompare(b.task) || b.main-a.main ||
    a.mode.localeCompare(b.mode) || a.agent-b.agent || a.run-b.run || a.id.localeCompare(b.id));

  const series = r => [studyLabel(r),r.effort].filter(Boolean).join(' · ');
  const url = query => 'reports.html' + (query.size ? '?' + query : '');
  const query = new URLSearchParams(params);
  if (query.has('sort')) {
    query.delete('sort');
    save({sort:null});
  }
  const byScore = query.has('id') && query.has('agent') && query.has('mode');
  if (query.has('case') || byScore) {
    const run = query.has('case') ? records.find(r => r.id === query.get('case')) :
      records.find(r => r.main && r.task === query.get('id') &&
        String(r.agent) === query.get('agent') && r.mode === query.get('mode'));
    readReport(run);
    return;
  }

  for (const task of tasks) {
    form.elements.task.add(new Option(task.id+' · '+(zh ? task.zh : task.title), task.id));
  }
  STUDY.agents.forEach((a,i) => form.elements.agent.add(new Option(a.name,i)));
  const status = document.createElement('select');
  status.name = 'status';
  status.setAttribute('aria-label',l('Run status','运行状态'));
  status.add(new Option(l('All statuses','全部状态'),''));
  for (const [value,label] of Object.entries(states)) {
    const count = records.filter(r => r.status === value).length;
    status.add(new Option(label+' ('+count+')',value));
  }
  form.append(status);
  for (const input of form.elements) {
    if (!input.name) continue;
    const value = query.get(input.name) || '';
    if (input.name === 'effort') {
      input.value = ['Medium','High'].find(level => level.toLowerCase() === value.toLowerCase()) || '';
    } else if (input.type === 'checkbox') input.checked = value === '1';
    else input.value = value;
  }
  let currentTask;
  form.oninput = () => list();
  form.elements.trace.onchange = () => list();
  form.elements.order.onchange = () => list();
  form.onsubmit = e => { e.preventDefault(); list(1); };
  form.onreset = () => setTimeout(() => list(1), 0);
  list(Number(query.get('p')));

  function list(pageNumber) {
    const filters = new URLSearchParams();
    for (const [k,v] of new FormData(form)) if (v) filters.set(k,v);
    const words = (filters.get('q') || '').trim().toLowerCase().split(/\s+/);
    const selected = records.filter(r =>
      (!filters.has('task') || r.task === filters.get('task')) &&
      (!filters.has('agent') || String(r.agent) === filters.get('agent')) &&
      (!filters.has('mode') || r.mode === filters.get('mode')) &&
      (!filters.has('scope') || r.main === (filters.get('scope') === 'main')) &&
      (!filters.has('effort') || r.effort === filters.get('effort')) &&
      (!filters.has('run') || String(r.run) === filters.get('run')) &&
      (!filters.has('status') || r.status === filters.get('status')) &&
      (!filters.has('trace') || r.trace) && words.every(word => r.search.includes(word)));
    const taskIds = [...new Set(selected.map(r=>r.task))];
    const last = taskIds.length;
    const requested = pageNumber ?? taskIds.indexOf(currentTask) + 1;
    const current = Number.isInteger(requested) && requested > 0 && requested <= last ? requested : 1;
    currentTask = taskIds[current-1];
    const runs = selected.filter(r=>r.task === currentTask);
    const order = filters.get('order');
    if (order) runs.sort((a,b)=>order==='asc' ? a.score-b.score : b.score-a.score);
    if (current > 1) filters.set('p', current);
    save(Object.fromEntries(['task','agent','mode','scope','effort','run','q','trace','status','order','p'].map(k => [k, filters.get(k)])));
    $('#library-count').textContent = l(selected.length + (selected.length===1?' report':' reports'),selected.length+' 份报告');
    showRows(runs, filters);
    showPages(current, last);
  }
  function showRows(runs, filters) {
    const task = runs[0]?.taskInfo;
    $('#library-task-bar').hidden = !task;
    $('#library-task-title').innerHTML = task ? '<span class="tid">'+task.id+'</span><a href="tasks.html?id='+task.id+'">'+
      nameOf(task)+' '+icon('external')+'</a>' : '';
    $('#library-task-count').textContent = l(runs.length+(runs.length===1?' report':' reports')+' on this task','本题 '+runs.length+' 份');
    let html = '';
    for (const r of runs) {
      const target = new URLSearchParams(filters);
      target.set('case', r.id);
      const logo = STUDY.agents[r.agent]?.logo;
      const mark = logo ? '<img loading="lazy" src="'+(zh?'../':'')+'assets/brands/'+logo+'" alt="">' :
        '<i aria-hidden="true">'+esc(r.name[0])+'</i>';
      html += '<a class="library-item" href="'+esc(url(target))+'"><b>'+mark+esc(r.name)+'</b>'+
        '<span>'+modes[r.mode]+'</span><span class="'+(r.main?'':'extra')+'">'+series(r)+flag(r)+'</span>'+
        '<small>'+(r.trace?l('Replay','精选回放'):'')+'</small><strong style="--score:'+r.score+'%" aria-label="'+
        l('Score ','得分 ')+fmt(r.score)+'">'+fmt(r.score)+'</strong>'+icon('next')+'</a>';
    }
    $('#library-results').innerHTML = html || '<p>'+l('No matching reports.','未找到匹配的报告。')+'</p>';
  }

  function showPages(current,last) {
    const pages = $('#library-pages');
    pages.replaceChildren();
    if (last < 2) return;
    for (const [delta,label] of [[-1,icon('left')],[0,current+' / '+last],[1,icon('next')]]) {
      if (!delta) { pages.append(label); continue; }
      const button = document.createElement('button');
      button.innerHTML = label;
      button.setAttribute('aria-label',delta<0?l('Previous task','上一题'):l('Next task','下一题'));
      button.title = button.getAttribute('aria-label');
      button.disabled = current+delta < 1 || current+delta > last;
      button.onclick = () => {
        list(current+delta);
        $('#library-results .library-item').focus({preventScroll:true});
        form.scrollIntoView();
      };
      pages.append(button);
    }
  }
  function readReport(r) {
    $('#library-index').hidden = $('#library-title').hidden = true;
    $('#library-reader').hidden = $('#library-back').hidden = false;
    const body = $('#library-body');
    const message = text => {
      body.setAttribute('aria-busy','false');
      body.textContent = text;
    };
    if (!r) {
      message(l('No report matches this link.','没有匹配此链接的报告。'));
      return;
    }
    const back = new URLSearchParams(query);
    back.delete('case');
    const origin = new URLSearchParams(query.get('fromEval') || '');
    const replay = new URLSearchParams({case:r.id});
    const backLink = $('#library-back');
    if (origin.get('case') === r.id) {
      backLink.href = 'evaluations.html?' + origin;
      backLink.lastChild.textContent = ' ' + l('Back to run','返回运行轨迹');
      replay.set('fromEval', origin.toString());
    } else {
      back.delete('fromEval');
      backLink.href = url(byScore ? new URLSearchParams({task:r.task}) : back);
    }
    const log = origin.get('case') === r.id ? origin : new URLSearchParams({case:r.id});
    log.set('tab','log');
    const task = 'tasks.html?id='+r.task;
    const score = task+'&agent='+r.agent+'&panel=scores&mode='+r.mode;
    document.title = r.task+' · '+r.name+' · '+document.title;
    $('#library-run').innerHTML =
      '<div class="library-meta"><span class="tid">'+r.task+'</span><b>'+esc(r.name)+'</b>'+
      '<span>'+modes[r.mode]+'</span><span>'+series(r)+'</span>'+flag(r)+'<code>'+r.id+'</code></div>'+
      '<h1><a href="'+task+'">'+nameOf(r.taskInfo)+'</a></h1>'+
      '<div class="library-actions"><span><strong>'+fmt(r.score)+'</strong> / 100</span>'+
      (r.main?'<a class="text-link" href="'+score+'">'+l('Score breakdown','逐项评分')+icon('right')+'</a>':'')+
      '<a class="text-link" href="evaluations.html?'+esc(log.toString())+'">'+l('Execution log','执行日志')+icon('right')+'</a>'+
      (r.trace?'<a class="text-link" href="traces.html?'+esc(replay.toString())+'">'+l('Replay','精选回放')+icon('right')+'</a>':'')+
      '<a class="text-link" id="library-download" hidden>'+icon('download')+l('Original Markdown','下载 Markdown 原文')+'</a></div>';
    const archive = document.createElement('details');
    archive.className = 'library-archive';
    archive.innerHTML = '<summary>'+l('Archive paths','归档路径')+icon('down')+'</summary>'+
      '<p>'+l('Scored original','评分原件')+'<code>'+esc(r.original)+'</code></p>'+
      (r.read === r.original ?
        '<p>'+l('The reading copy is the original.','阅读版即评分原件。')+'</p>' :
        '<p>'+l('Reading copy with adjusted links','已调整链接的阅读副本')+'<code>'+esc(r.read)+'</code></p>');
    const files = document.createElement('div');
    files.className = 'library-files';
    files.append(l('Report text only. Attachments: ','本站仅展示正文，附件见'), $('.library-source a').cloneNode(true), archive);
    $('#library-run').append(files);
    body.textContent = l('Loading report…','正在加载报告…');
    const script = document.createElement('script');
    script.src = (zh?'../':'')+'assets/library/'+r.id+'.js';
    script.onerror = () => message(l('The report could not be loaded.','报告加载失败。'));
    script.onload = () => {
      const report = script.report || (typeof REPORT_TEXT !== 'undefined' && REPORT_TEXT);
      if (!report || report.id !== r.id) return script.onerror();
      const download = $('#library-download');
      download.href = URL.createObjectURL(new Blob([report.original],{type:'text/markdown;charset=UTF-8'}));
      download.download = r.task+'-'+r.name+'-'+r.id+'.md';
      download.hidden = false;
      body.innerHTML = report.html;
      body.setAttribute('aria-busy','false');
      formatReport(body);
    };
    document.head.append(script);
  }
  function formatReport(body) {
    for (const table of all('table',body)) {
      const frame = document.createElement('div');
      frame.className = 'scroll-table';
      table.replaceWith(frame);
      frame.append(table);
      if (frame.scrollWidth > frame.clientWidth) frame.tabIndex = 0;
    }
    const toc = $('#library-toc');
    let headings = all('h1,h2,h3,h4,h5,h6',body);
    if (headings.length < 2) {
      headings = all(':scope > p, :scope > h1, :scope > h2, :scope > h3',body)
        .filter((p,i) => i%3===0 || p.tagName !== 'P');
    }
    if (!headings.length) return;
    headings.forEach((h,i) => {
      h.id = 'section-'+(i+1);
      const link = document.createElement('a');
      link.href = '#'+h.id;
      link.textContent = h.textContent.trim();
      if (h.tagName === 'P' && link.textContent.length > 72) {
        link.textContent = link.textContent.slice(0,70)+'…';
      }
      if (['H3','H4','H5','H6'].includes(h.tagName)) link.className = 'minor';
      link.onclick = () => { if (matchMedia('(max-width:850px)').matches) toc.open = false; };
      $('div',toc).append(link);
    });
    toc.hidden = false;
    toc.open = matchMedia('(min-width:851px)').matches;
    const target = document.getElementById(location.hash.slice(1));
    if (target && body.contains(target)) target.scrollIntoView();
  }
})();
