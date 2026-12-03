"""Apply the verified v0.39 gameplay overlay to the v0.38 source."""

def upgrade(s, src, once):
    # v0.39 is applied only after verifying the untouched v0.38 source payload.
    devil=(src.parent/'paradox-039'/'devil.js').read_text(encoding='utf-8')
    s=once(s,'];const TOTAL=stages.length;',""", {name:'Hành lang phản bội',site:'Vườn đá cổ',region:'forest',at:{x:470,y:500},secs:180,max:0,untimed:true,mechanic:'devil39',plates:[],gates:[{x:330,y:380,needs:[],devil39:0},{x:550,y:380,needs:[],devil39:1},{x:770,y:380,needs:[],devil39:2}],story:'Bốn chặng nối tiếp. Các dấu trên sàn mở cổng; gai và cửa giả sẽ thử sự kiên nhẫn của TUT. Khi qua cổng, bạn được một điểm hồi sinh.',hint:'Đọc thứ tự trên bảng nhiệm vụ, tránh bẫy đỏ, quan sát dấu hiệu vàng. Không mất tiến trình các chặng đã qua.'}
    ];const TOTAL=stages.length;""")
    s=once(s,'function gateOpen(g){','function gateOpen(g){if(g.devil39!==undefined)return devil39Gate(g);')
    s=once(s,'function gateLabel(g){','function gateLabel(g){if(g.devil39!==undefined)return "CHẶNG "+(g.devil39+1);')
    s=once(s,'function opened(){return','function opened(){if(active().mechanic==="devil39")return devil39Opened();return')
    s=once(s,'function specialNear(){','function specialNear(){if(isDevil39())return null;')
    s=once(s,'function specialDraw(){','function specialDraw(){if(isDevil39()){drawDevil39();return;}')
    s=once(s,'function guideHUD(){','function guideHUD(){if(isDevil39()){devil39HUD();return;}')
    s=once(s,'attempt=newAttempt?attempt+1:1;bakePuzzle();','attempt=newAttempt?attempt+1:1;if(isDevil39())resetDevil39();bakePuzzle();')
    s=once(s,'let mag=Math.hypot(dx,dy);if(mag>1)','let oldX39=p.x,oldY39=p.y;let mag=Math.hypot(dx,dy);if(mag>1)')
    s=once(s,"anim.play(mag>.08?(keys.Shift?'run':'walk'):'idle',dir);anim.update(step);if(scene==='room'){updatePulse();","""const moved39=Math.hypot(p.x-oldX39,p.y-oldY39);
    if(dir==='E'||dir==='W'){
      // Reuse approved directional run poses for a visibly stronger lateral stride.
      // Advance by distance, not joystick state; no skating against a wall.
      if(moved39>.03){const old39=M.animations[anim.action+'_'+anim.dir],phase39=old39&&['walk','run'].includes(anim.action)?(anim.elapsed*old39.fps/old39.frames.length)%1:0;anim.play('run',dir);const a39=M.animations['run_'+dir];anim.elapsed=(phase39+moved39/(keys.Shift?86:72))*a39.frames.length/a39.fps;anim.effectTime+=step;}
      else {anim.play('idle',dir);anim.update(step);}
    }else{anim.play(mag>.08?(keys.Shift?'run':'walk'):'idle',dir);anim.update(step);}
    if(scene==='room'){tickDevil39();updatePulse();""")
    s=once(s,'resize();hud();try{if(!localStorage.getItem',devil+"\ndifficulty20.push(5);hintTiers20.push(['Quan sát thứ tự các dấu và màu cảnh báo trên sàn.','Mỗi chặng có điểm hồi sinh; không cần làm lại phần trước.']);\nresize();hud();try{if(!localStorage.getItem")
    s=once(s,'PARADOX · V0.38 · Early Access Stability','PARADOX · V0.39 · Devil’s Paradox')
    # UI and extended existing challenges; do not mutate the verified source archive.
    ui40=(src.parent/'paradox-039'/'interface.js').read_text(encoding='utf-8')
    trial41=(src.parent/'paradox-039'/'platformer.js').read_text(encoding='utf-8')
    follow42=(src.parent/'paradox-039'/'case-followup.js').read_text(encoding='utf-8')
    extra40=(src.parent/'paradox-039'/'extra-stages.js').read_text(encoding='utf-8')
    s=once(s,'resize();hud();try{if(!localStorage.getItem',extra40+'\n'+ui40+'\n'+trial41+'\n'+follow42+'\ninstallUI40();installTrial41();\nresize();hud();try{if(!localStorage.getItem')
    s=once(s,"for(let im of pages)if(!im.complete)im.addEventListener('load',invalidate,{once:true});invalidate();window.__test=", "if(!chosen40)choose40(true);for(let im of pages)if(!im.complete)im.addEventListener('load',invalidate,{once:true});invalidate();window.__test=")
    s=once(s,'function resetLogic(){reset28();','function resetLogic(){resetExtra40();resetFollow42();reset28();')
    s=once(s,'function getNear(){let z=outdoorNear()||specialNear();','function getNear(){let z=nearFollow42()||outdoorNear()||specialNear();')
    s=once(s,'let a=getNear();if(!a)return;if(a.type===','let a=getNear();if(!a)return;if(a.type==="follow42"){actFollow42(a.index);return}if(a.type===')
    s=once(s,'function frame(t){raf=0;updateAmbient34(t);','function frame(t){raf=0;if(trial41.active){last=0;acc=0;return}updateAmbient34(t);')

    s=once(s,'if(x<84||x>956||y<95||y>665)return true;if(is28()', 'if(x<84||x>956||y<95||y>665)return true;if(blockedExtra40(x,y))return true;if(is28()')
    s=once(s,'updateLogic();tick28();if(usesReplay())','updateLogic();tickExtra40();tick28();if(usesReplay())')
    s=once(s,'dist(p,roomGoal)<32&&(!active().mechanic||opened())','dist(p,roomGoal)<32&&canFinish40()&&canFinishFollow42()&&((extraLayouts40[stageIndex]&&extra40.armed)||!active().mechanic||opened())')
    s=once(s,'specialDraw();if(active().reality)','specialDraw();drawExtra40();drawFollow42();if(active().reality)')
    s=once(s,'guideHUD();$(\x27interact\x27).disabled','guideHUD();extraHUD40();hudFollow42();$(\x27interact\x27).disabled')
    s=once(s,"['auto','30','60'].includes(v)","['auto','30','60','ultra'].includes(v)")
    s=once(s,"quality=perfMode==='60'?60:30;try{completed","quality=perfMode==='ultra'?120:perfMode==='60'?60:30;try{completed")
    s=once(s,'const nw=Math.round(vw*(quality===30?.8:1)),nh=Math.round(vh*(quality===30?.8:1));','const scale40=quality===120?1.15:quality===30?.8:1;const nw=Math.round(vw*scale40),nh=Math.round(vh*scale40);')
    s=once(s,'if(o.tree&&quality===60)','if(o.tree&&quality>=60)')
    s=once(s,"if(!paused&&!idle&&perfMode==='auto'){if(quality===60){","if(!paused&&!idle&&(perfMode==='auto'||perfMode==='ultra')){if(quality===120){perfBad=cost>7.5||dt>.0145?perfBad+1:Math.max(0,perfBad-1);if(perfBad>=24){quality=60;perfBad=0;perfGood=0;resize()}}else if(quality===60){")
    # Clear version-copy from the visible game menu; retain the original callbacks that are regrouped.
    s=once(s,'</head>',"""<style>
    #modal .panel{display:flex;flex-direction:column;overflow:hidden;gap:8px;padding:12px;box-sizing:border-box}
    #modal:not(.planning) .panel{width:min(440px,54vw);max-height:calc(100dvh - 16px)}
    #modal .panel-head40{display:flex;align-items:center;justify-content:space-between;flex:none;gap:8px;border-bottom:1px solid #bba67b40;padding-bottom:6px}
    #modal .panel-head40 #mt{position:static;min-width:0;flex:1;margin:0;padding:0;background:none;font-size:clamp(16px,2.3vw,22px)}
    #modal .panel-head40 #close{position:static;display:grid;place-items:center;flex:0 0 44px;width:44px;height:44px;min-width:44px;min-height:44px;font-size:0;padding:0;margin:0;background:#243c40;border-color:#bba67b66}
    #modal .panel-head40 #close::after{content:'×';font:28px/1 system-ui;color:#eadbbd}
    #modal .panel-body{flex:1;min-height:0;overflow-y:auto;overscroll-behavior:contain;touch-action:pan-y;scrollbar-width:thin;padding-inline-end:3px}
    #modal .panel-actions{flex:none;display:block;padding:0;margin:0}
    #modal .panel-actions:has(#caseSubmitSlot:empty){display:none}
    #modal .panel-actions #caseSubmitSlot:empty{display:none}
    #modal #mp:empty{display:none}
    #modal #extra.stack40{display:grid;grid-template-columns:minmax(0,1fr);gap:10px}
    #modal .settings-group40{display:grid;gap:5px;border:1px solid #c1b08a35;border-radius:10px;background:#10272b80;padding:9px}
    #modal .settings-group40 h3{margin:0 0 3px;font:600 12px/1.3 system-ui;color:#e1c48e}
    #modal .stack40 button{margin:0;min-width:0;width:100%;min-height:44px;text-align:left;padding:8px 10px;font-size:13px}
    #modal .graphics40{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:5px}
    #modal .graphics40 button[aria-pressed=true]{background:#3e5f59;border-color:#d6bc83}
    #modal .graphics40 button small,#modal .journal-row40 small{display:block;font-size:10px;line-height:1.4;color:#b8cec4;margin-top:3px}
    #modal .character40{display:grid;justify-items:center;border:1px solid #d2b78066;border-radius:12px;padding:8px;background:#20383c}
    #modal .character40 canvas{width:112px;height:112px;object-fit:contain}
    #modal .character40 h3{margin:3px 0;color:#e5cea0}
    #modal .journal-summary40{display:grid;gap:6px;color:#e7d2a5}
    #modal .journal-summary40 progress{width:100%;height:8px;accent-color:#a4c9ac}
    #modal .journal-group40{border:1px solid #bba67b35;border-radius:10px;padding:5px 8px}
    #modal .journal-group40 summary{cursor:pointer;min-height:44px;line-height:44px;font-size:13px;color:#e7c98e;touch-action:manipulation}
    #modal .journal-row40{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:7px;padding:7px 0;border-top:1px solid #bba67b25}
    #modal .journal-row40 strong{font:600 13px/1.3 system-ui;color:#eee2c7}
    #modal .journal-row40 button{width:auto;font-size:12px;white-space:nowrap}
    #modal .journal-current40,#modal .journal-locked40{font-size:10px;color:#b4c9b6;white-space:nowrap}
    #modal .journal-locked40{color:#97a9a6}
    #modal.room-cover:not(.planning){background:#08121860;place-items:center end;padding:8px max(12px,env(safe-area-inset-right))}
    #modal.planning .panel{width:min(400px,80%);max-height:calc(100dvh - 64px)}
    @media(max-width:650px){#modal:not(.planning) .panel{width:min(94vw,360px)}}
    #trial41{position:fixed;inset:0;z-index:9;background:#14292e;display:grid;place-items:center;overflow:hidden;touch-action:none}
    #trial41[hidden],#trial41 [hidden]{display:none!important}
    #trial41 canvas{width:100%;height:100%;object-fit:contain}
    #trial41 header,#trial41 footer{position:absolute;left:max(12px,env(safe-area-inset-left));right:max(12px,env(safe-area-inset-right));display:flex;align-items:center;justify-content:space-between;gap:10px}
    #trial41 header{top:max(10px,env(safe-area-inset-top))}
    #trial41 footer{bottom:max(10px,env(safe-area-inset-bottom))}
    #trial41 header strong,#trial41 header small{display:block;text-shadow:0 2px 3px #000}
    #trial41 header small{color:#d5b98d;margin-top:3px}
    #trial41 button{min-width:56px;min-height:52px;font-size:18px;background:#19383ee0;touch-action:none}
    #trial41 footer div{display:flex;gap:10px}
    #trial41 [data-trial=jump]{min-width:88px}
    </style></head>""")
    return s
