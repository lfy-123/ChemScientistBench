'use strict';
(() => {
 const sourceLink=(line,text)=>'<button class="sc-ref" data-line="'+line+'">'+esc(text||'L'+line)+icon('up')+'</button>';
 const indexFor=(key,items)=>Math.max(0,Math.min(items.length-1,(Number(params.get(key))||1)-1))|0;
 const sourceTitle=l('Original report','报告原文');
 function chart(node,tables,standalone=true){
   const label=l('Reported metric','报告指标');
   node.innerHTML='<div class="sc-tools"><h3>'+l('Numerical results','计算结果')+'</h3><select aria-label="'+label+'"></select></div><div class="sc-series"></div>';
   const select=$('select',node), area=$('.sc-series',node);
   tables.forEach((t,i)=>select.add(new Option((i+1)+' · '+t.metric,i)));
   const show=i=>{
     const t=tables[i],values=t.rows.map(row=>row.value);
     const lo=Math.min(0,...values),hi=Math.max(0,...values);
     const scale=value=>100*(value-lo)/(hi-lo||1),zero=scale(0);
     select.value=i;
     area.innerHTML='<div class="sc-axis"><b>'+esc(t.metric)+'</b>'+sourceLink(t.line)+'</div>'+
       (t.title?'<p class="sc-sub">'+esc(t.title)+'</p>':'')+
       '<div class="sc-bars" style="--zero:'+zero+'%">'+t.rows.map(r=>{
         const x=scale(r.value);
         return '<button data-line="'+r.line+'" title="'+l('Report line ','原文行号 ')+r.line+'"><span>'+esc(r.label)+'</span><span class="sc-track"><i class="'+(r.value<0?'negative':'positive')+'" style="left:'+Math.min(x,zero)+'%;width:'+Math.abs(x-zero)+'%"></i></span><b>'+esc(r.raw)+'</b></button>';
       }).join('')+'</div><div class="sc-legend">'+
       (t.unit?l('Unit: ','单位：')+esc(t.unit):l('Original scale · No unit inferred','原表数值 · 未推断单位'))+
       (t.unitLine?' '+sourceLink(t.unitLine):'')+' · '+t.rows.length+l(' values',' 个数值')+'</div>';
   };
   select.onchange=()=>{show(select.selectedIndex);if(standalone)save({plot:select.selectedIndex+1})};
   show(standalone?indexFor('plot',tables):0);
 }
 function molecule(node,frames,standalone=true){
   const title=l('Reset orientation','恢复视角');
   node.innerHTML='<div class="sc-tools"><h3>'+l('Molecular geometry','分子构型')+'</h3><select aria-label="'+l('Coordinate file','坐标文件')+'"></select><button class="sc-reset" title="'+title+'" aria-label="'+title+'">'+icon('rotate')+'</button></div><div class="sc-viewer"></div><div class="sc-legend"></div>';
   const select=$('select',node);
   frames.forEach((f,i)=>select.add(new Option((i+1)+' · '+f.name,i)));
   const model=mountEvalMolecule($('.sc-viewer',node),frames);
   function show(index){
     const f=frames[index];
     select.value=index;
     model.show(index);
     $('.sc-legend',node).textContent=f.ref+' · '+f.atoms.length+l(' atoms · Bonds estimated by distance',' 个原子 · 连线按原子间距估算');
   }
   $('.sc-reset',node).onclick=()=>model.reset();
   select.onchange=()=>{show(select.selectedIndex);if(standalone)save({structure:select.selectedIndex+1})};
   show(standalone?indexFor('structure',frames):0);
   window.addEventListener('pagehide',e=>{if(!e.persisted)model.dispose()});
 }
 function passages(node,extracts,baseline){
   const titles={method:l('Methods','计算方法'),result:l('Reported findings','报告结果'),limit:l('Caveats','局限与验证')};
   node.innerHTML=Object.entries(titles).filter(([k])=>extracts[k].length).map(([k,title],i)=>{
     const lines=extracts[k];
     const quote=({line,text})=>'<div><p lang="en">'+esc(text).replace(/\*\*([^*]+)\*\*/g,'<b>$1</b>').replace(/`([^`]+)`/g,'<code>$1</code>')+'</p>'+sourceLink(line)+'</div>';
     return '<section class="sc-passage"><h3><span>0'+(i+1)+'</span>'+title+'</h3>'+quote(lines[0])+
       (lines.length>1?'<details><summary>'+l('More excerpts','更多摘录')+' ('+(lines.length-1)+')'+icon('down')+'</summary>'+lines.slice(1).map(quote).join('')+'</details>':'')+'</section>';
   }).join('');
   if(!node.children.length)node.innerHTML='<p>'+sourceLink(baseline,sourceTitle)+'</p>';
 }
 function stages(node,items){
   const plot=$('.sc-plot select',node), structure=$('.sc-molecule select',node);
   const route=document.createElement('div');
   route.className='sc-stages';
   route.innerHTML='<div>'+items.map((s,i)=>'<button><b>0'+(i+1)+'</b>'+esc(s.title[+zh])+icon('right')+'</button>').join('')+'</div><p></p>';
   node.prepend(route);
   const buttons=all('button',route);
   function sync(initial=false){
     const current=items.find(item=>item.plot===plot.selectedIndex+1);
     buttons.forEach((b,i)=>b.setAttribute('aria-pressed',items[i]===current));
     $('.sc-pair',node).classList.toggle('sc-wide',current?.structure===null);
     $('p',route).innerHTML=current?esc(current.text[+zh])+' '+current.lines.map(n=>sourceLink(n)).join(' '):'';
     if(current?.structure&&(!initial||!params.has('structure'))){
       structure.selectedIndex=current.structure-1;
       structure.dispatchEvent(new Event('change'));
     }
   }
   plot.addEventListener('change',()=>sync());
   buttons.forEach((b,i)=>b.onclick=()=>{
     plot.selectedIndex=items[i].plot-1;
     plot.dispatchEvent(new Event('change'));
   });
   sync(true);
 }
 function workflow(node,steps,standalone=true){
   const arrow=(name,label)=>'<button title="'+label+'" aria-label="'+label+'">'+icon(name)+'</button>';
   node.innerHTML='<div class="sc-tools"><h3>'+l('Investigation path','研究路径')+'</h3><span></span>'+
     arrow('left',l('Previous step','上一步'))+arrow('next',l('Next step','下一步'))+
     '</div><div class="sc-steps"></div><div class="sc-work"></div>';
   const [prev,next]=all('.sc-tools button',node);
   const bar=$('.sc-steps',node), prose=$('.sc-work',node);
   const show=i=>{
     const item=steps[i];
     all('button',bar).forEach((b,j)=>b.setAttribute('aria-pressed',j===i));
     $('.sc-tools span',node).textContent=(i+1)+' / '+steps.length;
     prev.disabled=i===0;next.disabled=i===steps.length-1;
     prev.onclick=()=>bar.children[i-1].click();next.onclick=()=>bar.children[i+1].click();
     const active=bar.children[i];
     bar.scrollLeft=active.offsetLeft+(active.offsetWidth-bar.clientWidth)/2;
     const field=(label,v)=>v?'<section><h4>'+label+'</h4><p lang="en">'+esc(v)+'</p></section>':'';
     const measurements=item.measurements.map(q=>'<div class="sc-measure"><small>'+esc(q.eid)+'</small><span>'+esc(q.name)+'</span><b>'+esc(q.value)+' '+esc(q.unit)+'</b><small>'+esc(q.conditions)+'</small></div>');
     prose.innerHTML=(measurements.length?'<div class="sc-readings">'+measurements.slice(0,3).join('')+'</div>':'')+
       field(l('Purpose','计算目的'),item.purpose)+field(l('Method','计算方法'),item.method)+
       field(l('Outcome','计算结果'),item.outcome)+field(l('Next decision','下一步决定'),item.next_decision)+
       (measurements.length>3?'<details><summary>'+l('More values','更多关联数值')+' · '+(measurements.length-3)+icon('down')+'</summary>'+
       '<div class="sc-readings">'+measurements.slice(3).join('')+'</div></details>':'')+
       '<small>results.json · '+esc(item.key)+' · '+l('Report order','按报告条目排列')+'</small>';
   };
   steps.forEach((s,i)=>{
     const b=document.createElement('button');b.title=s.key+' · '+s.purpose;
     b.innerHTML='<b>'+esc(s.key)+'</b><span lang="en">'+esc(s.purpose)+'</span>';
     b.onclick=()=>{show(i);if(standalone)save({investigation:i+1})};
     bar.append(b);
   });
   show(standalone?indexFor('investigation',steps):0);
 }
 window.renderScienceComparison=(root,science,locate)=>{
   const append=cls=>{
     const node=document.createElement('section');node.className=cls;root.append(node);
     return node;
   };
   if(science.frames.length)molecule(append('sc-molecule'),science.frames,false);
   if(science.tables.length)chart(append('sc-plot'),science.tables,false);
   passages(append('sc-notes'),science.extracts,1);
   if(science.steps.length)workflow(append('sc-flow'),science.steps,false);
   root.onclick=e=>{
     const b=e.target.closest('[data-line]');
     if(b)locate(Number(b.dataset.line));
   };
 };
 window.renderScience=(root,record,report,locate)=>{
   const {frames,tables,extracts}=report.science;
   const science=$('#science-results',root),tabs=$('#research-tabs',root);
   const names={science:l('Science','科学计算'),log:l('Execution log','执行日志'),scores:l('Scores','评分'),source:sourceTitle};
   const views={science,log:$('#eval-events',root),scores:$('#research-scores',root),source:$('#research-source',root)};
   tabs.innerHTML=Object.entries(names).map(([key,title])=>'<button data-research="'+key+'">'+title+'</button>').join('');
   function choose(k,saveView=true){
     Object.entries(views).forEach(([name,view])=>view.hidden=k!==name);
     all('button',tabs).forEach(b=>b.setAttribute('aria-pressed',b.dataset.research===k));
     if(saveView)save({tab:k});
   }
   all('button',tabs).forEach(b=>b.onclick=()=>choose(b.dataset.research));
   science.innerHTML='<div class="sc-pair"></div><div class="sc-notes"></div>';
   const pair=$('.sc-pair',science),notes=$('.sc-notes',science);
   if(frames.length){
     const mol=document.createElement('section');mol.className='sc-molecule';pair.append(mol);molecule(mol,frames);
   }
   if(tables.length){
     const plot=document.createElement('section');plot.className='sc-plot';pair.append(plot);chart(plot,tables);
   }
   passages(notes,extracts,1);
   if(frames.length&&!tables.length)pair.append(notes);
   if(!pair.children.length)pair.hidden=true;
   if(report.science.stages)stages(science,report.science.stages);
   if(report.science.steps.length){
     const trail=document.createElement('div');trail.className='sc-flow';pair.after(trail);
     workflow(trail,report.science.steps);
   }
   const route=report.science.route;
   if(route){
     const path=document.createElement('section');path.className='sc-route';
     path.innerHTML='<h3>'+esc(route.insight[+zh])+'</h3><div>'+route.steps.map((s,i)=>
       '<a href="traces.html?case='+record.id+'&part='+(i+1)+'"><b>'+String(i+1).padStart(2,'0')+'</b>'+esc(s[+zh])+icon('right')+'</a>').join('')+'</div>';
     science.prepend(path);
   }
   const back=document.createElement('button');
   back.className='sc-return';back.hidden=true;
   back.innerHTML=icon('left')+l('Back to science','返回科学计算');
   $('.er-reader',views.source).prepend(back);
   science.onclick=e=>{
     const source=e.target.closest('[data-line]');
     if(!source)return;
     choose('source');
     back.hidden=false;
     back.onclick=()=>{
       choose('science');
       source.focus({preventScroll:true});
       source.scrollIntoView({block:'center',inline:'nearest'});
     };
     locate(Number(source.dataset.line));
     back.focus({preventScroll:true});
   };
   const requested=params.get('tab');
   choose(Object.hasOwn(views,requested)?requested:params.has('call')?'log':params.has('section')?'source':'science',false);
   const line=Number(params.get('line'));
   if(requested==='source'&&Number.isInteger(line)&&line>0)locate(line);
 };
})();
