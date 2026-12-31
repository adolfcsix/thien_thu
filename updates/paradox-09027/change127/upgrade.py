from pathlib import Path
import sys
here=Path(__file__).resolve().parent
game=Path(sys.argv[1]);p=game/'survival.html';s=p.read_text()
def rep(a,b,count=None):
 global s
 n=s.count(a)
 assert n and (count is None or n==count),(a[:120],n,count)
 s=s.replace(a,b)
# Six original additional recipes, all connected to actual registries and cooking durations.
rep("uses:115,art:'armor'}\n});\nfor(const [k,r] of Object.entries(EXPERIMENT126))","uses:115,art:'armor'},\n"+(here/'items.js').read_text().rstrip()+"\n});\nfor(const [k,r] of Object.entries(EXPERIMENT126))",1)
rep('trailBiscuit:16,moonInfusion:13});','trailBiscuit:16,moonInfusion:13,rootBerryCompote:16,truffleTravelSoup:20,sageDewTea:14});',1)
rep('const iconCache=new Map();',(here/'research.js').read_text()+'\nconst iconCache=new Map();',1)
rep('const M={\n workbench:','const M={\n'+(here/'icons.js').read_text()+' workbench:',1)
rep('const ITEM_INFO95=Object.freeze({','const ITEM_INFO95=Object.freeze({rootBerryCompote:"Mứt củ và quả · tối đa 6 ngày.",truffleTravelSoup:"Canh từ nấm đất, thực phẩm khô và rau củ · tối đa 4 ngày.",sageDewTea:"Trà thảo mộc hồi tinh thần · tối đa 4 ngày.",reedMantle:"Chống ướt 70%, giữ ấm 3°, độ bền 65.",winterLiner:"Giữ ấm 18°, chống ướt 20%, độ bền 90.",stoneWeave:"Chặn 60% sát thương, độ bền 105.",',1)
rep('REPAIR_COST={braidedMantle:','REPAIR_COST={reedMantle:"rope",winterLiner:"shedfiber",stoneWeave:"stone",braidedMantle:',1)
rep("BASIC_REPAIR103=new Set(['braidedMantle'","BASIC_REPAIR103=new Set(['reedMantle','winterLiner','stoneWeave','braidedMantle'",1)
rep("s.clothing==='braidedMantle'?'#7e9671'","s.clothing==='reedMantle'?'#758950':s.clothing==='winterLiner'?'#c7b18e':s.clothing==='braidedMantle'?'#7e9671'",1)
rep("s.armor==='shellarmor'?'#647567':'#927049'","s.armor==='shellarmor'?'#647567':s.armor==='stoneWeave'?'#858b80':'#927049'",1)
# Research displays its writing material, never a prototype result in the character's hand.
rep("const k=q.key,kind=q.kind,scale=","const k=q.research?'twig':q.key,kind=q.kind,scale=",1)
# Preserve optional backward-compatible notes field and enforce bounded integrity.
rep('function migrate(v){v.bagUpgrade100','function migrate(v){v.research27=v.research27??{};v.bagUpgrade100',1)
rep('&&World99.valid(v)&&Talents98.valid(v)&&','&&World99.valid(v)&&Talents98.valid(v)&&researchValid127(v)&&',1)
# Trigger existing action/contact and atomic save mechanisms, no new frame loop.
rep("if(e.kind==='craft'){if(e.experiment)","if(e.kind==='craft'){if(e.research)return researchCommit127(e);if(e.experiment)",1)
rep("q.success=ok;if(!ok&&q.kind==='plotAction'","q.success=ok;if(!ok&&q.experiment){experimentStatus126='Chế thử chưa hoàn tất · kiểm tra trạm và nguyên liệu.';experimentRender126(true)}if(!ok&&q.kind==='plotAction'",1)
rep("const had=!!animAction?.interaction;if(animAction?.interaction?.kind==='plotAction'","const had=!!animAction?.interaction;if(!animAction?.interaction?.committed){if(animAction?.interaction?.experiment)experimentStatus126='Đã hủy chế thử; không tiêu hao nguyên liệu.';if(animAction?.interaction?.research)researchStatus127='Đã hủy nghiên cứu; không tiêu hao nguyên liệu.'}if(animAction?.interaction?.kind==='plotAction'",1)
# Fix stale ready-state cache as characters move into/out of experiment station range.
rep("const e={forge:!!nearBuild('forge'),pot:!!kitchenPot102(),potBusy:","const e={forge:!!nearBuild('forge'),experimentBench:s.known.some(k=>EXPERIMENT126[k]?.station==='workbench')&&!!experimentStation126('workbench'),experimentPot:s.known.some(k=>EXPERIMENT126[k]?.station==='pot')&&!!experimentStation126('pot'),pot:!!kitchenPot102(),potBusy:",1)
rep("function recipeLock95(k,e){if(EXPERIMENT126[k]&&!experimentStation126(EXPERIMENT126[k].station))","function recipeLock95(k,e){if(EXPERIMENT126[k]&&!(EXPERIMENT126[k].station==='pot'?e.experimentPot:e.experimentBench))",1)
# Experiment feedback and research panel.
rep("else if(!k)experimentStatus126='Chưa tìm ra công thức. Nguyên liệu được giữ lại.';","else if(!k)experimentStatus126='Chưa tìm ra công thức. Nguyên liệu được giữ lại.'+researchFeedback127(type,materials);",1)
rep("if(!experimentOpen126||!$('experimentPanel126'))return;\n const type=","if(!experimentOpen126||!$('experimentPanel126'))return;\n if(experimentStatus126==='Đang chế thử…'&&!busy100())experimentStatus126='Chế thử đã dừng; kiểm tra điều kiện.';researchRender127(force);\n const type=",1)
rep("count+'/6 công thức bí mật","count+'/'+Object.keys(EXPERIMENT126).length+' công thức bí mật",1)
rep("experimentMaterials126={};experimentStatus126='';experimentRender126(true)};\n $('experimentAdd126')","experimentMaterials126={};experimentStatus126='';researchReset127();experimentRender126(true)};\n $('experimentAdd126')",1)
rep("$('experimentRun126').onclick=experimentStart126;\n}","$('experimentRun126').onclick=experimentStart126;researchInit127();\n}",1)
rep('<p id="experimentHint126"></p>','<p id="experimentHint126"></p><details id="researchNotebook127"><summary>Ghi chép nghiên cứu</summary><div class="researchBody127"><label>Chủ đề<select id="researchProject127" aria-label="Chủ đề nghiên cứu"></select></label><span id="researchLevel127"></span><p id="researchHint127"></p><button id="researchStudy127" type="button" disabled>Ghi chép</button><p id="researchStatus127" role="status"></p></div></details>',1)
rep("$('researchStudy127').onclick=researchStart127;","$('researchStudy127').onclick=researchStart127;$('researchNotebook127').ontoggle=()=>{if($('researchNotebook127').open)researchRender127(true)};",1)
rep("if(!experimentOpen126||!$('researchProject127'))return;","if(!experimentOpen126||!$('researchProject127')||!force&&!$('researchNotebook127').open)return;",1)
# A read-only research record at the lobby, no hidden names/ingredients before unlock.
rep('<button data-category="inventory" aria-pressed="false">Túi đồ</button></div>','<button data-category="inventory" aria-pressed="false">Túi đồ</button><button data-category="research" aria-pressed="false">Khám phá</button></div>',1)
rep("if(!['recipes','building','gear','food','boss','character','inventory'].includes(category))return;","if(!['recipes','building','gear','food','boss','character','inventory','research'].includes(category))return;",1)
rep('function codexData124(category){\n','function codexData124(category){\n if(category===\'research\')return researchCodex127();\n',1)
rep("function resetRuntime(){experimentMaterials126={};","function resetRuntime(){researchReset127();experimentMaterials126={};",1)
rep("treeChoice125='ration';treeBranch126=0;experimentMaterials126={};","treeChoice125='ration';treeBranch126=0;researchReset127();experimentMaterials126={};",1)
# Talent synergy: explicit actual material savings, path costs before irreversible spending.
rep("Mỗi vật liệu sửa trang bị hồi thêm 10% độ bền tối đa.","Mỗi vật liệu sửa trang bị hồi thêm 10% độ bền tối đa. Ghi chép II bàn thợ giảm 1 cỏ.",1)
rep("Giảm 15% thời gian nấu mỗi mẻ.","Giảm 15% thời gian nấu mỗi mẻ. Ghi chép II bếp giảm 1 cỏ.",1)
rep("Khảo sát V tăng bán kính lên 200 đơn vị khi dùng kỹ năng khảo sát.","Khảo sát V tăng bán kính lên 200 đơn vị. Ghi chép I chỉ mất 1 cành.",1)
rep('<p id="treeDetailStatus125" role="status"></p>','<p id="treeDetailStatus125" role="status"></p><div id="treePath127" aria-label="Đường mở bổ trợ"></div>',1)
rep("const n=treeInfo125(treeChoice125);if(!n)return;\n $('treeDetailIcon125')","const n=treeInfo125(treeChoice125);if(!n)return;treePathRender127(n.id);\n $('treeDetailIcon125')",1)
# Keep the craft list lazy: do not construct hidden normal rows when experimentation is open.
rep('ensureCraftRows95();\n kitchenHud102();if(experimentOpen126){experimentRender126(force);return;}','kitchenHud102();if(experimentOpen126){experimentRender126(force);return;}\n ensureCraftRows95();',1)
rep('0.90.26','0.90.27')
idx=s.rfind('</style>');s=s[:idx]+(here/'style.css').read_text()+s[idx:]
p.write_text(s)
