// Each diagram reads one report node. Missing node types keep the reader's default chart.
(() => {
  'use strict';
  const array = (seq,fn) => seq.map(fn).join('');
  const sign = value => String(value).replace(/^-/,'−');
  const signed = (v,d) => (v>0?'+':'') + sign(v.toFixed(d));
  const text = (x,y,v,klass='',anchor='middle') =>
    `<text x="${x}" y="${y}" class="tf-${klass}" text-anchor="${anchor}">${v}</text>`;
  const line = (x,y,u,v,k='grid') =>
    `<line class="tf-${k}" x1="${x}" y1="${y}" x2="${u}" y2="${v}"/>`;
  const point = (x,y,k='a') => `<circle class="tf-${k}" cx="${x}" cy="${y}" r="4.6"/>`;
  const plot = (h,v) => `<svg viewBox="0 0 320 ${h}" aria-hidden="true">${v}</svg>`;

  window.traceFigure = (run,s,i,zh) => {
    if (!['T03','T08','T18'].includes(run.task))return '';
    const t=(en,cn)=>zh?cn:en;
    const pairs=s.series, keys=pairs.map(([k])=>k), raw=pairs.map(([,v])=>v);
    const vals=raw.map(Number), fmt=raw.map(sign), [x,y]=vals;
    const fig=(name,view,units=s.unit)=>
      `<figure class="tf-figure" aria-label="${name} · ${units} · ${pairs.map(p=>p.join(' ')).join('; ')}"><figcaption class="tf-cap"><strong>${name}</strong><span>${units}</span></figcaption>${view}</figure>`;
    const delta=Math.abs(y-x);
    const digits=Math.max(...raw.map(v=>(v.split('.')[1]||'').length));
    const numbers=(labels=keys)=>`<div class="tf-values">${array(labels,(k,j)=>`<div><span>${k}</span><b>${fmt[j]}</b></div>`)}</div>`;
    // Endpoint marks indicate discrete states. No reaction coordinate or fitted path is implied.
    function levels(name,labels=keys,metric='',units=s.unit){
      const rows=[x>y?36:82,x>y?82:36];
      return fig(name,plot(111,
        array(rows,(row,j)=>{
          const mid=j?257:63;
          return text(mid,row-11,fmt[j],'number')+
            line(mid-46,row,mid+46,row,j?'second':'first')+
            text(mid,105,labels[j],'axis');
        })+line(113,36,207,36,'dash')+line(118,82,202,82,'dash')+
        text(160,64,metric||'Δ '+signed(y-x,digits),'bold')
      ),units);
    }
    function columns(name,units=s.unit){
      const lower=Math.min(0,...vals),upper=Math.max(0,...vals),step=312/vals.length;
      const ry=v=>90-59*(v-lower)/(upper-lower||1);
      const baseline=ry(0);
      return fig(name,plot(126,
        line(5,baseline,315,baseline)+
        array(vals,(v,j)=>{
          const cx=4+(j+.5)*step,cy=ry(v),cl=j===vals.indexOf(Math.min(...vals))?'a':'b';
          return line(cx,baseline,cx,cy,cl+'-stick')+point(cx,cy,cl)
            +text(cx,v<0?cy+19:cy-11,fmt[j],'bold')+text(cx,123,keys[j],'axis');
        })
      ),units);
    }
    function contact(){
      const count=vals.length,max=Math.max(...vals);
      const name=t('Contact distances','接触距离');
      return fig(name,plot(6+count*33,array(vals,(v,j)=>{
        const start=67,end=start+152*v/max,cy=19+33*j;
        const el1=s.unit.startsWith('I')?'I':'C';
        const el2=s.unit.includes('Cl')?'Cl':el1;
        return text(3,cy+4,keys[j],'axis','start')+
          line(start+8,cy,end-8,cy,'dash')+
          text(start,cy+4,el1,'bold')+text(end,cy+4,el2,'bold')+
          text(315,cy+4,fmt[j],'number','end');
      })));
    }
    function yieldHistory(){
      const hours=[6,8,12].slice(-vals.length/2),last=hours.length-1;
      const gridX=h=>35+246*(h-hours[0])/(hours[last]-hours[0]);
      const gridY=v=>120-(v-45)*3.6;
      return fig(t('Yield by time','实验产率'),plot(150,
        array(hours,h=>line(gridX(h),20,gridX(h),124,'dash')+text(gridX(h),144,h+' h','axis'))+
        array(['C','E'],(key,q)=>array(hours,(h,j)=>{
          const v=vals[2*j+q],cx=gridX(h),cy=gridY(v);
          const dy=v>vals[2*j+1-q]?-10:18;
          return (j?line(gridX(hours[j-1]),gridY(vals[2*j+q-2]),cx,cy,q?'b-path':'a-path'):'')
            +point(cx,cy,q?'b':'a')+text(cx,cy+dy,key+' '+v,q?'blue':'bold');
        }))
      ),'%');
    }
    if(run.task==='T08'){
      if(s.unit.includes('Å'))return contact();
      if(s.unit.includes('%')&&keys[0].length>1)return yieldHistory();
      if(keys.length===5)return columns(s.unit.includes('%')?t('Observed yields','实验产率'):t('Catalyst series','催化剂对照'));
      if(x===y)return fig(t('Iodine charge','碘原子电荷'),numbers()+'<div class="tf-foot">Δq = 0</div>');
      if(keys[0]==='QTCl')return levels(t('Ion separation','离子分离'),keys,'≈ '+signed(y-x,1));
      return levels(t('Energy difference','能量差'),keys,keys[1]+'−'+keys[0]+'  '+signed(y-x,digits));
    }
    if(run.task==='T18'){
      if(s.unit.includes('Å'))return contact();
      if(keys.length===3)return columns(t('Relative energies','相对能量'));
      if(keys[0]==='[3,3]')return levels(t('Path comparison','路径对照'),keys,'|Δ| ≈ '+delta.toFixed(3));
      return levels(t('Energy comparison','能量对照'));
    }
    if(keys[0]==='Ketone'){
      const net=vals[2]-vals[0]-vals[1];
      return fig(t('Electronic energy balance','电子能收支'),
        `<div class="tf-ledger">${array([t('Alcohol','醇'),t('Ketone','酮'),'H₂'],(key,j)=>
          `<span>${key}</span><span>${j?'−':''}</span><b>${fmt[[2,0,1][j]]}</b>`)}</div>
        <div class="tf-total"><span>ΔE</span><b>${signed(net,6)} Eₕ</b></div>`, 'Eₕ');
    }
    if(keys[0]==='C=O'){
      const loc=v=>24+270*(4000-v)/3000;
      return fig(t('Diagnostic frequencies','特征振动'),plot(112,
        line(24,80,294,80)+array([4000,3000,2000,1000],v=>line(loc(v),80,loc(v),85)+text(loc(v),101,v,'axis'))+
        array(vals,(v,j)=>line(loc(v),44,loc(v),80,j?'first':'second')+text(loc(v),15,keys[j],'axis')+text(loc(v),34,fmt[j],'bold'))
      ));
    }
    if(keys[0]==='Major'){
      return fig(t('Observed ratio','实验比例'),numbers([t('Major','主要产物'),t('Minor','次要产物')])+
        `<div class="tf-band"><i style="width:${x}%"></i></div><div class="tf-foot">${t('Absolute configuration unassigned','实验未指定绝对构型')}</div>`,'%');
    }
    if(keys[0]==='Reactants')return levels(t('Endpoint enthalpy','反应焓'),[t('Reactants','反应物'),t('Alcohol','醇')]);
    if(keys[0]==='R')return levels(t('Free products','游离产物'),keys,'|Δ| ≈ '+delta.toFixed(digits));
    if(keys[0]==='S5c')return fig(t('Signed volumes','有向体积'),numbers()+`<div class="tf-foot">${t('All three signs are negative','三个结构均为负号')}</div>`);
    if(vals.length===12){
      const px=j=>35+24*j,py=v=>112-89*v/10000;
      return fig(t('Rigid rotation','刚性旋转扫描'),plot(141,
        array([0,5000,10000],v=>line(35,py(v),308,py(v),'dash')+text(29,py(v)+4,v?v/1000+'k':'0','axis','end'))+
        array(vals,(v,j)=>`<g><title>${keys[j]} · ${v} kJ/mol</title>${line(px(j),112,px(j),py(v),'b-stick')}${point(px(j),py(v),j===4?'peak':'a')}${(j%3===0||j===11)?text(px(j),134,keys[j],'axis'):''}</g>`)+
        text(px(4),17,keys[4]+' · '+raw[4],'burnt')
      ));
    }
    if(s.unit==='kcal/mol')return levels(i===1?t('Zero-point correction','零点能修正'):t('Thermal correction','热修正'));
    return '';
  };
})();
