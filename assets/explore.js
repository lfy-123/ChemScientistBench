'use strict';
(() => {
  const root = $('#explorer'), grid = $('#score-map'), scroller = $('.map-scroll');
  const theme = $('#map-theme'), order = $('#map-order'), jump = $('#map-jump');
  const tip = $('#map-tip');
  const tasks = STUDY.tasks.filter(t => /^T\d\d$/.test(t.id));
  const themes = [...new Set(tasks.map(t => t.theme[0]))];
  const agents = STUDY.agents.map((a, i) => ({...a, i}));
  let mode = ['mg', 'gain'].includes(params.get('mode')) ? params.get('mode') : 'ar';
  let taskId = params.get('id') || 'T03', agentId = Number(params.get('agent'));
  let rows, cols, active;
  const mean = values => values.reduce((sum, x) => sum + x, 0) / values.length;
  const format = value => fmt(value, mode === 'gain').replace('-', '−');
  const valueAt = (a, t) => a[mode].values[t.i];

  for (const [i, name] of themes.entries()) {
    const t = tasks.find(t => t.theme[0] === name);
    theme.add(new Option(t.theme[+zh], String(i + 1)));
  }
  const filter = params.get('theme');
  if (themes.includes(filter)) theme.selectedIndex = themes.indexOf(filter) + 1;
  else if (Number(filter) > 0 && theme.options[filter]) theme.value = filter;
  if (['low', 'high'].includes(params.get('order'))) order.value = params.get('order');

  const shade = value => scoreColor(value, mode);

  function render() {
    const gain = mode === 'gain';
    rows = agents.filter(a => a[mode]);
    cols = tasks.map((t, i) => ({...t, i, themeId: themes.indexOf(t.theme[0]) + 1,
                                 mean: mean(rows.map(a => a[mode].values[i]))}))
                .filter(t => !theme.value || t.themeId === theme.selectedIndex);
    const sorted = [...cols].sort((a, b) => a.mean - b.mean);
    if (order.value === 'low') cols = sorted;
    if (order.value === 'high') cols = [...sorted].reverse();
    jump.replaceChildren(...cols.map(t => new Option(t.id, t.id)));
    root.classList.toggle('map-gain', gain);
    all('[data-mode]', root).forEach(b => b.setAttribute('aria-pressed', mode === b.dataset.mode));
    $('#map-count').textContent = rows.length + l(' agents × ', ' 个智能体 × ') + cols.length + l(' tasks', ' 道题');
    $('#map-order [value="low"]').textContent = gain ? l('Lowest gain first', '平均增益从低到高') : l('Lowest mean first', '均分从低到高');
    $('#map-order [value="high"]').textContent = gain ? l('Highest gain first', '平均增益从高到低') : l('Highest mean first', '均分从高到低');
    function shortcut(button, t, text) {
      button.innerHTML = text + ' <b>' + t.id + ' · ' + format(t.mean) + '</b>';
      button.onclick = () => select(agentId, t.id);
    }
    shortcut($('#map-low'), sorted[0], gain ? l('Lowest mean gain', '最低平均增益') : l('Lowest mean', '最低均分'));
    shortcut($('#map-high'), sorted.at(-1), gain ? l('Highest mean gain', '最高平均增益') : l('Highest mean', '最高均分'));
    const legend = $('#map-scale');
    legend.style.setProperty('--ramp', 'linear-gradient(to right,' + (gain ? gainStops : scoreStops).join(',') + ')');
    legend.innerHTML = (gain ? l('Guided − autonomous', '方法引导 − 自主科研') : l('Score', '得分')) +
      '<span>' + (gain ? '−100' : '0') + '</span><i></i><span>' + (gain ? '+100' : '100') + '</span>';

    // Keep the study's autonomous ranking stable across modes.
    const grouped = order.value === 'id' && !theme.value;
    const labels = zh ? ['立体选择性','催化与成键','竞争路径','自由基与氧化还原','电子结构','结构与性质','激发态与转移','响应光谱'] :
      ['Stereochemistry','Catalysis','Pathways','Radicals & redox','Electronic','Properties','Excited states','Spectroscopy'];
    const band = grouped ? '<tr class="map-bands"><th>' + l('Theme', '主题') + '</th>' +
      labels.map((name, i) => '<th colspan="' + cols.filter(t => t.themeId === i + 1).length + '">' + name + '</th>').join('') + '<th></th></tr>' : '';
    const split = (t, j) => grouped && j && t.themeId !== cols[j-1].themeId ? ' class="map-break"' : '';
    const head = '<thead>' + band + '<tr><th scope="col">' + l('Agent', '智能体') + '</th>' +
      cols.map((t, j) => '<th scope="col"' + split(t, j) + '>' + t.id + '</th>').join('') +
      '<th scope="col">' + l('Mean', '平均') + '</th></tr></thead>';
    const body = rows.map(a => {
      const setting = rankSetting(a, mode);
      const label = esc(a.name) + (setting ? '<br><small>' + esc(setting) + '</small>' : '');
      const cells = cols.map((t, j) => {
        const value = valueAt(a, t);
        const aria = esc(rankName(a, mode)) + ', ' + t.id + ', ' + nameOf(t) + ', ' + format(value);
        const ink = value > 68 || value < -62 ? '#fff' : '#0b1b20';
        return '<td role="gridcell" tabindex="-1" aria-selected="false"' + split(t, j) +
          ' data-agent="' + a.i + '" data-task="' + t.id + '" aria-label="' + aria +
          '" style="--fill:' + shade(value) + ';color:' + ink + '"><span>' + format(value) + '</span></td>';
      });
      return '<tr><th scope="row">' + label + '</th>' + cells.join('') + '<td>' +
        format(mean(cols.map(t => valueAt(a, t)))) + '</td></tr>';
    });
    grid.style.setProperty('--nt', cols.length);
    grid.classList.toggle('map-zoom', !!theme.value);
    grid.innerHTML = head + '<tbody>' + body.join('') + '</tbody>';
    active = null;
    select(agentId, taskId);
  }

  function inspect(a, t) {
    const gain = mode === 'gain', value = valueAt(a, t);
    $('#map-agent').textContent = rankName(a, mode);
    $('#map-value').innerHTML = format(value) + '<small>' + (gain ? l(' pts', ' 分') : ' / 100') + '</small>';
    $('#map-value').classList.toggle('negative', value < 0);
    $('#map-topic').textContent = t.id + '  ·  ' + t.theme[+zh];
    $('#map-title').textContent = zh ? t.zh : t.title;
    const metric = gain ? l('Mean gain','平均增益') : l('Task mean','本题均分');
    const pair = gain ? l('Autonomous ', '自主科研 ') + fmt(a.ar.values[t.i]) +
      ' → ' + l('Guided ', '方法引导 ') + fmt(a.mg.values[t.i]) + ' · ' : '';
    $('#map-mean').textContent = pair + metric + ' ' + format(t.mean);
    const link = (url, text) => '<a class="text-link" href="' + esc(url) + '">' + text + icon('right') + '</a>';
    const scores = m => 'tasks.html?id=' + t.id + '&panel=scores&mode=' + m + '&agent=' + a.i;
    const caseId = !gain && PAPER_RUNS[a.name][mode][Number(t.id.slice(1))-1];
    $('#map-links').innerHTML = gain
      ? link(scores('ar'), l('Autonomous score', '自主科研评分')) + link(scores('mg'), l('Guided score', '方法引导评分'))
      : link(scores(mode), l('Score breakdown', '评分明细')) +
        link('reports.html?case=' + caseId, l('Original report','原报告')) +
        link('evaluations.html?case=' + caseId, l('Run details', '运行轨迹')) +
        (NATIVE_RUNS.has(caseId) ? link('traces.html?case=' + caseId, l('Replay', '精选回放')) : '');
  }

  function showTip(cell) {
    const a = agents[cell.dataset.agent], t = cols[cell.cellIndex - 1];
    tip.textContent = rankName(a, mode) + ' · ' + t.id + '   ' + format(valueAt(a, t));
    tip.hidden = false;
    const box = cell.getBoundingClientRect(), y = box.top - tip.offsetHeight - 6;
    tip.style.top = (y > 0 ? y : box.bottom + 6) + 'px';
    tip.style.left = Math.max(4, Math.min(innerWidth - tip.offsetWidth - 4,
                          box.left + (box.width - tip.offsetWidth) / 2)) + 'px';
  }

  function revealCell() {
    const first = active.parentNode.cells[0].getBoundingClientRect();
    const end = scroller.getBoundingClientRect().right;
    const box = active.getBoundingClientRect();
    if (box.left < first.right || box.right > end) {
      scroller.scrollLeft += (box.left + box.right - first.right - end) / 2;
    }
    root.classList.toggle('map-overflow', scroller.scrollWidth > scroller.clientWidth);
  }

  function select(i, id, focus = false) {
    const a = rows.find(a => a.i === i) || rows[0];
    const t = cols.find(t => t.id === id) || cols[0];
    agentId = a.i;
    taskId = jump.value = t.id;
    if (active) {
      active.tabIndex = -1;
      active.setAttribute('aria-selected', false);
      active.parentNode.classList.remove('selected-agent');
      grid.tHead.rows[grid.tHead.rows.length-1].cells[active.cellIndex].classList.remove('selected-task');
    }
    active = grid.tBodies[0].rows[rows.indexOf(a)].cells[cols.indexOf(t) + 1];
    active.tabIndex = 0;
    active.setAttribute('aria-selected', true);
    active.parentNode.classList.add('selected-agent');
    grid.tHead.rows[grid.tHead.rows.length-1].cells[active.cellIndex].classList.add('selected-task');
    inspect(a, t);
    tip.hidden = true;
    revealCell();
    if (focus) {
      active.focus({preventScroll:true});
      const box = active.getBoundingClientRect();
      if (box.top < 0 || box.bottom > innerHeight) active.scrollIntoView({block:'nearest', inline:'nearest'});
      showTip(active);
    }
    save({id:taskId, agent:agentId, mode, theme:theme.value, order:order.value === 'id' ? null : order.value});
  }

  grid.onkeydown = e => {
    const x = cols.findIndex(t => t.id === taskId), y = rows.findIndex(a => a.i === agentId);
    const coords = {
      ArrowUp: [y-1, x], ArrowDown: [y+1, x], ArrowLeft: [y, x-1], ArrowRight: [y, x+1],
      Home: [e.ctrlKey ? 0 : y, 0], End: [e.ctrlKey ? rows.length-1 : y, cols.length-1]
    }[e.key];
    if (!coords) return;
    e.preventDefault();
    const [row, col] = coords;
    if (rows[row] && cols[col]) select(rows[row].i, cols[col].id, true);
  };
  grid.onclick = e => {
    const cell = e.target.closest('[data-task]');
    if (cell) select(+cell.dataset.agent, cell.dataset.task, true);
  };
  grid.onpointerover = e => {
    const cell = e.target.closest('[data-task]');
    if (cell && e.pointerType !== 'touch') showTip(cell);
    else tip.hidden = true;
  };
  const dismiss = () => { tip.hidden = true };
  grid.onpointerleave = dismiss;
  grid.onfocusout = dismiss;
  window.addEventListener('scroll', dismiss, true);
  document.addEventListener('keydown', e => { if (e.key === 'Escape') dismiss() });
  window.addEventListener('resize', () => { dismiss(); revealCell() });
  all('[data-mode]', root).forEach(b => b.onclick = () => {
    mode = b.dataset.mode;
    render();
  });
  theme.onchange = order.onchange = render;
  jump.onchange = () => select(agentId, jump.value);
  render();
})();
