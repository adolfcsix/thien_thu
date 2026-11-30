// Preserve the original Garden source and transplant only the existing Xi integration.
function integrate(raw,old){
 let s=raw;
 function once(a,b){if(s.split(a).length!==2)throw Error("anchor "+a.slice(0,100)+" count "+(s.split(a).length-1));s=s.replace(a,()=>b)}
 function part(a,b){const i=old.indexOf(a),j=old.indexOf(b,i+a.length);if(i<0||j<0)throw Error("old adapter "+a);return old.slice(i,j)}
 const init=part("const XI_SANDBOX=","const PLANTS=");
 const grant=part("function xiSandboxGrant()","let importLiveBaseline=").trim().replace("save.hard.completed[c]=stageMax(c)+1;","save.hard.completed[c]=stageMax(c)+1;save.hell[c]=stageMax(c);save.hell.completed[c]=stageMax(c)+1;");
 let code=part("const XI_ACCESS_KEY=","if(XI_SANDBOX){$('xi-sandbox-label')");
 code=code.replace("if(saveBlocked||saveConflict){xiPrivateStatus", "if(importPending900!==null||saveBlocked||saveConflict){xiPrivateStatus");
 code=code.replace("if(saveDirty&&!persist()){xiPrivateStatus","settleResult101(g);if((saveDirty&&!persist())||saveBlocked||saveConflict){xiPrivateStatus");
 code=code.replace("if(XI_SANDBOX){saveDirty=false;sessionStorage.removeItem", "if(XI_SANDBOX){g=null;saveDirty=false;sessionStorage.removeItem");
 let markup=part('<div class="garden-private-entry">','</section>').replace('Đậu kỹ năng vô hạn (màn thường và khó)','Đậu kỹ năng vô hạn (chiến dịch, không áp dụng thử thách)');
 const cssStart=old.lastIndexOf("<style>",old.indexOf("#xiSettingsGate[hidden]")),cssEnd=old.indexOf("</style>",cssStart)+8;
 if(cssStart<0||cssEnd<8)throw Error("private CSS");
 const css=old.slice(cssStart,cssEnd);
 const n="xi:game:garden-through-time:";
 if(s.split("'garden-time-v1'").length!==14)throw Error("native progress keys");
 s=s.split("'garden-time-v1'").join("XI_PROGRESS_KEY");
 for(const k of ["garden-audio-v1","garden-graphics-v1"]){if(s.split("'"+k+"'").length!==3)throw Error(k);s=s.split("'"+k+"'").join(JSON.stringify(n+k))}
 once("/* Original offline tower-defense simulation. No imported game assets. */","/* Original offline tower-defense simulation. No imported game assets. */\n"+init);
 once("const SAVE_FORMAT='garden-through-time', SAVE_LIMIT=256*1024;","const SAVE_FORMAT=XI_SANDBOX?'garden-through-time-sandbox':'garden-through-time', SAVE_LIMIT=256*1024;");
 const a=s.indexOf("this.available=['sun'"),b=s.indexOf("this.pool=[...this.available]",a);if(a<0||b<0)throw Error("pool");
 let pool=s.slice(a,b).replace(/level>=([A-Za-z0-9]+)/g,"(XI_SANDBOX_OPTIONS.plants||level>=$1)").replace("if(level===0)","if(level===0&&!XI_SANDBOX_OPTIONS.plants)").replace("this.world.style==='egypt'&&level>0","this.world.style==='egypt'&&(XI_SANDBOX_OPTIONS.plants||level>0)");
 if(!pool.includes("XI_SANDBOX_OPTIONS.plants"))throw Error("pool unlock");
 s=s.slice(0,a)+pool+"if(XI_SANDBOX_OPTIONS.plants)this.available=Object.keys(PLANTS);"+s.slice(b);
 once("plants:Object.keys(PLANTS).map(id=>entry(plants,id))","plants:Object.keys(PLANTS).map(id=>{const x=entry(plants,id);if(XI_SANDBOX_OPTIONS.plants){x.unlocked=true;x.available=true;}return x})");
 once("function currentProgress(){return {...save,economy,shop,records};}","function currentProgress(){return {...save,economy,shop,records};}\n"+grant+"\n");
 once("g=nextGame;if(items.length","g=nextGame;if(XI_SANDBOX_OPTIONS.unlimitedFood)g.food=3;if(XI_SANDBOX_OPTIONS.battle){g.sun=Math.max(g.sun,9999);g.food=Math.max(g.food,3);}if(items.length");
 once("width=device-width,initial-scale=1,viewport-fit=cover","width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover");
 once('<button id="home" class="hide">Bản đồ</button>','<button id="home" class="hide">Bản đồ</button> <span id="xi-sandbox-label" hidden style="color:#f4d777;font-size:12px">SANDBOX · Bản lưu riêng</span> <button id="xi-return" type="button">Về sảnh Xi</button>');
 once("</head>",css+'<style>#xi-return{min-height:44px;white-space:nowrap}html{overscroll-behavior:none}</style><script>for(const t of ["gesturestart","gesturechange","gestureend"])document.addEventListener(t,e=>e.preventDefault(),{passive:false});document.addEventListener("touchmove",e=>{if(e.touches.length>1)e.preventDefault()},{passive:false});</script></head>');
 once("$('drawerNav').append($('settingsToggle'),$('audioToggle'),$('home'));","$('drawerNav').append($('settingsToggle'),$('audioToggle'),$('home'),$('xi-return'));");
 once("headerNav.append($('settingsToggle'),$('audioToggle'),$('home'));","headerNav.append($('settingsToggle'),$('audioToggle'),$('home'),$('xi-return'));");
 once('<p id="saveStatus" role="status"></p></section>','<p id="saveStatus" role="status"></p>'+markup+'</section>');
 once("if(!open)resetImport();};","if(!open){resetImport();lockGardenPrivate();}};");
 once("if(panel==='settingsPanel')resetImport();","if(panel==='settingsPanel'){resetImport();lockGardenPrivate();}");
 once("menu();requestAnimationFrame(frame);",code+"\n"+`$('xi-return').onclick=()=>{if(importPending900!==null){alert('Hãy hoàn tất hoặc hủy khôi phục tiến độ trước khi về sảnh.');return;}const wasPaused=paused;paused=true;const ok=finalizeExit102();if((!ok||saveBlocked||saveConflict)&&!confirm('Tiến độ chưa được lưu. Vẫn về sảnh Xi?')){paused=wasPaused;return;}try{sessionStorage.removeItem('xi:session:garden-access-v1')}catch{}location.assign('../../');};
if(XI_SANDBOX){$('xi-sandbox-label').hidden=false;xiSandboxGrant();}
menu();requestAnimationFrame(frame);`);
 once("unlocked:level>=required","unlocked:XI_SANDBOX_OPTIONS.costumes||level>=required");
 once("this.sun=200;this.food=1;this.plants=[]","this.sun=200;this.food=XI_SANDBOX_OPTIONS.unlimitedFood?3:1;this.plants=[]");
 once("this.enemyScale.rank=8;this.food=2;","this.enemyScale.rank=8;this.food=XI_SANDBOX_OPTIONS.unlimitedFood?3:2;");
 once("this.food--;markCounter945","if(XI_SANDBOX_OPTIONS.unlimitedFood&&!this.challenge)this.food=3;else this.food--;markCounter945");
 once("this.food<=0||this.status","((!XI_SANDBOX_OPTIONS.unlimitedFood||this.challenge)&&this.food<=0)||this.status");
 once("setText($('foodCount887'),`${g.food}/3`);","setText($('foodCount887'),XI_SANDBOX_OPTIONS.unlimitedFood&&!g.challenge?'∞':`${g.food}/3`);");
 once("const foodLabel887=`Đậu năng lượng: ${g.food} trên 3`;","const foodLabel887=XI_SANDBOX_OPTIONS.unlimitedFood&&!g.challenge?'Đậu năng lượng: không giới hạn':`Đậu năng lượng: ${g.food} trên 3`;");
 once("function normalizeGraphics(raw){return {quality:","function normalizeGraphics(raw){if(XI_SANDBOX_OPTIONS.effects)return {quality:'high',reducedEffects:false};return {quality:");
 once("function changeGraphics(){const previous=","function changeGraphics(){if(XI_SANDBOX_OPTIONS.effects){syncGraphics();return;}const previous=");
 once("$('graphicsQuality').value=graphics.quality;","$('graphicsQuality').disabled=XI_SANDBOX_OPTIONS.effects;$('reducedEffects').disabled=XI_SANDBOX_OPTIONS.effects;$('graphicsQuality').value=graphics.quality;");
 return s;
}
export {integrate};
