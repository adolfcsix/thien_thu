/* PARADOX: independent side-view challenge mode. Uses the original TUT atlas. */
const trialLevels41=[
 {name:'Sàn không đáng tin',width:2350,gaps:[[290,390],[570,660],[1190,1305],[1815,1935]],collapse:[{x:445,w:100,trigger:415}],spikes:[{x:725,w:44,trigger:680}],checkpoints:[1010],landing:[{start:1110,end:1195,min:1305,max:1460}],moving:[{x:1550,range:42,w:30,trigger:1490,period:2.4}],exit:2275,long:true},
 {name:'Cửa chạy trốn',width:2350,gaps:[[245,330],[495,585],[1150,1260],[1810,1930]],spikes:[{x:390,w:40,trigger:355},{x:705,w:45,trigger:650}],decoys:[{x:1510,delay:.38}],exit:2275,fakeExit:2275,realExit:130,long:true},
 {name:'Đừng tin khoảng trống',width:2800,gaps:[[305,410],[625,720],[1125,1245],[1720,1840],[2240,2360]],collapse:[{x:460,w:90,trigger:430},{x:1450,w:70,trigger:1390}],spikes:[{x:770,w:42,trigger:735}],ceiling:[{x:405,w:45,trigger:380}],checkpoints:[1010,1970],falling:[{x:1360,trigger:1265},{x:2110,trigger:1990}],exit:2725,long:true},
 {name:'Trái thành phải',width:3100,gaps:[[260,340],[590,690],[1215,1335],[2085,2205],[2520,2640]],spikes:[{x:455,w:38,trigger:410},{x:780,w:38,trigger:735}],reverse:[360,545],checkpoints:[1000,1900],counter:[{start:1370,end:1660,x:1500},{start:2240,end:2470,x:2355}],landing:[{start:1130,end:1220,min:1335,max:1490},{start:2440,end:2525,min:2640,max:2800}],exit:3025,long:true},
 {name:'Bẫy của bẫy',width:3100,gaps:[[275,385],[590,710],[1180,1300],[1970,2090],[2600,2720]],collapse:[{x:455,w:85,trigger:420}],spikes:[{x:770,w:45,trigger:720}],ceiling:[{x:390,w:42,trigger:365}],decoys:[{x:1550,delay:.34},{x:2370,delay:.26}],fakeExit:3025,realExit:120,exit:3025,long:true},
 {name:'Đếm nhịp tuyệt vọng',width:2900,gaps:[[265,355],[590,690],[1170,1290],[1900,2020],[2460,2580]],spikes:[{x:440,w:45,trigger:390,period:2.1,on:1.15},{x:770,w:42,trigger:720,period:1.7,on:.9},{x:1480,w:45,trigger:1390,period:1.8,on:.98},{x:2190,w:38,trigger:2110,period:2.2,on:1.24}],checkpoints:[1010,1760],falling:[{x:1640,trigger:1510}],exit:2825,long:true},
 {name:'Cánh cửa có khóa',width:3100,gaps:[[275,375],[640,745],[1120,1240],[1850,1970],[2540,2660]],spikes:[{x:470,w:38,trigger:410}],key:550,exit:3025,fakeExit:3025,realExit:130,decoys:[{x:1510,delay:.35},{x:2300,delay:.27}],long:true},
 {name:'Thử thách liên hoàn',width:3050,gaps:[[245,335],[615,725],[1180,1300],[1920,2040],[2650,2770]],collapse:[{x:385,w:75,trigger:355}],spikes:[{x:770,w:45,trigger:730,period:1.85,on:1.1}],chain:[{trigger:1390,steps:[[1520,40,.26,.72],[1730,42,1.15,.82]]}],decoys:[{x:2320,delay:.35}],exit:2975,long:true},
 {name:'Thợ săn ký ức',width:3100,gaps:[[275,365],[620,720],[1210,1330],[1810,1930],[2450,2570]],moving:[{x:440,range:44,w:32,trigger:390,period:2.4},{x:1450,range:46,w:32,trigger:1360,period:2.1}],checkpoints:[1010,2050],pursuit:{start:1530,end:2050,speed:167},falling:[{x:2250,trigger:2110}],exit:3025,long:true},
 {name:'Không có đường tắt',width:2750,gaps:[[275,375],[640,745],[1200,1320],[2020,2140]],spikes:[{x:470,w:38,trigger:410}],key:550,exit:2675,doorRoute:[2675,135,2675],decoys:[{x:1690,delay:.35}],long:true},
 {name:'Đường hầm không có lối tắt',width:4400,gaps:[[290,390],[815,930],[1340,1455],[2050,2165],[2690,2805],[3450,3570],[3990,4095]],checkpoints:[1560,2900],falling:[{x:650,trigger:510},{x:1190,trigger:1030},{x:1790,trigger:1640},{x:2440,trigger:2280},{x:3200,trigger:3040},{x:3830,trigger:3660}],pursuit:{start:1850,end:2900,speed:178},reactive:[{x:1060,w:40,trigger:1000},{x:3740,w:38,trigger:3680}],exit:4325,long:true},
 {name:'Phản xạ phản bội',width:5600,gaps:[[285,395],[900,1025],[1570,1695],[2260,2380],[3000,3120],[3860,3980],[4630,4750],[5240,5360]],checkpoints:[1860,3680],landing:[{start:210,end:290,min:395,max:550},{start:820,end:910,min:1025,max:1195},{start:1490,end:1580,min:1695,max:1830},{start:2180,end:2270,min:2380,max:2550},{start:2920,end:3010,min:3120,max:3280},{start:3780,end:3870,min:3980,max:4120},{start:4550,end:4640,min:4750,max:4910},{start:5160,end:5250,min:5360,max:5490}],counter:[{start:1250,end:1480,x:1360},{start:3350,end:3610,x:3475}],pursuit:{start:2600,end:3680,speed:170},exit:5525,long:true},
 {name:'Những bậc đá biết nói dối',width:3600,gaps:[[300,650],[1000,1350],[1740,2090],[2480,2830],[3160,3280]],platforms:[{x:355,w:125,y:242},{x:515,w:115,y:195},{x:1055,w:125,y:245},{x:1215,w:115,y:195},{x:1795,w:125,y:242},{x:1955,w:115,y:195},{x:2535,w:125,y:245},{x:2695,w:115,y:195}],checkpoints:[790,2220],falling:[{x:1530,trigger:1390},{x:2970,trigger:2850}],exit:3525,long:true},
 {name:'Bầu trời dưới chân',width:4600,gaps:[[890,1070],[1350,1530],[2810,2990],[3270,3450]],gravityZones:[[700,1730],[2620,3650]],ceilingGaps:[[1100,1220],[1470,1590],[3030,3150],[3400,3520]],ceilingSpikes:[{x:920,w:40,trigger:850},{x:2840,w:40,trigger:2770}],spikes:[{x:2130,w:45,trigger:2050},{x:4050,w:45,trigger:3980}],checkpoints:[1950,3900],exit:4525,long:true},
 {name:'Ký ức không được quên',width:5800,gaps:[[1130,1250],[2520,2640],[3970,4090],[5190,5310]],checkpoints:[1450,2860,4350],memory:[{at:85,gates:[380,620,865],pattern:[1,0,1]},{at:1450,gates:[1690,1920,2160,2390],pattern:[0,1,0,1]},{at:2860,gates:[3110,3350,3590,3830],pattern:[1,1,0,1]},{at:4350,gates:[4600,4830,5050,5480],pattern:[0,1,1,0]}],exit:5725,long:true},
 {name:'Đường về của chiếc bóng',width:6300,gaps:[[430,550],[1140,1260],[1940,2060],[2750,2870],[3570,3690],[4390,4510],[5200,5320],[5890,6010]],checkpoints:[1510,3100,4750],shadow:[{start:680,end:1060},{start:2190,end:2680},{start:3850,end:4310},{start:5400,end:5800}],falling:[{x:1410,trigger:1340},{x:3330,trigger:3170},{x:5650,trigger:5575}],landing:[{start:2660,end:2755,min:2870,max:3010},{start:5110,end:5205,min:5320,max:5470}],exit:6225,long:true},
 {name:'Sàn đá không giữ lời',width:5150,gaps:[[330,650],[1150,1470],[1980,2300],[2800,3120],[3650,3970],[4480,4800]],platforms:[{x:420,w:150,y:242,travel:35,period:2.8},{x:1240,w:150,y:242,travel:42,period:2.6},{x:2070,w:150,y:242,travel:46,period:2.4},{x:2890,w:150,y:242,travel:48,period:2.3},{x:3740,w:150,y:242,travel:53,period:2.15},{x:4570,w:150,y:242,travel:56,period:2.0},{x:355,w:50,y:206,fake:true},{x:1175,w:50,y:206,fake:true},{x:2005,w:50,y:206,fake:true},{x:2825,w:50,y:206,fake:true},{x:3675,w:50,y:206,fake:true},{x:4505,w:50,y:206,fake:true}],exit:5075,long:true},
 {name:'Một bước, ba sai lầm',width:6900,gaps:[[620,735],[1510,1630],[2430,2550],[3340,3460],[4310,4430],[5280,5400],[6290,6410]],chain:[{trigger:310,steps:[[440,40,.25,.68],[795,40,1.65,.8]]},{trigger:1120,steps:[[1250,42,.22,.82],[1690,45,2.0,.85]]},{trigger:2090,steps:[[2220,42,.19,.88],[2620,45,1.85,.9]]},{trigger:3000,steps:[[3130,45,.16,.94],[3520,45,1.85,.95]]},{trigger:3960,steps:[[4090,46,.15,1],[4500,46,1.9,1]]},{trigger:4910,steps:[[5040,48,.13,1.08],[5470,48,1.95,1.1]]},{trigger:5900,steps:[[6030,48,.11,1.16],[6480,50,2.05,1.15]]}],exit:6825,long:true},
 {name:'Mê cung đổi lối',width:6350,gaps:[[730,840],[1700,1810],[2720,2840],[3730,3850],[4760,4880],[5810,5930]],maze:[{x:340,upper:true},{x:580,upper:false},{x:1290,upper:false},{x:1510,upper:true},{x:2260,upper:true},{x:2500,upper:false},{x:3250,upper:false},{x:3500,upper:true},{x:4260,upper:true},{x:4500,upper:false},{x:5210,upper:false},{x:5430,upper:true},{x:5650,upper:false}],exit:6275,long:true},
 {name:'Mặt đất phản bội',width:7350,gaps:[[840,960],[1840,1960],[2820,2940],[3820,3940],[4820,4940],[5820,5940],[6820,6940]],shift:[{trigger:350,x:510,w:105,delay:.25},{trigger:1350,x:1510,w:110,delay:.23},{trigger:2330,x:2490,w:115,delay:.21},{trigger:3330,x:3490,w:120,delay:.19},{trigger:4330,x:4490,w:125,delay:.17},{trigger:5330,x:5490,w:130,delay:.15},{trigger:6330,x:6490,w:135,delay:.13}],chain:[{trigger:600,steps:[[1020,36,1.75,.8]]},{trigger:1600,steps:[[2020,38,1.7,.85]]},{trigger:2580,steps:[[3000,40,1.65,.9]]},{trigger:3580,steps:[[4000,42,1.6,.95]]},{trigger:4580,steps:[[5000,44,1.55,1]]},{trigger:5580,steps:[[6000,46,1.5,1.05]]},{trigger:6580,steps:[[7000,48,1.45,1.1]]}],exit:7275,long:true},
 {name:'Thang máy không chờ ai',width:5900,gaps:[[350,680],[1250,1580],[2160,2490],[3070,3400],[3980,4310],[4890,5220]],platforms:[{x:445,w:150,y:242,travel:25,lift:18,period:3.0},{x:1345,w:150,y:242,travel:29,lift:22,period:2.8},{x:2255,w:145,y:242,travel:32,lift:26,period:2.65},{x:3165,w:140,y:242,travel:35,lift:29,period:2.5},{x:4075,w:135,y:242,travel:38,lift:32,period:2.35},{x:4985,w:130,y:242,travel:42,lift:35,period:2.2}],exit:5825,long:true},
 {name:'Đừng tin cánh cửa',width:7600,gaps:[[680,800],[1660,1780],[2660,2780],[3660,3780],[4660,4780],[5660,5780],[6660,6780]],decoys:[{x:460,delay:.42},{x:1460,delay:.39},{x:2460,delay:.36},{x:3460,delay:.33},{x:4460,delay:.30},{x:5460,delay:.27},{x:6460,delay:.24},{x:7170,delay:.21}],exit:7525,long:true},
 {name:'Hành lang không có quy tắc duy nhất',width:7400,gaps:[[730,840],[1660,1780],[2820,2940],[3520,3635],[4760,4880],[5350,5680],[7100,7220]],maze:[{x:340,upper:true},{x:6320,upper:false},{x:6570,upper:true}],decoys:[{x:1300,delay:.32},{x:6880,delay:.19}],shift:[{trigger:2330,x:2490,w:120,delay:.19}],chain:[{trigger:3210,steps:[[3340,40,.25,.68],[3695,40,1.65,.8]]}],shadow:[{start:4300,end:4660}],platforms:[{x:5445,w:150,y:242,travel:28,lift:20,period:2.7}],exit:7325,long:true},
 {name:'Cỗ máy quét ký ức',width:7200,gaps:[[750,865],[1750,1865],[2750,2865],[3750,3870],[4750,4870],[5750,5875],[6750,6875]],sweep:[{trigger:270,x:570,speed:-185,delay:.32,high:false},{trigger:1270,x:1570,speed:-205,delay:.28,high:true},{trigger:2270,x:2570,speed:-220,delay:.26,high:false},{trigger:3270,x:3570,speed:-235,delay:.24,high:true},{trigger:4270,x:4570,speed:-250,delay:.22,high:false},{trigger:5270,x:5570,speed:-265,delay:.20,high:true},{trigger:6270,x:6570,speed:-280,delay:.18,high:false}],exit:7125,long:true},
 {name:'Đừng dừng lại, đừng vội nhảy',width:6400,gaps:[[760,875],[1760,1875],[2760,2890],[3760,3880],[4760,4880],[5760,5890]],pressure:[{start:300,end:650,x:480,mode:'stop',delay:.24},{start:1300,end:1650,x:1480,mode:'jump',delay:.20},{start:2300,end:2650,x:2480,mode:'stop',delay:.18},{start:3300,end:3650,x:3480,mode:'jump',delay:.16},{start:4300,end:4650,x:4480,mode:'stop',delay:.14},{start:5300,end:5650,x:5480,mode:'jump',delay:.12}],exit:6325,long:true},
 {name:'Đồng hồ cát ngược',width:6800,gaps:[[800,915],[1800,1915],[2800,2920],[3800,3920],[4800,4925],[5800,5925]],pulse:[{start:270,end:620,x:440,w:42,delay:.30,period:1.5,on:.56},{start:1270,end:1620,x:1440,w:44,delay:.28,period:1.42,on:.61},{start:2270,end:2620,x:2440,w:46,delay:.26,period:1.36,on:.64},{start:3270,end:3620,x:3440,w:48,delay:.24,period:1.30,on:.68},{start:4270,end:4620,x:4440,w:50,delay:.22,period:1.25,on:.70},{start:5270,end:5620,x:5440,w:52,delay:.20,period:1.20,on:.72}],exit:6725,long:true},
 {name:'Dòng chảy chống lại bạn',width:7400,gaps:[[750,875],[1750,1875],[2750,2880],[3750,3880],[4750,4885],[5750,5885],[6750,6890]],belts:[{start:290,end:680,speed:70},{start:1290,end:1680,speed:-95},{start:2290,end:2680,speed:105},{start:3290,end:3680,speed:-125},{start:4290,end:4680,speed:130},{start:5290,end:5680,speed:-150},{start:6290,end:6680,speed:160}],spikes:[{x:540,w:38,trigger:450},{x:1540,w:40,trigger:1450},{x:2540,w:40,trigger:2450},{x:3540,w:42,trigger:3450},{x:4540,w:42,trigger:4450},{x:5540,w:44,trigger:5450},{x:6540,w:44,trigger:6450}],exit:7325,long:true},
 {name:'Cầu chỉ tồn tại trong chốc lát',width:6900,gaps:[[540,890],[1540,1890],[2540,2890],[3540,3890],[4540,4890],[5540,5890]],bridges:[{gap:0,x:465,hold:.30,duration:2.35},{gap:1,x:1465,hold:.35,duration:2.23},{gap:2,x:2465,hold:.40,duration:2.11},{gap:3,x:3465,hold:.45,duration:1.99},{gap:4,x:4465,hold:.50,duration:1.87},{gap:5,x:5465,hold:.55,duration:1.75}],exit:6825,long:true},
 {name:'Gió không đi cùng hướng',width:7600,gaps:[[600,745],[1600,1710],[2600,2755],[3600,3710],[4600,4760],[5600,5700],[6600,6770]],winds:[{start:470,end:810,speed:75},{start:1470,end:1775,speed:-85},{start:2470,end:2820,speed:95},{start:3470,end:3780,speed:-95},{start:4470,end:4820,speed:115},{start:5470,end:5780,speed:-105},{start:6470,end:6830,speed:135}],exit:7525,long:true},
 {name:'Nghịch lý cuối đường hầm',width:9200,gaps:[[750,865],[1540,1890],[2600,2710],[3520,3635],[4750,4880],[5350,5680],[6600,6745],[7540,7890],[8750,8875]],maze:[{x:340,upper:true},{x:8260,upper:false},{x:8530,upper:true}],bridges:[{gap:1,x:1465,hold:.4,duration:2.1},{gap:7,x:7465,hold:.55,duration:1.75}],winds:[{start:2470,end:2780,speed:-85},{start:6470,end:6820,speed:95}],chain:[{trigger:3210,steps:[[3340,40,.25,.68],[3695,40,1.65,.8]]}],belts:[{start:4290,end:4680,speed:-105}],spikes:[{x:4540,w:42,trigger:4450}],platforms:[{x:5445,w:150,y:242,travel:28,lift:20,period:2.7}],decoys:[{x:6250,delay:.24},{x:8590,delay:.20}],exit:9125,long:true}
];
const sectorStarts44=[[85,1010,1700],[85,1000,1710],[85,1010,1970],[85,1000,1900],[85,1010,1850,2500],[85,1010,1760],[85,980,1790,2450],[85,980,1810,2520],[85,1010,2050],[85,1000,1900],[85,950,1560,2250,2900,3650],[85,1100,1900,3680,4120,4900,5400],[85,790,1500,2220,2950],[85,1950,2620,3900],[85,1450,2860,4350],[85,1510,3100,4750],[85,900,1730,2550,3400,4250],[85,960,1870,2800,3770,4730,5700],[85,1050,2050,3050,4050,5050],[85,1140,2140,3140,4140,5140,6140],[85,960,1860,2770,3680,4590],[85,1000,2000,3000,4000,5000,6000,7000],[85,1000,2000,3000,4000,5000,6000],[85,1000,2000,3000,4000,5000,6000],[85,1000,2000,3000,4000,5000],[85,1000,2000,3000,4000,5000],[85,1000,2000,3000,4000,5000,6000],[85,1000,2000,3000,4000,5000],[85,1000,2000,3000,4000,5000,6000],[85,1000,2000,3000,4000,5000,6000,7000,8000]];
function respawnIndex44(n){return n<6?-1:Math.floor((n-1)/2)}
for(const [i,l] of trialLevels41.entries()){
 l.sectors=sectorStarts44[i];delete l.checkpoint;
 const k=respawnIndex44(l.sectors.length);l.checkpoints=k<0?[]:[l.sectors[k]];
}
const trial41={active:false,level:0,unlocked:0,deaths:0,totalDeaths:0,clock:0,elapsed:0,checkpoint:0,best:{},keyFound:false,doorStep:0,reverseOn:false,frameCount:0,lastDraw:0,drawCost:0,drawBudget:0,variant:0,fallTimers:{},reactiveTimers:{},landingTimers:{},counterTimers:{},lastMove:0,gravity:1,memoryPassed:new Set(),memoryPart:0,sector:0,ride:-1,fakeSince:{},bridgeHold:[],bridgeUntil:[],bridgeOpen:[],pulseTimers:[],pressureTimers:[],sweepTimers:[],decoyTimers:[],chainTimers:[],shiftTimers:[],shiftOpen:[],mazePassed:0,mazeFlash:0,terrainVersion:0,terrainCache:null,shadowTrack:[],shadowSegment:-1,shadowNext:0,shadowHead:0,chaseX:null,jumps:0,prevX:85,prevY:310,prevWalk:0,prevPoseTime:0,prevVisual69:null,stepSpeed68:0,visualSX:1,visualSY:1,visualLean:0,renderTime:0,poseTime:0,airTime:0,landTime:1,landImpact:0,launchTime:1,camX:0,x:85,y:310,vx:0,vy:0,ground:false,coyote:0,jumpBuffer:0,dir:'E',walk:0,trapClock:[],collapsed:[],doorMoved:false,finished:false,acc:0,last:0,raf:0,keys:{},touch:new Map(),keyboard:new Set(),rate52:60,perfLoad52:0,perfCool52:0,perfBackoff67:1};
const trialW41=1000,trialH41=400,floor41=310,roof41=92;
let trialLayer41,trialCanvas41,trialCtx41,trialStatus41,trialTitle41,deathFX46=null;
try{const z=JSON.parse(localStorage.getItem('paradox-trials41')||'{}');trial41.unlocked=Math.min(trialLevels41.length,Math.max(0,Number(z.unlocked)||0));trial41.totalDeaths=Math.max(0,Number(z.deaths)||0);if(z.best&&typeof z.best==='object')trial41.best=z.best}catch{}
function saveTrial41(){try{localStorage.setItem('paradox-trials41',JSON.stringify({unlocked:trial41.unlocked,deaths:trial41.totalDeaths,best:trial41.best}))}catch{}}
function resetTrial41(i=trial41.level,keepCheckpoint=false){
 deathFX46=null;const t=trial41;t.slipTime=1;t.slipKind='';t.level=Math.max(0,Math.min(trialLevels41.length-1,i));if(!keepCheckpoint){t.checkpoint=0;t.elapsed=0;t.deaths=0}t.x=t.checkpoint||85;t.y=floor41;t.vx=0;t.vy=0;t.ground=true;t.coyote=.09;t.jumpBuffer=0;t.clock=0;t.dir='E';t.walk=0;t.trapClock=[];t.collapsed=[];t.doorMoved=false;t.doorStep=0;t.keyFound=false;if(!keepCheckpoint)t.variant=0;t.fallTimers={};t.reactiveTimers={};t.landingTimers={};t.counterTimers={};t.lastMove=0;t.gravity=1;t.memoryPassed=new Set();t.memoryPart=Math.max(0,trialLevels41[t.level].memory?.findIndex(a=>a.at===(t.checkpoint||85))??0);t.sector=Math.max(0,trialLevels41[t.level].sectors.indexOf(t.checkpoint||85));t.ride=-1;t.fakeSince={};t.bridgeHold=[];t.bridgeUntil=[];t.bridgeOpen=[];t.pulseTimers=[];t.pressureTimers=[];t.sweepTimers=[];t.decoyTimers=[];t.chainTimers=[];t.shiftTimers=[];t.shiftOpen=[];t.mazePassed=(trialLevels41[t.level].maze||[]).filter(a=>a.x<t.x).length;t.mazeFlash=0;t.terrainVersion=0;t.terrainCache=null;t.shadowTrack=[];t.shadowSegment=-1;t.shadowNext=0;t.shadowHead=0;t.chaseX=null;t.jumps=0;t.prevX=t.x;t.prevY=t.y;t.prevWalk=0;t.prevPoseTime=0;t.prevVisual69=null;t.stepSpeed68=0;t.visualSX=1;t.visualSY=1;t.visualLean=0;t.renderTime=0;t.drawBudget=0;t.poseTime=0;t.airTime=0;t.landTime=1;t.landImpact=0;t.launchTime=1;t.camX=Math.max(0,t.x-280);t.reverseOn=false;t.finished=false;t.acc=0;t.last=0;t.lastDraw=0;t.keys={};t.touch.clear();t.keyboard.clear();trialLayer41.querySelector('[data-trial=next]').hidden=true;trialTitle41.textContent=String(t.level+1).padStart(2,'0')+' · '+trialLevels41[t.level].name;syncTrial41();
}
function syncTrial41(){const l=trialLevels41[trial41.level],part=trial41.sector+1;trialStatus41.textContent='Thất bại '+trial41.deaths+' · Hoàn thành '+trial41.unlocked+'/'+trialLevels41.length+(l.sectors.length>1?' · Chặng '+part+'/'+l.sectors.length:'')+(trial41.checkpoint?' · Đã lưu điểm hồi sinh':'')}
const deathTypes46={void:{duration:.18,label:'Rơi vực'},collapse:{duration:.18,label:'Sàn sập'},crush:{duration:.28,label:'Vật thể đè'},spike:{duration:.22,label:'Trúng bẫy'},pursuit:{duration:.24,label:'Bị đuổi kịp'},memory:{duration:.20,label:'Sai quy luật'},shadow:{duration:.24,label:'Dư ảnh bắt kịp'},roof:{duration:.18,label:'Rơi khỏi trần'},retry:{duration:.18,label:'Thử lại'}};
function dieTrial41(kind='retry'){
 const t=trial41,type=deathTypes46[kind]||deathTypes46.retry;
 // Preserve the collision frame; reset the simulation immediately, but hold presentation briefly.
 const snap={...t,prevX:t.x,prevY:t.y,prevWalk:t.walk,prevPoseTime:t.poseTime};
 t.deaths++;t.totalDeaths++;saveTrial41();resetTrial41(t.level,true);
 deathFX46={kind,scene:snap,elapsed:0,last:null,lastPaint:null,duration:type.duration};trialTitle41.textContent=type.label;
}
function finishDeath46(){deathFX46=null;const t=trial41;t.last=0;t.acc=0;t.drawBudget=0;t.renderTime=0;t.keys={};t.touch.clear();t.keyboard.clear();t.jumpBuffer=0;trialTitle41.textContent=String(t.level+1).padStart(2,'0')+' · '+trialLevels41[t.level].name;syncTrial41()}
function winTrial41(){const t=trial41;t.finished=true;clearTrialInput52();t.unlocked=Math.max(t.unlocked,t.level+1);let seconds=Math.round(t.elapsed*100)/100;let old=t.best[t.level];if(!old||seconds<old.seconds)t.best[t.level]={seconds,deaths:t.deaths};saveTrial41();syncTrial41();trialTitle41.textContent=t.level===trialLevels41.length-1?'Đã vượt toàn bộ thử thách':'Đã vượt màn '+(t.level+1);trialLayer41.querySelector('[data-trial=next]').hidden=false}
function solidTrial41(x,l){return !terrain47(l,trial41).some(([a,b])=>x>a&&x<b)}
function trialInput41(key,down){if(!trial41.active||trial41.finished)return;const t=trial41;if(key==='jump'&&down&&!t.keys.jump)t.jumpBuffer=.12;t.keys[key]=down}
function spikeActive41(a,t){return t.x>a.trigger&&(!a.period||t.clock%a.period<a.on)}
function movingX41(a,t){return a.x+Math.sin(t.clock*2*Math.PI/a.period)*a.range}
function exitTrial41(l,t){return l.doorRoute?l.doorRoute[t.doorStep]:t.doorMoved?l.realExit:l.exit}
function worldWidth41(l){return l.width||trialW41}
function fallX41(a,t){return a.x+[-28,0,28][t.variant]}
function fallAge41(a,t,i){return t.fallTimers[i]===undefined?-1:t.clock-t.fallTimers[i]}
function reactiveOn41(a,t,i){const at=t.reactiveTimers[i];return at!==undefined&&t.clock-at>.20&&t.clock-at<.95}
function landingState41(a,t,i){const z=t.landingTimers[i];if(!z)return null;const age=t.clock-z.at;return age>1.12?null:{x:z.x,age,live:age>=.64&&age<1.12}}
function counterState41(a,t,i){const z=t.counterTimers[i];if(!z)return null;const age=t.clock-z.at;return age>1.05?null:{x:z.x,age,live:age>.27&&age<1.05}}
function gravityAt41(l,x){return (l.gravityZones||[]).some(([a,b])=>x>=a&&x<b)?-1:1}
function solidRoof41(l,x){return !(l.ceilingGaps||[]).some(([a,b])=>x>a&&x<b)}
function memorySection41(l,t){return l.memory?.[t.memoryPart]}
function checkMemory41(l,t,oldX){
 const sec=memorySection41(l,t);if(!sec)return true;
 for(let i=0;i<sec.gates.length;i++){let x=sec.gates[i];if(oldX<x&&t.x>=x&&!t.memoryPassed.has(x)){const jump=t.y<floor41-24;if(jump!==Boolean(sec.pattern[i]))return false;t.memoryPassed.add(x)}}return true
}
function tickShadow41(l,t){
 const index=(l.shadow||[]).findIndex(a=>t.x>=a.start&&t.x<a.end);
 if(index!==t.shadowSegment){t.shadowSegment=index;t.shadowTrack=[];t.shadowHead=0;t.shadowNext=t.clock}
 if(index<0)return true;
 if(t.clock>=t.shadowNext){t.shadowTrack.push({x:t.x,y:t.y,at:t.clock});t.shadowNext=t.clock+1/15}
 while(t.shadowHead+1<t.shadowTrack.length&&t.shadowTrack[t.shadowHead+1].at<=t.clock-.85)t.shadowHead++;
 const ghost=t.shadowTrack[t.shadowHead];
 if(t.shadowHead>24){t.shadowTrack.splice(0,t.shadowHead);t.shadowHead=0}
 return !(ghost&&t.clock-ghost.at>=.85&&Math.abs(t.x-ghost.x)<24&&Math.abs(t.y-ghost.y)<40)
}
function platformX45(a,clock){return a.travel?a.x+a.travel*Math.sin(clock*2*Math.PI/(a.period||1)):a.x}
function platformY50(a,clock){return a.lift?a.y+a.lift*Math.sin(clock*2*Math.PI/(a.period||1)+Math.PI/2):a.y}
function platformGone45(a,t,i){return a.fake&&t.fakeSince[i]!==undefined&&t.clock-t.fakeSince[i]>=.22}
function chainAge47(t,i){return t.chainTimers[i]===undefined?-1:t.clock-t.chainTimers[i]}
function chainLive47(age,step){return age>=step[2]&&age<step[2]+step[3]}
function tickChain47(l,t){for(const [i,a] of (l.chain||[]).entries()){if(t.x>=a.trigger&&t.chainTimers[i]===undefined)t.chainTimers[i]=t.clock;const age=chainAge47(t,i);if(age<0)continue;for(const step of a.steps){const [x,w]=step;if(chainLive47(age,step)&&t.x>x-10&&t.x<x+w+10&&t.y>floor41-26&&t.y<floor41+10)return false}}return true}
function terrain47(l,t){if(t.terrainCache?.version===t.terrainVersion)return t.terrainCache.gaps;const gaps=[...l.gaps.filter((_,i)=>!t.bridgeOpen[i]),...(l.collapse||[]).filter((a,i)=>t.collapsed[i]).map(a=>[a.x,a.x+a.w]),...(l.shift||[]).filter((a,i)=>t.shiftOpen[i]).map(a=>[a.x,a.x+a.w])].sort((a,b)=>a[0]-b[0]);t.terrainCache={version:t.terrainVersion,gaps};return gaps}
function mazeMove48(l,t,oldX,nx,ny,dt){
 t.mazeFlash=Math.max(0,t.mazeFlash-dt);
 const gate=l.maze?.[t.mazePassed];if(!gate)return nx;
 if(oldX<=gate.x&&nx>=gate.x){
  const pass=gate.upper?ny<=235:ny>=285;
  if(!pass){t.mazeFlash=.12;return gate.x-1}
  t.mazePassed++;t.mazeFlash=.18;
 }
 return nx
}
function tickShift49(l,t){for(const [i,a] of (l.shift||[]).entries()){if(t.x>=a.trigger&&t.shiftTimers[i]===undefined)t.shiftTimers[i]=t.clock;if(!t.shiftOpen[i]&&t.shiftTimers[i]!==undefined&&t.clock-t.shiftTimers[i]>=a.delay){t.shiftOpen[i]=true;t.terrainVersion++}}}
function decoyAge51(t,i){return t.decoyTimers[i]===undefined?-1:t.clock-t.decoyTimers[i]}
function tickDecoy51(l,t){
 for(const [i,a] of (l.decoys||[]).entries()){
  if(t.decoyTimers[i]===undefined&&Math.abs(t.x-a.x)<22&&t.ground)t.decoyTimers[i]=t.clock;
  const age=decoyAge51(t,i);
  if(age>=a.delay&&age<a.delay+.55&&Math.abs(t.x-a.x)<35&&t.y>floor41-90&&t.y<floor41+8)return false;
 }return true
}
// A blade traverses a fixed lane once per activation; high and low blades require opposite responses.
function sweepAge53(t,i){return t.sweepTimers[i]===undefined?-1:t.clock-t.sweepTimers[i]}
function sweepX53(a,age){return a.x+a.speed*Math.max(0,age-a.delay)}
function sweepLive53(a,age){return age>=a.delay&&age<a.delay+1.45}
function tickSweep53(l,t){
 if(!l.sweep)return true;
 for(let i=0;i<l.sweep.length;i++){
  const a=l.sweep[i];if(t.x>=a.trigger&&t.sweepTimers[i]===undefined)t.sweepTimers[i]=t.clock;
  const age=sweepAge53(t,i);if(!sweepLive53(a,age))continue;
  const x=sweepX53(a,age),top=a.high?floor41-155:floor41-31,bottom=a.high?floor41-88:floor41;
  if(Math.abs(t.x-x)<26&&t.y>top&&t.y-48<bottom)return false
 }return true
}
function pressureState54(a,t,i){
 const at=t.pressureTimers[i];if(at===undefined)return null;
 const age=t.clock-at;return age>=a.delay+.62?null:{age,live:age>=a.delay}
}
function tickPressure54(l,t){
 if(!l.pressure)return true;
 for(let i=0;i<l.pressure.length;i++){
  const a=l.pressure[i];
  if(t.x>=a.start&&t.x<=a.end&&t.pressureTimers[i]===undefined&&((a.mode==='stop'&&t.ground&&Math.abs(t.vx)<1)||(a.mode==='jump'&&t.launchTime<.11)))t.pressureTimers[i]=t.clock;
  const z=pressureState54(a,t,i);if(z?.live&&t.x>=a.start&&t.x<=a.end)return false
 }return true
}
function pulseState55(a,t,i){const at=t.pulseTimers[i];if(at===undefined)return null;const age=t.clock-at-a.delay;if(age<0)return {live:false,warn:true};const phase=age%a.period;return {live:phase<a.on,warn:phase>=a.period-.16}}
function tickPulse55(l,t){
 if(!l.pulse)return true;
 for(let i=0;i<l.pulse.length;i++){
  const a=l.pulse[i];if(t.x>=a.start&&t.x<=a.end&&t.pulseTimers[i]===undefined)t.pulseTimers[i]=t.clock;
  const z=pulseState55(a,t,i);if(z?.live&&t.x>a.x-10&&t.x<a.x+a.w+10&&t.y>floor41-26&&t.y<floor41+10)return false
 }return true
}
function beltSpeed56(l,t){
 if(!t.ground||t.gravity<0||t.ride>=0||!l.belts)return 0;
 for(const a of l.belts)if(t.x>=a.start&&t.x<a.end)return a.speed;return 0
}
function tickBridge57(l,t,dt){
 if(!l.bridges)return;
 for(let i=0;i<l.bridges.length;i++){
  const a=l.bridges[i],on=t.ground&&Math.abs(t.x-a.x)<20&&Math.abs(t.vx)<1;
  t.bridgeHold[i]=on?Math.min(a.hold,(t.bridgeHold[i]||0)+dt):0;
  if(on&&t.bridgeHold[i]>=a.hold&&!t.bridgeOpen[a.gap])t.bridgeUntil[i]=t.clock+a.duration;
  const open=t.clock<(t.bridgeUntil[i]||0);
  if(open!==!!t.bridgeOpen[a.gap]){t.bridgeOpen[a.gap]=open;t.terrainVersion++}
 }
}
function windSpeed58(l,t){
 if(t.ground||!l.winds)return 0;
 for(const a of l.winds)if(t.x>=a.start&&t.x<a.end)return a.speed;return 0
}
function collapseUnder58(l,t,x){
 for(let i=0;i<(l.collapse||[]).length;i++){const a=l.collapse[i];if(t.collapsed[i]&&x>a.x&&x<a.x+a.w)return true}
 for(let i=0;i<(l.shift||[]).length;i++){const a=l.shift[i];if(t.shiftOpen[i]&&x>a.x&&x<a.x+a.w)return true}
 for(let i=0;i<(l.bridges||[]).length;i++){const a=l.bridges[i],gap=l.gaps[a.gap];if(t.bridgeUntil[i]!==undefined&&!t.bridgeOpen[a.gap]&&x>gap[0]&&x<gap[1])return true}
 return false
}
const emptyTrial59=Object.freeze([]);
function tickTrial41(dt=1/60){
 const t=trial41;if(t.finished)return;const l=trialLevels41[t.level];t.prevX=t.x;t.prevY=t.y;t.prevWalk=t.walk;t.prevPoseTime=t.poseTime;capturePose69(t);t.clock+=dt;t.elapsed+=dt;t.poseTime+=dt;t.launchTime+=dt;t.landTime+=dt;t.slipTime=(t.slipTime??1)+dt;const wasGround=t.ground,impact=t.vy*t.gravity;
 let d=Number(!!t.keys.right)-Number(!!t.keys.left);if(l.reverse){if(!t.reverseOn&&t.x>=l.reverse[0]&&t.x<l.reverse[1])t.reverseOn=true;if(t.reverseOn&&t.x>l.reverse[1]+14)t.reverseOn=false;if(t.reverseOn)d=-d;}
 if(d&&t.lastMove&&d!==t.lastMove){for(const [i,a] of (l.counter||emptyTrial59).entries())if(t.x>=a.start&&t.x<=a.end&&!t.counterTimers[i])t.counterTimers[i]={at:t.clock,x:Math.max(a.start+18,Math.min(a.end-18,t.x+d*54))}}if(d)t.lastMove=d;
 t.vx=d*245;if(d)t.dir=d>0?'E':'W';
 const gravity=gravityAt41(l,t.x);if(gravity!==t.gravity){t.gravity=gravity;t.vy=0;t.ground=false;t.coyote=0;t.jumpBuffer=0}if(t.ground)t.coyote=.09;else t.coyote=Math.max(0,t.coyote-dt);
 if(t.jumpBuffer>0&&t.coyote>0){t.vy=-580*t.gravity;t.ground=false;t.coyote=0;t.jumpBuffer=0;t.jumps++;t.launchTime=0;t.airTime=0;t.landTime=1;t.slipTime=1;t.slipKind='';for(const [i,a] of (l.reactive||emptyTrial59).entries())if(t.x>a.trigger-150&&t.x<a.x+60&&t.reactiveTimers[i]===undefined)t.reactiveTimers[i]=t.clock;for(const [i,a] of (l.landing||emptyTrial59).entries())if(t.x>=a.start&&t.x<=a.end&&!t.landingTimers[i])t.landingTimers[i]={at:t.clock,x:Math.max(a.min,Math.min(a.max,t.x+(d||1)*190+(t.variant-1)*25))}}
 t.jumpBuffer=Math.max(0,t.jumpBuffer-dt);
 const belt=beltSpeed56(l,t),wind=windSpeed58(l,t);
 const oldX=t.x,rideIndex=t.ride,ride=(l.platforms||emptyTrial59)[rideIndex],riding=t.ground&&ride&&!platformGone45(ride,t,rideIndex),carry=riding?platformX45(ride,t.clock)-platformX45(ride,t.clock-dt):0,carryY=riding?platformY50(ride,t.clock)-platformY50(ride,t.clock-dt):0;t.ride=-1;let nx=Math.max(20,Math.min(worldWidth41(l)-20,t.x+(t.vx+belt+wind)*dt+carry)),ny=t.y+t.vy*dt+carryY;t.vy+=1480*dt*t.gravity;
 if(t.gravity<0){if(t.vy<=0&&t.y>=roof41&&ny<=roof41&&solidRoof41(l,nx)){ny=roof41;t.vy=0;t.ground=true}else t.ground=false}else if(t.vy>=0){let top=Infinity,platform=-1;for(const [i,a] of (l.platforms||emptyTrial59).entries()){const x=platformX45(a,t.clock),y=platformY50(a,t.clock),oldY=platformY50(a,t.clock-dt);if(!platformGone45(a,t,i)&&nx>x&&nx<x+a.w&&((riding&&rideIndex===i)||((t.y<=oldY+1)&&(ny>=y)))&&y<top){top=y;platform=i}}if(t.y<=floor41&&ny>=floor41&&solidTrial41(nx,l)&&floor41<top){top=floor41;platform=-1}if(Number.isFinite(top)){ny=top;t.vy=0;t.ground=true;t.ride=platform;if(platform>=0&&l.platforms[platform].fake&&t.fakeSince[platform]===undefined)t.fakeSince[platform]=t.clock}else t.ground=false}else t.ground=false;
 nx=mazeMove48(l,t,oldX,nx,ny,dt);t.x=nx;t.y=ny;
 // Advance foot cadence only by voluntary ground-relative travel, never by platform carry or blocked input.
 const stride=groundStride68(t,oldX,d,belt,wind,carry,dt);t.stepSpeed68=dt>0?stride/dt:0;t.walk+=stride;if(wasGround&&!t.ground&&t.launchTime>.095&&t.vy*t.gravity>=0){t.slipTime=0;t.slipKind=(ride?.fake&&platformGone45(ride,t,rideIndex)||collapseUnder58(l,t,nx))?'collapse':'void'}if(t.ground){t.slipTime=1;t.slipKind='';if(!wasGround&&impact>0){t.landTime=0;t.landImpact=Math.min(1,impact/580)}t.airTime=0}else t.airTime+=dt;
 if(!checkMemory41(l,t,oldX)){dieTrial41('memory');return}if(!tickShadow41(l,t)){dieTrial41('shadow');return}
 for(const [i,a] of (l.collapse||emptyTrial59).entries()){if(t.x>a.trigger&&t.trapClock[i]===undefined)t.trapClock[i]=t.clock;if(!t.collapsed[i]&&t.trapClock[i]!==undefined&&t.clock-t.trapClock[i]>.28){t.collapsed[i]=true;t.terrainVersion++}}
 tickShift49(l,t);tickBridge57(l,t,dt);if(!tickPulse55(l,t)){dieTrial41('spike');return}if(!tickPressure54(l,t)){dieTrial41('crush');return}if(!tickSweep53(l,t)){dieTrial41('crush');return}if(!tickDecoy51(l,t)){dieTrial41('crush');return}if(!tickChain47(l,t)){dieTrial41('spike');return}
 for(const a of l.spikes||emptyTrial59){if(spikeActive41(a,t)&&t.x>a.x-10&&t.x<a.x+a.w+10&&t.y>floor41-26&&t.y<floor41+10){dieTrial41('spike');return}}
 for(const a of l.ceiling||emptyTrial59){if(t.x>a.trigger&&t.x>a.x-10&&t.x<a.x+a.w+10&&t.y<floor41-72&&t.y>floor41-145){dieTrial41('crush');return}}
 for(const a of l.moving||emptyTrial59){if(t.x>a.trigger){const x=movingX41(a,t);if(t.x>x-10&&t.x<x+a.w+10&&t.y>floor41-26&&t.y<floor41+10){dieTrial41('spike');return}}}
 for(const [i,a] of (l.falling||emptyTrial59).entries()){
  if(t.x>a.trigger&&t.x<a.x+80&&t.fallTimers[i]===undefined)t.fallTimers[i]=t.clock;
  const age=fallAge41(a,t,i),x=fallX41(a,t);if(age>.72&&age<1.36&&Math.abs(t.x-x)<30&&t.y>floor41-110&&t.y<floor41+12){dieTrial41('crush');return}
 }
 for(const [i,a] of (l.reactive||emptyTrial59).entries())if(reactiveOn41(a,t,i)&&t.x>a.x-10&&t.x<a.x+a.w+10&&t.y>floor41-26&&t.y<floor41+10){dieTrial41('spike');return}
 for(const [i,a] of (l.landing||emptyTrial59).entries()){const z=landingState41(a,t,i);if(z?.live&&Math.abs(t.x-z.x)<23&&t.y>floor41-24&&t.y<floor41+10){dieTrial41('spike');return}}
 for(const [i,a] of (l.counter||emptyTrial59).entries()){const z=counterState41(a,t,i);if(z?.live&&Math.abs(t.x-z.x)<20&&t.y>floor41-36&&t.y<floor41+10){dieTrial41('spike');return}}
 if(l.pursuit){const a=l.pursuit;if(t.x>a.start&&t.x<a.end&&t.chaseX===null)t.chaseX=t.x-230;if(t.chaseX!==null){t.chaseX+=a.speed*dt;if(t.x>=a.end)t.chaseX=null;else if(t.x<t.chaseX+18){dieTrial41('pursuit');return}}}
 for(const a of l.ceilingSpikes||emptyTrial59)if(t.x>a.trigger&&t.x>a.x-10&&t.x<a.x+a.w+10&&t.y<roof41+26&&t.y>roof41-10){dieTrial41('spike');return}
 if(t.y>trialH41+80||t.y< -80){dieTrial41(t.gravity<0?'roof':t.slipKind==='collapse'?'collapse':'void');return}
 if(l.memory){const sec=memorySection41(l,t),next=l.memory[t.memoryPart+1]?.at;if(next&&t.x>=next){if(!sec||!sec.gates.every(x=>t.memoryPassed.has(x))){dieTrial41('memory');return}if(t.ground&&Math.abs(t.y-floor41)<1){t.memoryPart++;t.memoryPassed.clear()}else t.x=next-1}}
 else for(const point of l.checkpoints)if(t.ground&&Math.abs(t.y-floor41)<1&&Math.abs(t.x-point)<18&&point>t.checkpoint){t.checkpoint=point;syncTrial41()}
 const sector=l.memory?t.memoryPart:l.sectors.reduce((i,x,k)=>t.x>=x?k:i,0);if(sector!==t.sector){t.sector=sector;syncTrial41()}
 if(l.key&&t.ground&&Math.abs(t.x-l.key)<22)t.keyFound=true;
 const exit=exitTrial41(l,t);
 if(Math.abs(t.x-exit)<22&&t.ground){
  if(l.maze&&t.mazePassed<l.maze.length){trialTitle41.textContent='Chưa mở hết lối';return}
  if(l.memory&&(!memorySection41(l,t)?.gates.every(x=>t.memoryPassed.has(x))||t.memoryPart!==l.memory.length-1)){dieTrial41('memory');return}
  if(l.key&&!t.keyFound){trialTitle41.textContent='Cửa đã khóa';return}
  if(l.doorRoute&&t.doorStep<l.doorRoute.length-1){t.doorStep++;trialTitle41.textContent='Cánh cửa lại đổi vị trí…';return}
  if(l.fakeExit&&!t.doorMoved){t.doorMoved=true;trialTitle41.textContent='Cánh cửa không ở nơi bạn nghĩ…'}
  else winTrial41();
 }
}
// Decorative layers are generated once per biome, not once per frame.
let trialArt41=null;
function makeArt41(level){
 const biome=level>=10?2:level>=5?1:0;
 if(trialArt41?.biome===biome)return trialArt41;
 const p=[['#15282d','#233a3b','#40564e','#a59b76'],['#202b37','#34434b','#485b60','#a99a7d'],['#211f2e','#383344','#4b4b55','#b79b73']][biome];
 const canvas=(w,h)=>{const a=document.createElement('canvas');a.width=w;a.height=h;return a};
 const bg=canvas(768,400),b=bg.getContext('2d');
 const grad=b.createLinearGradient(0,0,0,400);grad.addColorStop(0,p[0]);grad.addColorStop(.62,p[1]);grad.addColorStop(1,'#101b21');b.fillStyle=grad;b.fillRect(0,0,768,400);
 for(let i=0;i<6;i++){const x=i*128;b.fillStyle='#121e2755';b.fillRect(x+9,0,14,310);b.fillRect(x+105,0,14,310);b.beginPath();b.moveTo(x+23,255);b.lineTo(x+23,104);b.quadraticCurveTo(x+64,20,x+105,104);b.lineTo(x+105,255);b.closePath();b.fill();b.strokeStyle='#9ca5a31b';b.lineWidth=2;b.stroke();b.fillStyle='#d2b78818';b.fillRect(x+59,109,10,58)}
 const mid=canvas(512,400),m=mid.getContext('2d');for(let i=0;i<4;i++){const x=i*128;m.fillStyle=p[1];m.fillRect(x,40,18,270);m.fillStyle='#0d19264d';m.fillRect(x+13,40,5,270);m.fillStyle='#c6b99a22';m.fillRect(x+1,40,3,270);m.strokeStyle='#9eae9c24';for(let y=85;y<310;y+=36){m.beginPath();m.moveTo(x,y);m.lineTo(x+18,y);m.stroke()}m.fillStyle='#88785d';m.fillRect(x-3,44,24,7);m.fillStyle='#161f27';m.fillRect(x-3,52,24,4)}
 const tile=canvas(160,90),q=tile.getContext('2d');q.fillStyle=p[2];q.fillRect(0,0,160,90);for(let r=0;r<3;r++)for(let j=-1;j<5;j++){const x=j*40+(r%2)*20,y=r*30+5;q.fillStyle=['#ffffff08','#10171e24','#e9d6a80c'][((j+r+9)%3)];q.fillRect(x+1,y+1,38,28);q.strokeStyle='#111d2866';q.strokeRect(x,y,40,30);q.fillStyle='#d9d2a41c';q.fillRect(x+2,y+2,36,2)}
 q.fillStyle='#17282d';q.fillRect(0,0,160,6);q.fillStyle=p[3];q.fillRect(0,0,160,3);q.fillStyle='#e0cda638';q.fillRect(0,3,160,1);
 return trialArt41={biome,bg,mid,tile};
}
function tiledTrial41(g,im,offset){const x=-((offset%im.width)+im.width)%im.width;for(let p=x;p<trialW41;p+=im.width)g.drawImage(im,p,0)}
function stoneTrial41(g,art,a,b,cam){const left=Math.max(a,cam-1),right=Math.min(b,cam+trialW41+1);if(right<=left)return;g.save();g.beginPath();g.rect(left,floor41,right-left,trialH41-floor41);g.clip();for(let x=Math.floor(left/160)*160;x<right;x+=160)g.drawImage(art.tile,x,floor41);g.restore();if(a>=cam&&a<=cam+trialW41){g.fillStyle='#19272e';g.fillRect(a,floor41+4,3,90)}if(b>=cam&&b<=cam+trialW41){g.fillStyle='#19272e';g.fillRect(b-3,floor41+4,3,90)}}
function spikeArt41(g,x,w,h=24){g.fillStyle='#302a31';g.fillRect(x,floor41-3,w,3);for(let i=0;i<w;i+=12){const b=Math.min(w-i,12);g.beginPath();g.moveTo(x+i,floor41);g.lineTo(x+i+b*.5,floor41-h);g.lineTo(x+i+b,floor41);g.closePath();g.fillStyle='#b77565';g.fill();g.beginPath();g.moveTo(x+i+b*.5,floor41-h);g.lineTo(x+i+b*.5,floor41-2);g.lineTo(x+i+b,floor41);g.closePath();g.fillStyle='#764a49';g.fill();g.strokeStyle='#e0b39b';g.lineWidth=.8;g.beginPath();g.moveTo(x+i+1,floor41-2);g.lineTo(x+i+b*.5,floor41-h+1);g.stroke()}}
function doorArt41(g,x,locked){const y=floor41-63;g.fillStyle='#1c252d';g.fillRect(x-24,y+14,48,49);g.beginPath();g.arc(x,y+16,24,Math.PI,0);g.fill();g.strokeStyle='#b69d75';g.lineWidth=3;g.stroke();g.strokeRect(x-22,y+16,44,47);g.fillStyle=locked?'#68515a':'#527e72';g.fillRect(x-16,y+21,32,41);g.fillStyle='#1d3439';g.fillRect(x-13,y+24,26,36);g.fillStyle=locked?'#e4b17e':'#9dd0a0';g.fillRect(x+8,y+42,4,4);g.fillStyle='#8f8167';g.fillRect(x-26,floor41-4,52,4)}
// Visual timing follows the simulation, never modifies collision or jump timing.
// The existing original TUT atlas remains the single source of character art.
function groundStride68(t,oldX,d,belt,wind,carry,dt){
 if(!t.ground||!d||dt<=0)return 0;
 return Math.max(0,Math.min(245*dt,((t.x-oldX)-(belt+wind)*dt-carry)*d));
}
function trialPose43(t,walk=t.walk,poseTime=t.poseTime){
 const dir=t.dir==='W'?'W':'E',run='run_'+dir+'_',idle='walk_'+dir+'_',moving=(t.ground?(t.stepSpeed68??Math.abs(t.vx)):Math.abs(t.vx))>1,vy=t.vy*t.gravity;
 let phase,frame,sx=1,sy=1,lean=0;
 if(t.ground){
  if(t.landTime<.085){phase='land';frame=idle+'0';const q=1-t.landTime/.085;sx=1+.065*q*t.landImpact;sy=1-.085*q*t.landImpact;lean=moving?2:0}
  else if(t.landTime<.17){phase='recover';frame=moving?run+'0':idle+'1';const q=1-(t.landTime-.085)/.085;sy=1+.025*q}
  else if(moving){phase='run';frame=run+Math.floor(walk/18)%4}
  else{phase='idle';frame=idle+Math.floor(poseTime*2)%2}
 }else if(t.slipTime<.13){phase=t.slipKind==='collapse'?'collapse':'slip';frame=run+'4';lean=12*(1-t.slipTime/.13);sx=1.02;sy=.98}
 else if(t.launchTime<.095){phase='push';frame=run+'4';const q=Math.sin(Math.PI*Math.min(1,t.launchTime/.095));sy=1+.045*q;sx=1-.025*q;lean=moving?4:0}
 else if(vy< -105){phase='rise';frame=run+'5';sy=1.035;lean=moving?3:0}
 else if(vy<105){phase='apex';frame=run+'5';sx=1.025;sy=.975;lean=moving?1.5:0}
 else{phase='fall';frame=vy>430?run+'4':run+'5';sy=1.02;lean=moving?1:0}
 return {phase,frame,sx,sy,lean:(dir==='W'?-1:1)*lean};
}
// Keep presentation on the same fixed-tick interval as position interpolation.
// Reuse a single small snapshot rather than allocate a new state object every tick.
function capturePose69(t){
 const v=t.prevVisual69||(t.prevVisual69={});
 v.dir=t.dir;v.ground=t.ground;v.gravity=t.gravity;v.vx=t.vx;v.vy=t.vy;v.stepSpeed68=t.stepSpeed68;
 v.landTime=t.landTime;v.landImpact=t.landImpact;v.launchTime=t.launchTime;v.slipTime=t.slipTime;v.slipKind=t.slipKind;
}
function renderPose69(t,v,alpha){
 const a=Math.max(0,Math.min(1,alpha)),old=t.prevVisual69;
 // A discrete state transition happens at the fixed tick boundary, not one frame early.
 return trialPose43(old&&a<1?old:t,v.walk,v.poseTime);
}
function renderPosition44(t,alpha=1){const a=Math.max(0,Math.min(1,alpha));return {x:t.prevX+(t.x-t.prevX)*a,y:t.prevY+(t.y-t.prevY)*a,walk:t.prevWalk+(t.walk-t.prevWalk)*a,poseTime:t.prevPoseTime+(t.poseTime-t.prevPoseTime)*a}}
function smoothPose44(t,p,dt){const k=1-Math.exp(-Math.max(0,Math.min(.1,dt))*25);t.visualSX+=(p.sx-t.visualSX)*k;t.visualSY+=(p.sy-t.visualSY)*k;t.visualLean+=(p.lean-t.visualLean)*k;return {sx:t.visualSX,sy:t.visualSY,lean:t.visualLean}}
function shadowSurface56(l,t,x,y){
 if(t.gravity<0)return solidRoof41(l,x)?roof41:null;
 let best=Infinity;
 if(!terrain47(l,t).some(([a,b])=>x>a&&x<b)&&y<=floor41+2)best=floor41;
 for(let i=0;i<(l.platforms||[]).length;i++){const a=l.platforms[i];if(platformGone45(a,t,i))continue;const px=platformX45(a,t.clock),py=platformY50(a,t.clock);if(x>=px&&x<=px+a.w&&y<=py+2&&py<best)best=py}
 return Number.isFinite(best)?best:null
}
function drawTutTrial43(g,t,alpha=1,dt=1/60){
 if(!pages.every(im=>im.complete&&im.naturalWidth))return;
 const v=renderPosition44(t,alpha),pose=renderPose69(t,v,alpha),soft=smoothPose44(t,pose,dt),visual=t.prevVisual69&&alpha<1?t.prevVisual69:t,flip=visual.gravity<0?-1:1;
 // Small grounded shadow and a bounded impact effect. No filter, no particle allocations.
 const surface=shadowSurface56(trialLevels41[t.level],t,v.x,v.y),dist=surface===null?Infinity:Math.abs(surface-v.y);
 if(dist<95){g.save();g.globalAlpha=.22*(1-dist/95);g.fillStyle='#101c22';g.beginPath();g.ellipse(v.x,surface,12*(1-dist/150),3,0,0,Math.PI*2);g.fill();g.restore()}
 if(visual.landTime<.18&&visual.landImpact>.35){g.save();const p=visual.landTime/.18;g.globalAlpha=.32*(1-p);g.fillStyle='#c3b192';for(let j=0;j<4;j++){const sign=j%2?1:-1,r=(6+9*p)*(1+Math.floor(j/2)*.6);g.fillRect(v.x+sign*r-1,v.y-flip*(3+9*p),3,2)}g.restore()}
 g.save();g.translate(v.x,v.y);g.scale(soft.sx,soft.sy*flip);g.rotate(soft.lean*Math.PI/180);anim.drawFrame(g,pose.frame,0,0,.30);g.restore();
}
function drawDeath46(g,fx){
 const t=fx.scene,p=Math.min(1,fx.elapsed/fx.duration),dir=t.dir==='W'?'W':'E',sign=dir==='W'?-1:1,flip=t.gravity<0?-1:1;
 let x=t.x,y=t.y,sx=1,sy=1,angle=0,frame='run_'+dir+'_4';
 if(fx.kind==='crush'){sx=1+.14*Math.sin(p*Math.PI);sy=1-.42*Math.min(1,p*2.8);frame='walk_'+dir+'_0'}
 else if(fx.kind==='spike'){y-=flip*15*Math.sin(Math.PI*p);x-=sign*9*p;angle=-sign*14*Math.sin(Math.PI*p)}
 else if(fx.kind==='void'||fx.kind==='roof'||fx.kind==='collapse'){y+=flip*28*p;x+=sign*7*p;angle=sign*18*p}
 else{angle=sign*10*Math.sin(Math.PI*p);sx=1-.08*p;sy=1+.05*p}
 if(pages.every(im=>im.complete&&im.naturalWidth)){g.save();g.globalAlpha=Math.max(0,1-p*p);g.translate(x,y);g.scale(sx,sy*flip);g.rotate(angle*Math.PI/180);anim.drawFrame(g,frame,0,0,.30);g.restore()}
 if(fx.kind==='crush'||fx.kind==='spike'||fx.kind==='pursuit'){g.save();g.globalAlpha=.55*(1-p);g.fillStyle='#d8b397';for(let j=0;j<5;j++){const a=j*Math.PI*2/5;g.fillRect(x+Math.cos(a)*(9+22*p),y-flip*15+Math.sin(a)*(6+14*p),3,3)}g.restore()}
}
function drawTrial41(alpha=1,visualDt=1/60,fx=null){
 const t=fx?fx.scene:trial41,l=trialLevels41[t.level],g=trialCtx41;if(!g)return;
 g.setTransform(trialCanvas41.width/trialW41,0,0,trialCanvas41.height/trialH41,0,0);
 const ww=worldWidth41(l),v=renderPosition44(t,alpha),paintClock=fx?t.clock:Math.max(0,t.clock-(1-Math.max(0,Math.min(1,alpha)))/60);t.camX=Math.max(0,Math.min(ww-trialW41,v.x-300));const art=makeArt41(t.level);tiledTrial41(g,art.bg,t.camX*.18);tiledTrial41(g,art.mid,t.camX*.52);g.save();g.translate(-t.camX,0);
 g.fillStyle='#b19b72';let start=0;const gaps=terrain47(l,t);
 for(const [a,b] of gaps){if(a>start)stoneTrial41(g,art,start,a,t.camX);start=Math.max(start,b)}if(ww>start)stoneTrial41(g,art,start,ww,t.camX);
 for(const a of l.spikes||[]){if(spikeActive41(a,t)&&a.x+a.w>=t.camX&&a.x<=t.camX+trialW41)spikeArt41(g,a.x,a.w)}
 for(const a of l.moving||[]){if(t.x>a.trigger){const x=movingX41(a,t);if(x+a.w<t.camX||x>t.camX+trialW41)continue;g.fillStyle='#c77f69';for(let i=0;i<a.w;i+=8){g.beginPath();g.moveTo(x+i,floor41);g.lineTo(x+i+4,floor41-24);g.lineTo(x+i+8,floor41);g.fill()}}}
 for(const a of l.ceiling||[]){if(t.x>a.trigger&&a.x+a.w>=t.camX&&a.x<=t.camX+trialW41){g.fillStyle='#8e594d';g.fillRect(a.x,floor41-145,a.w,73);g.fillStyle='#e2a18b';g.fillRect(a.x,floor41-77,a.w,5)}}
 for(const [i,a] of (l.falling||[]).entries()){const age=fallAge41(a,t,i),x=fallX41(a,t);if(age<0||age>=1.36||x+30<t.camX||x-30>t.camX+trialW41)continue;g.fillStyle=age<.72?'#e5b86d':'#be7760';if(age<.72){g.fillRect(x-28,floor41-3,56,3);g.fillRect(x-3,90,6,22);const by=90+Math.max(0,(age-.38)/.34)*128;g.fillStyle='#bb9476';g.fillRect(x-22,by,44,38)}else{g.fillRect(x-22,floor41-92,44,92);g.fillStyle='#ddae86';g.fillRect(x-18,floor41-92,36,5)}}
 for(const [i,a] of (l.reactive||[]).entries()){if(a.x+a.w>=t.camX&&a.x<=t.camX+trialW41&&t.reactiveTimers[i]!==undefined&&t.clock-t.reactiveTimers[i]<.95){const live=reactiveOn41(a,t,i),h=live?24:4;g.fillStyle=live?'#db8871':'#e5b86d';g.fillRect(a.x,floor41-h,a.w,h)}}
 for(const [i,a] of (l.landing||[]).entries()){const z=landingState41(a,t,i);if(z&&z.x>=t.camX-36&&z.x<=t.camX+trialW41+36){if(z.live)spikeArt41(g,z.x-18,36,25);else{g.fillStyle='#d8b27c';g.fillRect(z.x-18,floor41-3,36,3)}}}
 for(const [i,a] of (l.counter||[]).entries()){const z=counterState41(a,t,i);if(z&&z.x+20>=t.camX&&z.x-20<=t.camX+trialW41){g.fillStyle=z.live?'#b77b68':'#c4a678';g.fillRect(z.x-14,floor41-(z.live?34:3),28,z.live?34:3)}}
 for(const [i,a] of (l.shift||[]).entries()){if(a.x+a.w<t.camX||a.x>t.camX+trialW41)continue;const at=t.shiftTimers[i];if(t.shiftOpen[i]){g.fillStyle='#211e29';g.fillRect(a.x,floor41+2,3,25);g.fillRect(a.x+a.w-3,floor41+2,3,25)}else if(at!==undefined){g.strokeStyle='#c4a17b';g.lineWidth=1.6;g.beginPath();g.moveTo(a.x+8,floor41+2);g.lineTo(a.x+a.w*.4,floor41+15);g.lineTo(a.x+a.w*.58,floor41+5);g.lineTo(a.x+a.w-8,floor41+19);g.stroke()}}
 for(const [i,a] of (l.chain||[]).entries()){const age=chainAge47(t,i);for(const step of a.steps){const [x,w,delay]=step;if(x+w<t.camX||x>t.camX+trialW41||age<0)continue;if(chainLive47(age,step))spikeArt41(g,x,w);else if(age<delay&&age>=Math.max(0,delay-.22)){g.fillStyle='#cdb07a';g.fillRect(x,floor41-3,w,3)}}}
 for(const [i,a] of (l.maze||[]).entries()){if(a.x<t.camX-20||a.x>t.camX+trialW41+20)continue;const active=i===t.mazePassed,passed=i<t.mazePassed;g.save();g.globalAlpha=passed?.18:active?1:.32;g.fillStyle='#5a566a';const top=a.upper?235:92,base=a.upper?floor41:238;g.fillRect(a.x-5,top,10,base-top);g.fillStyle=active?'#d0b7a1':'#877e91';g.fillRect(a.x-7,top,14,4);g.fillRect(a.x-7,base-4,14,4);if(active){g.fillStyle='#d8c49a';g.font='bold 17px system-ui';g.fillText(a.upper?'↑':'→',a.x-22,a.upper?215:275)}g.restore()}
 if(t.chaseX!==null){g.fillStyle='#7e4846';g.fillRect(t.chaseX-12,0,18,floor41);g.fillStyle='#e1a184';g.fillRect(t.chaseX+6,0,4,floor41)}
 for(const point of l.checkpoints)if(point&&point>=t.camX-50&&point<=t.camX+trialW41+50){doorArt41(g,point,false);g.fillStyle=t.checkpoint>=point?'#a5e0ad':'#ada18c';g.fillRect(point-18,floor41-75,36,4);g.font='bold 11px system-ui';g.textAlign='center';g.fillText(t.checkpoint>=point?'ĐÃ LƯU':'ĐÍCH TẠM',point,floor41-82);g.textAlign='start'}
 const sec=memorySection41(l,t);if(sec){if(t.x<sec.at+185){g.fillStyle='#17242bee';g.fillRect(sec.at-32,floor41-145,210,59);g.fillStyle='#e8d4a3';g.font='bold 14px system-ui';g.fillText('GHI NHỚ THỨ TỰ',sec.at-20,floor41-123);g.font='bold 19px system-ui';g.fillText(sec.pattern.map(v=>v?'↑':'→').join('   '),sec.at-20,floor41-98)}for(let i=0;i<sec.gates.length;i++){const x=sec.gates[i];if(x<t.camX-20||x>t.camX+trialW41+20)continue;g.fillStyle=t.memoryPassed.has(x)?'#87beac':'#b99dcf';g.fillRect(x-3,floor41-84,6,84);g.font='bold 12px system-ui';g.fillText(String(i+1),x+8,floor41-74)}}
 const ghost=t.shadowTrack[t.shadowHead];if(ghost&&t.clock-ghost.at>=.85&&pages.every(im=>im.complete&&im.naturalWidth)){g.save();g.globalAlpha=.48;anim.drawFrame(g,M.animations['run_E'].frames[0],ghost.x,ghost.y,.30);g.restore()}if(l.key&&!t.keyFound){g.fillStyle='#e7c67e';g.fillRect(l.key-7,floor41-20,14,10);g.fillRect(l.key+3,floor41-16,16,4)}
 for(const [i,a] of (l.platforms||[]).entries()){const px=platformX45(a,paintClock),py=platformY50(a,paintClock);if(platformGone45(a,t,i)||px+a.w<t.camX||px>t.camX+trialW41)continue;g.fillStyle='#34464b';g.fillRect(px,py,a.w,18);g.fillStyle=t.fakeSince[i]!==undefined?'#d49a75':'#a9a17b';g.fillRect(px,py,a.w,4);g.strokeStyle='#1d2e34';for(let x=px+28;x<px+a.w;x+=28){g.beginPath();g.moveTo(x,py+5);g.lineTo(x,py+18);g.stroke()}if(a.lift){g.strokeStyle='#9fa99b55';g.beginPath();g.moveTo(a.x+a.w/2,a.y-a.lift-8);g.lineTo(a.x+a.w/2,a.y+a.lift+24);g.stroke()}if(a.travel){g.strokeStyle='#9fa99b55';g.beginPath();g.moveTo(a.x-a.travel,a.y+23);g.lineTo(a.x+a.w+a.travel,a.y+23);g.stroke()}}
 for(const [a,b] of l.gravityZones||[]){if(b<t.camX||a>t.camX+trialW41)continue;g.fillStyle='#a7a1ca10';g.fillRect(a,roof41,b-a,floor41-roof41);g.strokeStyle='#b4a4d5';g.lineWidth=2;for(let x of [a,b]){g.beginPath();g.moveTo(x,roof41);g.lineTo(x,floor41);g.stroke()}g.fillStyle='#c3b6de';g.font='bold 14px system-ui';g.fillText('↑',a+8,roof41+45)}
 if(l.gravityZones){g.save();g.translate(0,roof41+floor41);g.scale(1,-1);let x0=0;for(const [a,b] of [...(l.ceilingGaps||[]),[ww,ww]]){if(a>x0)stoneTrial41(g,art,x0,a,t.camX);x0=b}for(const a of l.ceilingSpikes||[])if(t.x>a.trigger&&a.x+a.w>=t.camX&&a.x<=t.camX+trialW41)spikeArt41(g,a.x,a.w);g.restore()}
 for(const a of l.winds||[]){const left=Math.max(a.start,t.camX),right=Math.min(a.end,t.camX+trialW41);if(right<=left)continue;g.fillStyle='#9bcbcf0d';g.fillRect(left,roof41,right-left,floor41-roof41);g.strokeStyle='#a1c6bc88';g.lineWidth=1.3;const dir=Math.sign(a.speed),offset=((paintClock*a.speed*.6)%64+64)%64;g.save();g.beginPath();g.rect(left,roof41,right-left,floor41-roof41);g.clip();for(let x=Math.floor((left-offset)/64)*64+offset;x<right+24;x+=64){const y=170+Math.round((x-offset)/64)%3*32;g.beginPath();g.moveTo(x-dir*12,y);g.lineTo(x+dir*12,y);g.lineTo(x+dir*7,y-4);g.moveTo(x+dir*12,y);g.lineTo(x+dir*7,y+4);g.stroke()}g.restore()}
 for(const [i,a] of (l.bridges||[]).entries()){const [left,right]=l.gaps[a.gap];if(right<t.camX||a.x>t.camX+trialW41)continue;const open=t.bridgeOpen[a.gap],progress=Math.min(1,(t.bridgeHold[i]||0)/a.hold);g.fillStyle=open?'#92c0a5':'#a38d6e';g.fillRect(a.x-19,floor41-4,38,4);g.fillStyle='#d6c5a0';g.fillRect(a.x-19,floor41-9,38*progress,3);if(open){const remain=Math.max(0,(t.bridgeUntil[i]-t.clock)/a.duration);g.fillStyle='#46726e';g.fillRect(left,floor41+1,right-left,10);g.fillStyle=remain<.25?'#d3a18a':'#bdd5b4';g.fillRect(left,floor41-2,(right-left)*remain,2)}}
 for(const a of l.belts||[]){const left=Math.max(a.start,t.camX),right=Math.min(a.end,t.camX+trialW41);if(right<=left)continue;g.fillStyle='#30454b';g.fillRect(left,floor41+1,right-left,11);g.save();g.beginPath();g.rect(left,floor41+1,right-left,11);g.clip();g.strokeStyle='#bbad87';g.lineWidth=1.5;const offset=((t.clock*a.speed*.32)%24+24)%24,dir=Math.sign(a.speed);for(let x=Math.floor((left-offset)/24)*24+offset;x<right+8;x+=24){g.beginPath();g.moveTo(x-dir*4,floor41+3);g.lineTo(x+dir*3,floor41+6);g.lineTo(x-dir*4,floor41+9);g.stroke()}g.restore()}
 for(const [i,a] of (l.pulse||[]).entries()){if(a.x+a.w<t.camX||a.x>t.camX+trialW41)continue;const z=pulseState55(a,t,i);if(z?.live)spikeArt41(g,a.x,a.w);else if(z?.warn){g.fillStyle='#d3ae78';g.fillRect(a.x,floor41-4,a.w,4)}else{g.fillStyle='#7b8179';g.fillRect(a.x,floor41-2,a.w,2)}}
 for(const [i,a] of (l.pressure||[]).entries()){if(a.end<t.camX||a.start>t.camX+trialW41)continue;const z=pressureState54(a,t,i);g.fillStyle='#b49c7440';g.fillRect(a.start,floor41-3,a.end-a.start,3);if(z){g.fillStyle=z.live?'#8b6155':'#d3ae78';const h=z.live?95:4;g.fillRect(a.start,floor41-h,a.end-a.start,h)}else if(t.x<a.start+50){g.fillStyle='#d7bc8e';g.font='bold 12px system-ui';g.fillText(a.mode==='stop'?'→':'↔',a.start+6,floor41-35)}}
 for(const [i,a] of (l.sweep||[]).entries()){const age=sweepAge53(t,i);if(age<0||age>=a.delay+1.45)continue;const x=sweepX53(a,age);if(x<t.camX-35||x>t.camX+trialW41+35)continue;const y=a.high?floor41-155:floor41-31,h=a.high?67:31;g.fillStyle=age<a.delay?'#a28a65':'#8c6258';g.fillRect(x-17,y,34,h);g.fillStyle=age<a.delay?'#e1bd7c':'#d9ad90';g.fillRect(x-17,y,5,h);g.fillRect(x+12,y,5,h);g.fillStyle='#423a3d';g.fillRect(x-8,y+5,16,h-10);if(age<a.delay){g.fillStyle='#e1bd7c';g.fillRect(x-20,y-5,40,3)}}
 for(const [i,a] of (l.decoys||[]).entries()){
 if(a.x<t.camX-40||a.x>t.camX+trialW41+40)continue;const age=decoyAge51(t,i);
 if(age<0)doorArt41(g,a.x,false);
 else if(age<a.delay){doorArt41(g,a.x,false);g.fillStyle='#d6ad76';g.fillRect(a.x-23,floor41-65,46,3)}
 else if(age<a.delay+.55){g.fillStyle='#865e52';g.fillRect(a.x-29,floor41-92,58,92);g.fillStyle='#cba286';g.fillRect(a.x-29,floor41-92,58,5)}
 }
 const exit=exitTrial41(l,t);if(exit>=t.camX-32&&exit<=t.camX+trialW41+32)doorArt41(g,exit,!!l.key&&!t.keyFound);
 if(fx)drawDeath46(g,fx);else drawTutTrial43(g,t,alpha,visualDt);
 g.restore();if(l.long){g.fillStyle='#d7be8e';g.fillRect(24,25,Math.max(0,Math.min(1,t.x/l.exit))*952,4)}
}
// Device-independent logical coordinates; resolution is selected by a bounded pixel budget.
function trialResolution52(w,h,dpr,mode,rate=60){
 const fit=Math.max(1,Math.min(w,h*trialW41/trialH41)),ratio=Math.max(1,Math.min(2,Number(dpr)||1));
 const cap=mode==='30'||rate===30?900:mode==='ultra'?1800:1400;
 const width=Math.max(500,Math.min(cap,Math.round(fit*ratio)));
 return {width,height:Math.round(width*trialH41/trialW41)}
}
function trialRate52(t){return perfMode==='30'?30:perfMode==='60'?60:t.rate52}
function resizeTrial52(){
 if(!trialCanvas41||!trial41.active)return;
 const r=trialLayer41.getBoundingClientRect();if(r.width<=0||r.height<=0)return;const size=trialResolution52(r.width,r.height,window.devicePixelRatio,perfMode,trialRate52(trial41));
 if(trialCanvas41.width!==size.width||trialCanvas41.height!==size.height){trialCanvas41.width=size.width;trialCanvas41.height=size.height;trial41.renderTime=0;trial41.drawBudget=0;if(trial41.finished&&!document.hidden)drawTrial41(1);else if(deathFX46&&!document.hidden)drawTrial41(1,1/60,deathFX46)}
}
function adaptTrial52(t,cost,delta){
 if(perfMode==='30'||perfMode==='60')return false;
 if(t.rate52===60){
  t.perfLoad52=cost>9||delta>.027?t.perfLoad52+1:Math.max(0,t.perfLoad52-1);
  if(t.perfLoad52>=24){t.rate52=30;t.perfLoad52=0;t.perfCool52=0;t.perfBackoff67=Math.min(4,t.perfBackoff67||1);return true}
 }else{
  t.perfCool52=cost<4.5&&delta<.022?t.perfCool52+1:0;
  if(t.perfCool52>=180*(t.perfBackoff67||1)){t.rate52=60;t.perfLoad52=0;t.perfCool52=0;t.perfBackoff67=Math.min(4,(t.perfBackoff67||1)*2);return true}
 }return false
}
function clearTrialInput52(){const t=trial41;t.keys={};t.touch.clear();t.keyboard.clear();t.jumpBuffer=0}
const keyTrial52={ArrowLeft:'left',KeyA:'left',ArrowRight:'right',KeyD:'right',ArrowUp:'jump',KeyW:'jump',Space:'jump'};
function canTrialInput67(){return trial41.active&&!trial41.finished&&!deathFX46&&!document.hidden}
function mergeTrialInput52(){const t=trial41;if(!canTrialInput67()){clearTrialInput52();return}for(const k of ['left','right','jump']){let held=false;for(const code of t.keyboard)if(keyTrial52[code]===k){held=true;break}if(!held)for(const value of t.touch.values())if(value===k){held=true;break}trialInput41(k,held)}}
function frameTrial41(now){
 const t=trial41;t.raf=0;if(!t.active||document.hidden){t.last=0;return}
 if(deathFX46){const fx=deathFX46;fx.elapsed+=fx.last===null?0:Math.min(.1,Math.max(0,(now-fx.last)/1000));fx.last=now;if(fx.elapsed>=fx.duration){finishDeath46();drawTrial41(1)}else if(fx.lastPaint===null||now-fx.lastPaint>=1000/trialRate52(t)-1){drawTrial41(1,1/60,fx);fx.lastPaint=now}t.raf=requestAnimationFrame(frameTrial41);return}
 const delta=t.last?Math.min(.1,Math.max(0,(now-t.last)/1000)):0;t.last=now;t.acc+=delta;
 let n=0;while(t.acc>=1/60&&n<6&&!t.finished&&!deathFX46){t.acc-=1/60;tickTrial41();n++}if(n===6)t.acc=Math.min(t.acc,1/60);if(deathFX46){deathFX46.last=now;deathFX46.lastPaint=now;drawTrial41(1,1/60,deathFX46);t.raf=requestAnimationFrame(frameTrial41);return}
 const rate=trialRate52(t),interval=1/rate;
 t.drawBudget=Math.min(t.drawBudget+delta,interval*2);
 if(!t.renderTime||t.drawBudget+1e-6>=interval||t.finished){
  const start=performance.now(),visualDt=t.renderTime?Math.min(.1,(now-t.renderTime)/1000):interval;
  drawTrial41(t.finished?1:t.acc*60,visualDt);t.renderTime=now;t.drawCost=t.drawCost*.94+(performance.now()-start)*.06;t.lastDraw=now;t.frameCount++;
  t.drawBudget=Math.max(0,t.drawBudget-interval);if(!t.finished&&adaptTrial52(t,t.drawCost,delta))resizeTrial52();
 }
 if(t.finished){t.last=0;t.acc=0;return}t.raf=requestAnimationFrame(frameTrial41)
}
function leaveTrial41(){deathFX46=null;const t=trial41;t.active=false;if(t.raf)cancelAnimationFrame(t.raf);t.raf=0;clearTrialInput52();trialLayer41.hidden=true;close();invalidate()}
function enterTrial41(i=Math.min(trial41.unlocked,trialLevels41.length-1)){if(trial41.active)return;close();paused=true;clearInput();stopAmbient34();trial41.active=true;trial41.deaths=0;trialLayer41.hidden=false;trialLayer41.querySelector('[data-trial=next]').hidden=true;resetTrial41(i);trial41.rate52=60;trial41.perfLoad52=0;trial41.perfCool52=0;trial41.perfBackoff67=1;trial41.drawCost=0;resizeTrial52();trial41.raf=requestAnimationFrame(frameTrial41)}
function installTrial41(){
 trialLayer41=document.createElement('section');trialLayer41.id='trial41';trialLayer41.hidden=true;trialLayer41.innerHTML='<canvas width="1000" height="400" aria-label="Màn chơi vượt bẫy"></canvas><header><div><strong></strong><small></small></div><button data-trial="leave">×</button></header><footer><div><button data-trial="left" aria-label="Trái">◀</button><button data-trial="right" aria-label="Phải">▶</button></div><button data-trial="next" hidden>Tiếp màn</button><button data-trial="jump">Nhảy ↑</button></footer>';
 document.body.append(trialLayer41);trialCanvas41=trialLayer41.querySelector('canvas');trialCtx41=trialCanvas41.getContext('2d',{alpha:false});trialTitle41=trialLayer41.querySelector('strong');trialStatus41=trialLayer41.querySelector('small');
 trialLayer41.querySelector('[data-trial=leave]').onclick=leaveTrial41;
 trialLayer41.querySelector('[data-trial=next]').onclick=()=>{if(trial41.level===trialLevels41.length-1){leaveTrial41();return}trialLayer41.querySelector('[data-trial=next]').hidden=true;resetTrial41(trial41.level+1);if(!trial41.raf)trial41.raf=requestAnimationFrame(frameTrial41)};
 for(const k of ['left','right','jump']){const el=trialLayer41.querySelector('[data-trial='+k+']');el.onpointerdown=e=>{e.preventDefault();if(!canTrialInput67()||e.button!==0)return;try{el.setPointerCapture(e.pointerId)}catch{}trial41.touch.set(e.pointerId,k);mergeTrialInput52()};for(const ev of ['pointerup','pointercancel','lostpointercapture'])el.addEventListener(ev,e=>{trial41.touch.delete(e.pointerId);mergeTrialInput52()})}
 for(const [event,down] of [['keydown',true],['keyup',false]])window.addEventListener(event,e=>{if(!trial41.active)return;if(e.key==='Escape'&&down){e.stopImmediatePropagation();leaveTrial41();return}if(keyTrial52[e.code]){e.preventDefault();e.stopImmediatePropagation();if(down&&canTrialInput67()&&(!e.repeat||trial41.keyboard.has(e.code)))trial41.keyboard.add(e.code);else if(!down||!canTrialInput67())trial41.keyboard.delete(e.code);mergeTrialInput52()}},true);
 window.addEventListener('blur',()=>{if(trial41.active)clearTrialInput52()});window.addEventListener('resize',resizeTrial52,{passive:true});if(typeof ResizeObserver!=='undefined')new ResizeObserver(resizeTrial52).observe(trialLayer41);
 document.addEventListener('visibilitychange',()=>{if(!trial41.active)return;clearTrialInput52();trial41.last=0;trial41.acc=0;if(document.hidden){trial41.perfLoad52=0;trial41.perfCool52=0;trial41.drawCost=0;if(deathFX46){deathFX46.last=null;deathFX46.lastPaint=null}cancelAnimationFrame(trial41.raf);trial41.raf=0;trial41.renderTime=0;trial41.drawBudget=0;trial41.prevX=trial41.x;trial41.prevY=trial41.y;trial41.prevWalk=trial41.walk;trial41.prevPoseTime=trial41.poseTime;trial41.prevVisual69=null}else{resizeTrial52();if(trial41.finished){drawTrial41(1);return}if(!trial41.raf)trial41.raf=requestAnimationFrame(frameTrial41)}});
}
