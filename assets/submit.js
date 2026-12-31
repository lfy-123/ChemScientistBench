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
      assert(r.panel?.count===9 && values?.length===9 && Object.keys(r.criteria).length===keys.length,bad);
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
    return {model:cfg.model,mode,harness:typeof harness==='string'?harness:cfg.framework,effort:cfg.effort||'N/A',score:fmt(mean(means)),sd:fmt(mean(deviations)),scores};
  }
  let info=null, request=0;
  const form=$('application'),zone=$('result-drop'),status=$('file-status'),details=$('file-details');
  async function select(file) {
    const token=++request;
    info=null; details.hidden=true; details.replaceChildren(); $('form-status').textContent='';
    $('file-name').textContent=file.name;status.textContent=t('Checking…','正在校验…');
    status.className='invalid';
    try{
      assert(file.size<=16*1024*1024&&/\.json$/i.test(file.name),t('Choose results.json, not the archive.','请选择 results.json，不要选择完整压缩包。'));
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
      const data=[['Submitter',owner],['Affiliation',org],['Agent',info.model],['Harness',info.harness],
        ['Mode',info.mode],['Reasoning effort',info.effort],['Mean score',info.score],['Mean judge SD',info.sd],
        ['Tasks','40'],['Judge rounds','360'],['Results SHA-256',info.digest],
        ['Project',link('project-link')]];
      const url=new URL('https://github.com/lfy-123/ChemScientistBench/issues/new');
      url.searchParams.set('template','leaderboard.yml');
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
