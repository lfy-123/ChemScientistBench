'use strict';
(() => {
  const map = (items, fn) => items.map(fn).join('');
  const task = n => 'T' + String(n + 1).padStart(2, '0');
  const href = (r, mode, j = 0) => 'explore.html?agent=' + r.i + '&amp;mode=' + mode + '&amp;id=' + task(j);
  const meanLabel = mode => mode === 'gain' ? l('Mean gain', '平均增益') : l('Mean score', '平均分');
  const value = (n, mode) => fmt(n, mode === 'gain');

  function waffle(container, rows, mode) {
    const ticks = mode === 'gain' ? [-100,-75,-50,-25,0,25,50,75,100] : [0,25,50,75,100];
    const legend = map(ticks, v => '<i style="background:'+scoreColor(v,mode)+'"></i>');
    container.innerHTML = '<div class="bp-waffle bp-frame"><div class="bp-bar"><span>'+
      l('Tasks T01–T40', '题目 T01–T40')+'</span><div class="bp-legend">'+ticks[0]+
      '<span>'+legend+'</span>100</div></div><div class="bp-grid">'+map(rows, r => {
        const cells = map(r[mode].values, (v, j) => {
          const label = task(j)+' · '+value(v,mode);
          return '<a class="bp-tile" style="background:'+scoreColor(v,mode)+'" href="'+href(r,mode,j)+
            '" data-value="'+label+'" aria-label="'+esc(r.name)+' · '+label+'"></a>';
        });
        return '<div class="bp-cell"><div class="bp-name">'+esc(r.name)+'</div>'+
          '<div class="bp-tiles">'+cells+'</div><div class="bp-detail"><span>'+meanLabel(mode)+
          '</span><b>'+value(r[mode].mean,mode)+'</b></div></div>';
      })+'</div></div>';
    container.querySelectorAll('.bp-cell').forEach(cell => {
      const detail = cell.querySelector('.bp-detail');
      const original = detail.innerHTML;
      const update = e => {
        const key = e.target.dataset.value;
        if (!key) return;
        const [taskId,score] = key.split(' · ');
        detail.firstElementChild.textContent = taskId;
        detail.lastElementChild.textContent = score;
      };
      cell.onpointerover = cell.onfocusin = update;
      cell.onpointerleave = cell.onfocusout = () => {detail.innerHTML = original};
    });
  }

  window.renderBenchWaffle = function(container,rows,mode) {
    const data = rows.filter(r=>r[mode] && r[mode].values.length);
    if(!data.length){
      container.innerHTML='<div class="bp-frame bp-empty">'+l('No matching models','没有匹配的模型')+'</div>';
    } else waffle(container,data,mode);
  };
})();
