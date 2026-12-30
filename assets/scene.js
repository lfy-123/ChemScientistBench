// Decorative flow lines, distinct from the T03 molecular coordinates.
(() => {
 // The heat strips link to their selected cell; the row itself opens its representative task.
 document.querySelectorAll('.spectrum').forEach(strip=>{
   const anchor=strip.closest('a'),original=anchor.href;
   strip.addEventListener('pointerover',event=>{
     const url=new URL(original);
     if(event.target.dataset.task)url.searchParams.set('id',event.target.dataset.task);
     anchor.href=url.href;
   });
   strip.addEventListener('pointerleave',()=>{anchor.href=original});
   strip.addEventListener('click',event=>{
     if(event.target.dataset.task){
       const url=new URL(original);
       url.searchParams.set('id',event.target.dataset.task);
       anchor.href=url.href;
     }
   });
 });
 const node=document.querySelector('.currents'), ctx=node.getContext('2d');
 function paint(){
  const W=node.clientWidth,H=node.clientHeight,px=Math.min(2,devicePixelRatio);
  node.width=W*px;node.height=H*px;
  ctx.scale(px,px);
  const narrow=W<=820;
  const wave=(x,d,layer)=>{
    const q=narrow?x*.6+.3:x;
    const valley=Math.exp(-((q-.39)**2)/.014);
    const rise=Math.exp(-((q-.75+.095*Math.sin(d*4))**2)/.038);
    const tilt=Math.sin(4*q+.4+d*3.6);
    const v=.88+.21*d-.11*tilt-.15*valley*(1-d)-.45*rise*(1-.55*d)-.58*q**5+.125*Math.sin(q*8+d*4+layer*.8);
    return H*(narrow?.42+v*.57:v);
  };
  for(let layer=0;layer<4;layer++){
    for(let j=0;j<58;j++){
      const d=j/57;
      ctx.beginPath();
      for(let x=-3;x<W+5;x+=2.5)ctx.lineTo(x,wave(x/W,d,layer));
      const light=Math.pow(Math.max(0,Math.cos(6*d+layer*.55)),4);
      ctx.strokeStyle=['#298fb5','#35ddcd','#a3eaf4','#506ddc'][layer];
      ctx.lineWidth=.65;ctx.globalAlpha=(.08+.24*light)*(layer===2?.55:1);
      ctx.stroke();
    }
  }
  ctx.globalAlpha=1;
 }
 new ResizeObserver(paint).observe(node);paint();
})();
