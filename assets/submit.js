(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const zh = document.documentElement.lang.startsWith('zh');
  const t = (en, cn) => zh ? cn : en;
  const expected = ['gpt-6.1-sol','deepseek-v4.1-flash','qwen4-max'];
  const fmt = n => n.toFixed(2);
  const sum = xs => xs.reduce((a,b)=>a+b,0);
  const mean = xs => sum(xs)/xs.length;
  const near = (x,y) => Number.isFinite(x) && Math.abs(x-y)<1e-6;
  const same = (a,b) => JSON.stringify(a)===JSON.stringify(b);
  const assert = (pass,msg) => {if(!pass) throw new Error(msg)};
  const plain = s => typeof s==='string' && /^[\p{L}\p{N} .+_()/-]{1,90}$/u.test(s) && s.trim();
  function check(d) {
    assert(d?.schema==='chemscientistbench.submission.v1' && Array.isArray(d.tasks),
      t('Choose the results.json exported by the submission toolkit.','请选择整理工具导出的 results.json。'));
    assert(d.tasks.length===40, t('Found '+d.tasks.length+' tasks. All 40 are required.','检测到 '+d.tasks.length+' 道题，需要完整的 40 题。'));
    assert(d.profile==='leaderboard-v1',t('Re-export with the latest script to create the small leaderboard ZIP.','请用最新脚本重新导出排行榜专用的小型 ZIP。'));
    assert(d.status==='ready_for_review' && d.scores_only===false && Array.isArray(d.issues) && !d.issues.length,
      t('Export the full package with --strict. Drafts are not eligible.','草稿不能送审，请使用 --strict 重新导出完整包。'));
    assert(same(d.judges,expected) && d.rounds_per_judge===3,t('Use the official three judges, three rounds each.','需要指定的三个裁判各评分三轮。'));
    const parts=Object.hasOwn(d,'upload_parts')?d.upload_parts:1;
    assert(Number.isInteger(parts)&&parts>=0&&parts<=4,t('Invalid attachment count. Re-export the package.','附件数量无效，请重新导出。'));
    const cfg=d.tasks[0].config, ids=new Set(), means=[], deviations=[];
    const mode={autonomous_research:'AR',method_guided:'MG'}[cfg.mode];
    assert(['AR','MG'].includes(mode) && plain(cfg.model) && plain(cfg.framework) && (!cfg.effort || plain(cfg.effort)),t('Invalid model or harness settings.','模型或运行框架信息不完整。'));
    for(const r of d.tasks) {
      const spec=Object.hasOwn(SUBMISSION_SPEC,r.task) && SUBMISSION_SPEC[r.task];
      assert(spec && !ids.has(r.task),t('Missing, duplicate or unknown task.','题号缺失、重复或不在主实验中。'));
      ids.add(r.task);
      const fail=(en,cn)=>r.task+': '+t(en,cn);
      assert(r.paper_id===spec.paper && r.task_type===cfg.mode && same(r.config,cfg) &&
        r.task_package_content_sha256===spec.hashes[cfg.mode] && r.current_package,
        fail('Task release or configuration mismatch.','任务版本或实验配置不一致。'));
      assert(['completed','budget_exhausted'].includes(r.status) && !r.issues?.length &&
        [2,4].includes(r.evidence?.files) && /^[a-f0-9]{64}$/.test(r.evidence.sha256) && r.evidence.calls===r.usage.calls && r.evidence.jobs===r.usage.jobs &&
        /^[a-f0-9]{64}$/.test(r.submission_sha256), fail('Incomplete evidence.','运行状态或证据不完整。'));
      const values=r.panel?.values, keys=Object.keys(spec.maxima);
      const bad=fail('Check all nine rounds and criterion totals.','请检查九轮评分和分项加总。');
      assert(r.panel?.count===9 && Array.isArray(values) && values.length===9 && Array.isArray(r.panel.judge_means) && r.panel.judge_means.length===3 && Object.keys(r.criteria).length===keys.length,bad);
      let totals=Array(9).fill(0);
      for(const k of keys){
        const v=r.criteria[k]?.values;
        assert(r.maxima[k]===spec.maxima[k] && Array.isArray(v) && v.length===9 &&
          v.every(x=>Number.isFinite(x)&&x>=0&&x<=spec.maxima[k]) && near(r.criteria[k].score,mean(v)),bad);
        totals=totals.map((n,i)=>n+v[i]);
      }
      assert(totals.every((n,i)=>near(values[i],n)),bad);
      const js=[0,3,6].map(i=>mean(values.slice(i,i+3))), score=mean(js);
      const sd=Math.sqrt(sum(js.map(x=>(x-score)**2))/2);
      assert(js.every((v,i)=>near(r.panel.judge_means[i],v)) && near(r.panel.score,score) && near(r.panel.judge_sd,sd),bad);
      means.push(score); deviations.push(sd);
    }
    assert(near(d.score,mean(means))&&near(d.mean_judge_sd,mean(deviations)),t('Overall score mismatch.','总成绩与逐题复算结果不符。'));
    const harness=({claude:'Claude Code',codex:'Codex CLI',antigravity:'Antigravity CLI'})[cfg.framework];
    const scores=d.tasks.slice().sort((a,b)=>a.task.localeCompare(b.task)).map(({task,panel})=>
      '|'+task+'|'+[panel.score,panel.judge_sd,...panel.judge_means].map(fmt).join('|')+'|').join('\n');
    return {parts,model:cfg.model,mode,harness:typeof harness==='string'?harness:cfg.framework,effort:cfg.effort||'N/A',score:fmt(mean(means)),sd:fmt(mean(deviations)),scores};
  }
  let info=null, request=0;
  const form=$('application'),zone=$('result-drop'),status=$('file-status'),details=$('file-details');
  const hint=$('upload-hint'), defaultHint=hint.textContent;
  const hf=$('hf-url'),viaLink=$('via-link'),viaFile=$('via-file');
  let useLink=false;
  function delivery(linked){
    useLink=linked||info?.parts===0;
    viaFile.disabled=info?.parts===0;
    viaFile.setAttribute('aria-pressed',String(!useLink));
    viaLink.setAttribute('aria-pressed',String(useLink));
    $('hf-field').hidden=hf.disabled=!useLink;
    hf.required=useLink;
    $('form-status').textContent='';
    if(useLink){
      hint.textContent=(viaFile.disabled?t('Over 96 MB. ','完整包超过 96 MB。'):'')+
        t('Link to the full submission.zip on Hugging Face (up to 512 MB). Use a public file page or download URL.','请填写 Hugging Face 上完整 submission.zip 的公开文件页或下载地址（上限 512 MB）。');
    }else if(!info)hint.textContent=defaultHint;
    else hint.textContent=info.parts===1?t('Attach submission.zip from this export. It includes results.json.','上传本次导出的 submission.zip，包内已包含这份成绩文件。'):
      t('Attach all '+info.parts+' ZIPs from upload/ to the same issue: ','请将 upload/ 下的 '+info.parts+' 个分卷一次提交到同一个 Issue：')+info.files;
  }
  viaFile.onclick=()=>delivery(false);
  viaLink.onclick=()=>delivery(true);
  function archiveURL(){
    const bad=t('Use a public huggingface.co file link ending in /submission.zip, without credentials.','请填写 huggingface.co 上以 /submission.zip 结尾的公开文件链接，不要包含令牌。');
    let u;
    try{u=new URL(hf.value.trim())}catch{throw new Error(bad)}
    const file=/^\/(?:(?:datasets|spaces)\/)?[\w.-]+\/[\w.-]+\/(resolve|blob)\/[\w.-]+\/(?:[^/]+\/)*submission\.zip$/;
    const match=file.exec(u.pathname);
    assert(u.origin==='https://huggingface.co'&&!u.username&&!u.password&&match&&
      (!u.search||u.search==='?download=true')&&!u.hash&&!/%(?:2f|5c|00|0a|0d)|(?:hf_|sk-|ghp_|github_pat_)[a-z0-9_-]{12,}/i.test(u.pathname),bad);
    const path=u.pathname.split('/');
    path[path[1]==='datasets'||path[1]==='spaces'?4:3]='resolve';
    return u.origin+path.join('/');
  }
  async function select(file) {
    hint.textContent=defaultHint;
    const token=++request;
    info=null; hf.value=''; delivery(false); details.hidden=true; details.replaceChildren(); $('form-status').textContent='';
    $('file-name').textContent=file.name;status.textContent=t('Checking…','正在校验…');
    status.className='invalid';
    try{
      assert(file.size<=16*1024*1024,t('results.json exceeds 16 MiB.','results.json 超过 16 MiB。'));
      assert(/\.json$/i.test(file.name),t('Choose results.json, not the archive.','请选择 results.json，不要选择完整压缩包。'));
      const bytes=await file.arrayBuffer();
      const checked=check(JSON.parse(new TextDecoder().decode(bytes)));
      const digest=await crypto.subtle.digest('SHA-256',bytes);
      if(token!==request)return;
      info={...checked,digest:Array.from(new Uint8Array(digest),x=>x.toString(16).padStart(2,'0')).join('')};
      for(const [key,value] of [[t('Agent','智能体'),info.model],[t('Harness','运行框架'),info.harness],[t('Mode','模式'),info.mode],
        [t('Effort','推理强度'),info.effort],[t('Mean score','平均分'),info.score],[t('Mean SD','平均标准差'),info.sd]]){
        const dt=document.createElement('dt'),dd=document.createElement('dd');
        dt.textContent=key;dd.textContent=value;details.append(dt,dd);
      }
      const names=info.parts===1?['submission.zip']:Array.from({length:info.parts},(_,i)=>'submission-0'+(i+1)+'.zip');
      info.files=names.join(', ');
      delivery(useLink);
      details.hidden=false;status.className='valid';
      status.textContent=t('40 tasks · 360 rounds checked','已核验 40 道题、360 轮评分');
    } catch(e){if(token===request) status.textContent=(e instanceof SyntaxError||e instanceof TypeError)?t('Invalid results file.','成绩文件格式不正确。'):e.message}
  }
  $('result-file').onchange=e=>{if(e.target.files.length)select(e.target.files[0]); e.target.value=''};
  zone.ondragover=e=>{e.preventDefault();zone.classList.add('drag')};
  zone.ondragleave=()=>zone.classList.remove('drag');
  zone.ondrop=e=>{e.preventDefault();zone.classList.remove('drag');if(e.dataTransfer.files[0])select(e.dataTransfer.files[0])};
  function link(id) {
    const field=$(id);
    if(!field.required&&!field.value)return '';
    const u=new URL(field.value);
    assert(u.protocol==='https:'&&!u.username&&!u.password&&!u.search&&!u.hash&&u.hostname.includes('.')&&
      !/^(localhost|127\.|10\.|192\.168\.|172\.(1[6-9]|2\d|3[01])\.)/.test(u.hostname)&&
      !/(?:hf_|sk-|ghp_|github_pat_)[a-z0-9_-]{12,}/i.test(u.href),
      t('Use public HTTPS links without tokens or query parameters.','请填写不含访问凭据或查询参数的公开 HTTPS 链接。'));
    return u.href;
  }
  form.addEventListener('input',()=>{$('form-status').textContent=''});
  form.onsubmit=e=>{
    e.preventDefault();
    try{
      assert(info,t('Select a valid results file first.','请先选择通过校验的成绩文件。'));
      const owner=$('owner-name').value.trim(),org=$('affiliation').value.trim();
      assert(plain(owner)&&!owner.includes('/')&&(!org||plain(org)),t('Check the submitter and affiliation.','请检查提交者和机构名称。'));
      const archive=useLink?archiveURL():'';
      const data=[['Submitter',owner],['Affiliation',org],['Agent',info.model],['Harness',info.harness],
        ['Mode',info.mode],['Reasoning effort',info.effort],['Mean score',info.score],['Mean judge SD',info.sd],
        ['Tasks','40'],['Judge rounds','360'],['Delivery',useLink?'Hugging Face · submission.zip':info.files],['Results SHA-256',info.digest],
        ['Project',link('project-link')]];
      const url=new URL('https://github.com/lfy-123/ChemScientistBench/issues/new');
      if(archive)url.searchParams.set('archive',archive);
      url.searchParams.set('template',useLink?'leaderboard-hf.yml':info.parts===1?'leaderboard.yml':'leaderboard-'+info.parts+'.yml');
      url.searchParams.set('title','[Results] '+info.model+' · '+info.mode+' · '+owner);
      url.searchParams.set('results','## Leaderboard submission\n\n'+data.filter(x=>x[1]).map(([k,v])=>'- **'+k+':** '+v).join('\n')+
        '\n\n<details><summary>Scores by task and judge</summary>\n\n'+
        '|Task|Mean|Judge SD|'+expected.join('|')+'|\n|---|---:|---:|---:|---:|---:|\n'+info.scores+
        '\n\n</details>\n\nSubmitted for the ChemScientistBench website leaderboard.');
      assert(url.href.length<7500,t('Please shorten the links.','请缩短链接。'));
      $('form-status').textContent='';
      window.location.assign(url.href);
    }catch(err){$('form-status').textContent=err instanceof TypeError?t('Check the links.','请检查链接。'):err.message}
  };
})();
