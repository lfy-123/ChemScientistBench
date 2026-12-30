(() => {
  'use strict';

  function element(parent, tag, cls, text) {
    const el = document.createElement(tag);
    if (cls) el.className = cls;
    if (text !== undefined) el.textContent = text;
    parent.append(el);
    return el;
  }

  function renderRunIndex(container, {query = '', agent = ''} = {}) {
    const {runs, routes, questions, chapters, icons} = TRACE_DATA;
    const cn = document.documentElement.lang.startsWith('zh');
    const t = (en, zh) => cn ? zh : en;
    const mode = r => r.mode === 'mg' ? t('Guided', '方法引导') : t('Autonomous', '自主科研');
    const detail = r => r.name === 'Nex-N2.6' ? studyLabel(r) : r.effort;
    const selected = agent !== '' && agent != null;
    const name = selected ? STUDY.agents[Number(agent)]?.name : null;
    const terms = String(query ?? '').toLowerCase().trim().split(/\s+/).filter(Boolean);
    const rows = runs.filter(r => {
      if (selected && r.name !== name) return false;
      if (!terms.length) return true;
      const task = STUDY.tasks.find(item => item.id === r.task);
      const fields = [r.name, r.task, detail(r), r.mode, mode(r), task?.title, task?.zh,
        ...questions[r.id], ...routes[r.id].steps.flat(), ...chapters[r.id].flatMap(s => s.title)];
      const index = fields.join(' ').toLowerCase();
      return terms.every(word => index.includes(word));
    });
    container.replaceChildren();
    if (!rows.length) {
      element(container, 'p', 'ri-empty', t('No matching runs.', '没有匹配的运行轨迹。')).role = 'status';
      return rows;
    }

    const table = element(container, 'table', 'ri-table');
    table.setAttribute('aria-label', t('Research traces', '运行轨迹'));
    const header = table.createTHead().insertRow();
    const cols = [
      ['task', 'Task', '题号'], ['question', 'Research question', '研究问题'],
      ['agent', 'Agent', '智能体'], ['mode', 'Mode', '模式'],
      ['path', 'Trajectory', '完整路径'], ['score', 'Score', '得分'], ['play', 'Play', '播放']
    ];
    for (const [col, en, zh] of cols) {
      element(header, 'th', 'ri-' + col, t(en, zh)).scope = 'col';
    }
    const body = table.createTBody();
    for (const r of rows) {
      const tr = body.insertRow();
      const base = 'traces.html?case=' + r.id + '&part=';
      const route = routes[r.id];
      const question = questions[r.id][+cn];
      const cell = col => element(tr, 'td', 'ri-' + col);
      cell('task').textContent = r.task;
      const heading = element(tr, 'th', 'ri-question');
      heading.scope = 'row';
      element(heading, 'a', '', question).href = base + '1';
      const model = cell('agent');
      model.textContent = r.name;
      const config = detail(r);
      if (config) element(model, 'small', '', ' (' + config + ')');
      cell('mode').textContent = mode(r);
      const line = element(cell('path'), 'div', 'ri-track');
      route.steps.forEach((step, i) => {
        const turn = route.turn === i + 1;
        const link = element(line, 'a', turn ? 'ri-turn' : '');
        link.href = base + (i + 1);
        const label = String(i + 1).padStart(2, '0') + ' · ' + step[+cn];
        link.setAttribute('aria-label', (turn ? t('Turning point: ', '关键转折：') : '') + label);
        element(link, 'span', 'ri-tip', label).setAttribute('aria-hidden', 'true');
      });
      cell('score').textContent = r.score.toFixed(2);
      const play = element(cell('play'), 'a', '');
      play.href = base + '1&play=1';
      play.title = t('Play full trace', '播放完整轨迹');
      play.setAttribute('aria-label', play.title + ' · ' + r.task + ' · ' + r.name + ' · ' + mode(r) + ' ' + config);
      play.innerHTML = icons.play;
    }
    return rows;
  }
  window.renderRunIndex = renderRunIndex;
})();
