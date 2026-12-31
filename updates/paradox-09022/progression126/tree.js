function treeInfo125(key){
 const branches=Talents98.branches,nodes=branches.flatMap(b=>b.nodes);
 for(const branch of branches){const n=branch.nodes.find(n=>n[0]===key);if(!n)continue;const [id,title,desc,art,req,cost]=n,owned=Talents98.has(id),missing=req.filter(k=>!Talents98.has(k)).map(k=>nodes.find(n=>n[0]===k)[1]),prereq=req.map(k=>nodes.find(n=>n[0]===k)[1]).join(' + ');
 const reason=owned?'Đã mở · Đang áp dụng':s.dead?'Hành trình đã kết thúc':storageBlocked||storageConflict||saveError?'Cần xử lý bản lưu trước':missing.length?'Cần mở '+missing.join(' + '):Talents98.state().available<cost?'Chưa đủ '+cost+' điểm':'Có thể mở · '+cost+' điểm';
 return {id,title,desc,art,branch:branch.name,owned,prereq,cost,can:!owned&&!s.dead&&!storageBlocked&&!storageConflict&&!saveError&&Talents98.can(id),reason};
 }return null;
}
let treeBranch126=0;
function treeDetail125(){
 const n=treeInfo125(treeChoice125);if(!n)return;
 $('treeDetailIcon125').replaceChildren(worldIcon99(n.art));$('treeDetailTitle125').textContent=n.title;$('treeDetailBranch125').textContent=n.branch;$('treeDetailEffect125').textContent=n.desc;
 $('treeDetailPrereq125').textContent=n.prereq?'Yêu cầu: '+n.prereq:'Không yêu cầu bổ trợ trước';$('treeDetailStatus125').textContent=n.reason;
 const btn=$('treeUnlock125');btn.disabled=!n.can;btn.textContent=n.owned?'Đã kích hoạt':'Mở bổ trợ · '+n.cost+' điểm';
 for(const b of $('lobbyBranches98').querySelectorAll('button'))b.setAttribute('aria-pressed',String(b.dataset.talent===treeChoice125));
}
function treeSelect125(key){if(!treeInfo125(key))return;treeChoice125=key;$('lobbyTreeMsg98').textContent='';treeDetail125()}
function treeUnlock125(){
 const n=treeInfo125(treeChoice125);if(!n?.can||!lobbyOpen98||lobbyPage98!=='tree'||!paused)return;
 const ok=Talents98.unlock(n.id);lobbyTree98();$('lobbyTreeMsg98').textContent=ok?'Đã mở '+n.title+' và lưu thành công.':'Chưa mở được. Điểm đã được giữ lại; kiểm tra bản lưu.';
}
function treeRender125(){
 const a=Talents98.state(),branches=Talents98.branches;
 $('lobbyPointCount98').textContent=a.available+' điểm còn lại';$('lobbyTreeProgress98').textContent=a.unlocked.length+'/20 bổ trợ · '+a.spent+'/'+a.earned+' điểm đã dùng';
 const list=$('lobbyBranches98'),tabs=$('treeBranchTabs126');list.replaceChildren();tabs.replaceChildren();
 branches.forEach((branch,i)=>{
 const tab=el125('button',undefined,'treeBranchTab126');tab.type='button';tab.setAttribute('aria-pressed',String(i===treeBranch126));tab.append(el125('strong',branch.name),el125('small',branch.nodes.filter(n=>Talents98.has(n[0])).length+'/4'));tab.onclick=()=>{treeBranch126=i;treeChoice125=branch.nodes[0][0];treeRender125()};tabs.append(tab);
 const col=el125('section',undefined,'treeBranch98');col.dataset.tone=branch.tone;col.hidden=i!==treeBranch126;col.append(el125('h3',branch.name));
 branch.nodes.forEach(([key,title,desc,art],idx)=>{
 if(idx===1||idx===3)col.append(el125('div','', 'treeFork126'));
 const n=treeInfo125(key),node=el125('button',undefined,'treeNode98');node.type='button';node.dataset.talent=key;node.dataset.level=String(idx);node.dataset.state=n.owned?'owned':n.can?'available':'locked';node.setAttribute('aria-pressed',String(key===treeChoice125));
 const copy=el125('span');copy.append(el125('strong',title),el125('em',n.owned?'Đã mở':n.cost+' điểm · '+(n.can?'Có thể mở':'Chưa mở')));node.append(worldIcon99(art),copy);node.onclick=()=>treeSelect125(key);col.append(node);
 });list.append(col)});
 const metrics=$('treeActive125');metrics.replaceChildren();const p=profile();
 for(const [label,v] of [['Tiêu hao no',fmt125(p.hunger*60)+'/phút'],['Thu thập','×'+fmt125(p.gather)],['Tốc độ',fmt125(p.speed)],['Hồi kỹ năng K',Talents98.cooldown()+'s'],['Nghỉ dã hành','+'+Talents98.restHP()+' máu']])stat125(metrics,label,v);
 const source=$('treeSources126');source.replaceChildren();for(const [label,n,max] of a.sources)stat125(source,label,n+'/'+max);
 treeDetail125();
}
