/* PARADOX v0.39: accessible modal shell, grouped settings and cosmetic roster. */
const roster40=[{id:'tut',name:'Tút',description:'Nhân vật khởi đầu · Ngoại hình không thay đổi luật chơi.',frame:'walk_S_0'}];
let chosen40=null;
try{const id=localStorage.getItem('paradox-character40');if(roster40.some(c=>c.id===id))chosen40=id}catch{}
const button40=(name,fn)=>{const b=document.createElement('button');b.textContent=name;b.onclick=fn;return b};
const text40=(tag,value,cls)=>{const el=document.createElement(tag);el.textContent=value;if(cls)el.className=cls;return el};
function group40(parent,title){const el=document.createElement('section');el.className='settings-group40';el.append(text40('h3',title));parent.append(el);return el}
function setPerf40(mode){perfMode=mode;quality=mode==='ultra'?120:mode==='60'?60:30;perfBad=0;perfGood=0;try{localStorage.setItem('paradox-perf11',mode)}catch{}resize()}
function graphics40(parent){
 const g=group40(parent,'Đồ họa'),choices=document.createElement('div');choices.className='graphics40';
 for(const [mode,name,desc] of [['auto','Tự động','Cân bằng theo tải'],['30','Tiết kiệm','30 FPS'],['60','Mượt','60 FPS'],['ultra','Cao','Tối đa 120 FPS · tự giảm khi quá tải']]){
  const b=button40(name,()=>{setPerf40(mode);for(const el of choices.children)el.setAttribute('aria-pressed',String(el.dataset.mode===mode))});b.dataset.mode=mode;b.setAttribute('aria-pressed',String(perfMode===mode));b.append(text40('small',desc));choices.append(b);
 }
 g.append(choices,text40('p','Tốc độ thực phụ thuộc màn hình và tải xử lý. Khám phá hỗ trợ tối đa 120 FPS; Vượt màn ưu tiên tối đa 60 FPS với độ nét thích ứng. Không thay đổi tốc độ vật lý.'));
}
function help40(){
 notice('Hướng dẫn chơi','');$('modal').dataset.page='help';
 const root=$('extra');root.className='stack40';
 const rows=[
 ['Điều khiển','Kéo joystick để di chuyển. Tương tác khi đứng gần vật thể; nút Nhật ký mở nhiệm vụ, Bản đồ chỉ vị trí.'],
 ['Dư ảnh & Quay ngược','Di chuyển tới phiến đá, dùng Quay ngược để tạo bản ghi hành động. Dư ảnh lặp lại đường đi trong khi Tút thực hiện việc khác. Mỗi phòng có giới hạn riêng.'],
 ['Khoảng lặng','Dừng thời gian trong số giây và lượt hiển thị. Hết giờ game tự chạy; quay ngược không hoàn lại lượt đã sử dụng.'],
 ['Phiến đá & Cổng','Các ký hiệu A, B, C, D cho biết điều kiện. Một số phiến cần giữ, một số phát xung, một số phải tránh hoặc kích hoạt theo thứ tự.'],
 ['Nhịp chơi','Tự do không áp đặt thời hạn vòng ghi. Tính giờ thêm giới hạn tại các phòng hỗ trợ; cơ quan vẫn có chu kỳ riêng. Chọn nhịp bên ngoài phòng.'],
 ['Điểm hồi sinh & Bẫy','Trong Hành lang phản bội, quan sát dấu hiệu cảnh báo, tránh gai đỏ và cửa giả. Quy tắc Vượt màn: dưới 6 chặng không có đích hồi sinh; từ 6 chặng chỉ có một đích hồi sinh tạm, không lưu từng chặng.'],
 ['Tiến trình','Hoàn thành mảnh thời gian để mở nhiệm vụ tiếp theo. Nhật ký cho phép xem và chơi lại các màn đã qua. Tiến trình được lưu trên thiết bị.']
 ];
 for(const [name,body] of rows)group40(root,name).append(text40('p',body));
 root.append(button40('Quay lại cài đặt',()=>notice('Cài đặt','','menu')));
}
function choose40(first=false){
 notice(first?'Chọn nhân vật khởi đầu':'Đổi nhân vật','');$('modal').dataset.page='character';
 const root=$('extra');root.className='stack40';const card=document.createElement('article');card.className='character40';
 const preview=document.createElement('canvas');preview.width=112;preview.height=112;preview.setAttribute('aria-label','Ngoại hình nhân vật Tút');card.append(preview);
 const f=roster40[0];let paint=()=>{if(!pages.every(im=>im.complete&&im.naturalWidth))return;const g=preview.getContext('2d');g.clearRect(0,0,112,112);anim.drawFrame(g,f.frame,56,104,.43)};
 paint();for(const im of pages)if(!im.complete)im.addEventListener('load',paint,{once:true});
 card.append(text40('h3',f.name),text40('p',f.description));root.append(card);
 function select(){chosen40=f.id;try{localStorage.setItem('paradox-character40',chosen40)}catch{}if(first)close();else notice('Cài đặt','','menu')}
 root.append(button40(first?'Bắt đầu với Tút':'Chọn Tút',select));
 if(first)$('close').onclick=select;
}
function arrangeMenu40(){
 const root=$('extra'),buttons=[...root.querySelectorAll('button')];root.replaceChildren();root.className='stack40';$('mp').textContent='Tùy chỉnh trải nghiệm của bạn.';
 const take=(group,pattern)=>{for(const b of buttons)if(pattern.test(b.textContent))group.append(b)};
 const play=group40(root,'Lối chơi');
 const modes=document.createElement('div');modes.className='graphics40';
 const adventure=button40('Khám phá',()=>close());adventure.setAttribute('aria-pressed','true');adventure.append(text40('small','Thế giới, NPC, dư ảnh'));
 const challenge=button40('Vượt màn',trialMenu41);challenge.setAttribute('aria-pressed','false');challenge.append(text40('small','Bẫy, nhảy, phản xạ'));
 modes.append(adventure,challenge);play.append(modes,button40('Hướng dẫn cơ chế',help40));take(play,/^Nhịp chơi:|^Xem gợi ý$|^Bỏ dư ảnh cuối$/);
 const sound=group40(root,'Âm thanh');window.paradoxMusic?.addSettings(sound);take(sound,/^Âm môi trường:|^Âm phản hồi:/);
 graphics40(root);
 const character=group40(root,'Nhân vật');character.append(button40('Đổi nhân vật · Tút',()=>choose40(false)));
 const system=group40(root,'Thế giới & hệ thống');take(system,/^Chuyển sang|^Về làng$|^Về sảnh Xi Universe$/);
 // Deliberately omit version information and the old rain toggle.
 weather=false;
}
function journal40(){
 notice('Nhật ký · Làng & Rừng','');$('modal').dataset.page='journal';
 const root=$('extra');root.className='stack40';
 const summary=document.createElement('div');summary.className='journal-summary40';summary.append(text40('strong',progress+'/'+TOTAL+' mảnh thời gian'));
 const meter=document.createElement('progress');meter.max=TOTAL;meter.value=progress;summary.append(meter);root.append(summary);
 const section=(title,items,expanded)=>{const d=document.createElement('details');d.className='journal-group40';d.open=expanded;d.append(text40('summary',title+' · '+items.length));for(const i of items){const row=document.createElement('div');row.className='journal-row40';const box=document.createElement('div');box.append(text40('strong',String(i+1).padStart(2,'0')+' · '+stages[i].name),text40('small',stages[i].site+' · '+(diffName20[difficulty20[i]]||'Nghịch lý')));row.append(box);if(i<progress&&(scene==='village'||scene==='forest'))row.append(button40('Chơi lại',()=>{close();startStage(i)}));else if(i===progress)row.append(text40('span','Đang mở','journal-current40'));else if(i>progress)row.append(text40('span','Chưa mở','journal-locked40'));d.append(row)}root.append(d)};
 if(progress<TOTAL)section('Nhiệm vụ hiện tại',[progress],true);
 if(progress)section('Đã hoàn thành',Array.from({length:progress},(_,i)=>i),false);
 if(progress+1<TOTAL)section('Chưa mở',Array.from({length:TOTAL-progress-1},(_,i)=>i+progress+1),false);
 root.append(button40('Sổ thành tựu',showAchievements21));
 root.append(text40('p','Bí ẩn ngoài trời: '+(+mystery.grove + +mystery.spring+countSecrets16()+Number(time17.prize)+Number(mill18.prize))+'/6 · Kỷ vật '+(mystery.prizes.filter(Boolean).length+countPrizes16()+Number(time17.prize)+Number(mill18.prize))+'/6'));
}
function installUI40(){
 const modal=$('modal'),panel=modal.querySelector('.panel'),head=document.createElement('div');head.className='panel-head40';head.append($('mt'),$('close'));panel.prepend(head);$('close').setAttribute('aria-label','Đóng');$('close').title='Đóng';
 const originalNotice=notice;
 notice=function(title,msg,kind='notice'){modal.dataset.page=kind;$('extra').className='';originalNotice(title,msg,kind);$('close').setAttribute('aria-label',kind==='timeout'?'Đóng và thử lại':'Đóng');if(kind==='menu')arrangeMenu40()};
 journal=journal40;$('journal').onclick=journal40;$('menu').onclick=()=>notice('Cài đặt','','menu');
 modal.setAttribute('role','dialog');modal.setAttribute('aria-modal','true');modal.setAttribute('aria-labelledby','mt');
 weather=false;
}

function trialMenu41(){
 notice('Vượt màn','Chọn thử thách. Tiến trình Khám phá được giữ nguyên.');$('modal').dataset.page='trials';
 const root=$('extra');root.className='stack40';const g=group40(root,'Thử thách · '+trial41.unlocked+'/'+trialLevels41.length);
 for(const [i,l] of trialLevels41.entries()){const b=button40(String(i+1).padStart(2,'0')+' · '+l.name,()=>enterTrial41(i));b.setAttribute('aria-label',String(i+1).padStart(2,'0')+' · '+l.name);b.disabled=i>trial41.unlocked;const stat=trial41.best[i];b.append(text40('small',(l.long?'Màn dài · ':'')+(stat&&Number.isFinite(stat.seconds)?'Kỷ lục '+stat.seconds.toFixed(2)+' giây · '+stat.deaths+' lần thất bại':i>trial41.unlocked?'Chưa mở':'Chưa có kỷ lục')));g.append(b)}
 root.append(text40('p','Trái / phải · Nhảy. Thất bại hồi sinh tại điểm gần nhất đã kích hoạt; nếu chưa có, trở về đầu màn. Tổng số lần thất bại: '+trial41.totalDeaths),button40('Quay lại cài đặt',()=>notice('Cài đặt','','menu')));
}
