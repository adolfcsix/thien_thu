// PARADOX original illustrated icon family. A flat, outlined 64px sprite
// language; each icon is a static path, no filters, animations or canvas work.
const Art95=(()=>{
 const edge='#352e29',light='#f5dda9',gold='#d8b270',wood='#a97848',dark='#684831',iron='#a8b6b5';
 const path=(d,fill,stroke=edge,w=2.3)=>`<path d="${d}" fill="${fill}" stroke="${stroke}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
 const line=(d,c=light,w=1.8)=>path(d,'none',c,w);
 const circle=(x,y,r,c,st=edge,w=2)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke="${st}" stroke-width="${w}"/>`;
 const ell=(x,y,rx,ry,c,st=edge,w=2)=>`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${c}" stroke="${st}" stroke-width="${w}"/>`;
 const rect=(x,y,w,h,r,c,st=edge)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${c}" stroke="${st}" stroke-width="2.3"/>`;
 const shadow=ell(32,56,24,4,'#181b17','none',0);
 const star=(x,y,c=light)=>path(`M${x} ${y-6}l1.8 4.2 4.2 1.8-4.2 1.8-1.8 4.2-1.8-4.2-4.2-1.8 4.2-1.8Z`,c,edge,1.15);
 const leaf=(x,y,c='#85a960')=>path(`M${x} ${y}q-13-16 4-23 14 17-4 23Z`,c)+line(`M${x} ${y-3}l3-13`,'#d0d589',1.6);
 const flame=(x,y,c='#ed9849')=>path(`M${x} ${y}q-16-6-9-18 5-7 5-17 17 13 15 26-1 8-11 9Z`,c)+path(`M${x} ${y-1}q-7-3-3-11l5-8q8 11 3 16Z`,'#f9da82','#d08b44',1.4);
 const gem=(x,y,c='#82bcca')=>path(`M${x} ${y-18}l12 11-4 19-8 6-10-5-6-17Z`,c)+path(`M${x} ${y-18}l-2 22-14-8Z`,'#e0e9cf','#536c70',1.25)+line(`M${x-2} ${y+4}l10 8`,'#f0e3b8',1.5);
 const book=(c='#54778a')=>path('M7 15q12-7 25 1 13-8 25-1v34q-12-5-25 1-13-6-25-1Z',c)+path('M10 12q12-5 22 2 10-7 22-2v31q-12-5-22 2-10-7-22-2Z','#e6d1a1')+line('M32 14v31M15 21q5-1 12 2m-12 5q5-1 12 2m10-7q7-3 12-2m-12 9q7-3 12-2','#a7875d',1.7);
 const sun=()=>circle(32,32,13,'#edb34f')+circle(29,29,7,'#f7d585','#eeb85a',1)+line('M32 6v9m0 34v9M6 32h9m34 0h9M13 13l7 7m24 24 7 7M13 51l7-7m24-24 7-7','#edc675',4);
 const moon=()=>path('M43 5C18 2 6 24 15 44c8 18 33 21 44 2C35 50 24 18 43 5Z','#c5b2ef')+path('M18 41Q27 54 45 51 29 51 22 35Z','#8d82bc','#8d82bc',1)+star(48,16,'#f4e6c1');
 const peach=()=>path('M32 20C14 7 3 25 10 43 15 56 30 59 32 55 41 62 59 47 57 31 55 20 43 14 32 20Z','#f0a178')+path('M32 20Q26 8 43 7 44 18 32 20Z','#7fa35b')+path('M12 34q5 19 19 20-7-12-5-21Z','#d77767','#d77767',1)+line('M16 27q3-5 8-5','#ffe1bc',3);
 const tool=(kind,head=iron,handle=wood,detail=light)=>{
 let a=path('M9 54 13 57 44 19 38 16Z',handle)+line('M13 51 41 19','#dfb37a',2)+line('M15 47l5 4m0-10 5 4','#654a32',1.7);
 if(kind==='axe')a+=path('M27 14Q39 9 51 12L57 22 43 38 32 29 36 23Z',head)+path('M49 13 57 22 43 38 38 34 50 22Z',detail)+line('M29 15 39 15m-4 16 6 4','#ece0b5',1.6);
 else if(kind==='pick')a+=path('M15 18Q30 0 46 8 57 14 59 30L47 18 38 15 25 20 14 28Z',head)+path('M46 8 51 11 59 30 47 18 40 14Z',detail)+line('M19 19Q31 9 40 11','#e8e4c6',1.7);
 else if(kind==='hammer')a+=path('M24 9 48 8 57 20 47 32 23 27 24 19 16 19 16 12Z',head)+path('M48 8 57 20 47 32 42 28 50 20Z',detail)+line('M25 13 44 12','#f4e7c2',1.8);
 else a+=path('M32 23 32 12 56 4 48 27 39 30 35 24Z',head)+path('M56 4 44 20 48 27Z',detail)+line('M38 13 44 12 41 22','#f7edc9',1.5);
 return a;
 };
 const torch=()=>path('M22 59 33 30 41 34 29 60Z',wood)+line('M25 54 34 35','#deae74',1.6)+path('M26 36 30 25 44 29 40 40Z','#a88b5f')+line('M29 31 42 34m-14 1 13 4','#e6d19c',2)+flame(35,34);
 const lantern=(body,glow)=>path('M22 16q-3-18 20-9v9','none',gold,4)+path('M17 17 47 17 44 23 20 23Z',wood)+path('M21 23 43 23 48 47 16 47Z',body)+path('M27 25 37 25 40 44 24 44Z',glow)+line('M21 25 20 45m23-20 1 20','#a99b75',2.5)+path('M15 47 49 47 54 55 10 55Z',wood)+star(32,34,'#fff1bb');
 const armor=(base,trim)=>path('M10 20 20 10 27 16 37 16 44 10 54 20 48 34 45 56 19 56 16 34Z',base)+path('M23 20 32 25 41 20 40 48 32 52 24 48Z',trim)+line('M16 24 24 28m24-4-8 4M20 37l12 6 12-6m-23 9 11 6 11-6','#e6c894',2)+circle(32,30,4,'#d6b778');
 const cloak=(base,shade,badge)=>path('M20 9 9 22 16 33 20 29 13 55 29 59 32 50 35 59 51 55 44 29 48 33 57 22 43 9Z',base)+path('M20 9 32 22 43 9 37 23 32 28 27 23Z',shade)+line('M22 31 19 51m23-20 3 20M32 27v21','#e5d5af',2)+circle(32,25,4,badge)+line('M13 54 29 58m6 0 16-4',shade,3);
 const bowl=(broth,topping)=>ell(32,29,23,12,'#d9c2a0')+ell(32,29,18,8,broth)+path('M9 30Q12 51 32 55 52 51 55 30 47 38 32 38 17 38 9 30Z','#a66b45')+line('M15 41Q32 50 49 41','#e5b27e',3)+topping+line('M24 14q-5-6 1-10m10 11q5-6 0-10','#e8d8a5',2);
 const meat=(c)=>path('M10 36q-6-10 4-21 7-10 23-6 20 3 17 21-3 12-20 13l-12 13-8-5 7-13Z',c)+path('M17 42 22 38 27 44 19 52 13 56Q5 51 11 47Z','#e8d6b1')+line('M19 17q12-9 26 3','#f0b19b',3)+line('M23 25 39 34m-9-15 15 8','#6f4337',2);
 const blocks=(base,top,side,kind)=>path('M7 23 34 10 58 25 32 40Z',top)+path('M7 23 32 40 32 55 7 39Z',side)+path('M32 40 58 25 58 41 32 55Z',base)+line('M12 25 33 13m-6 21 25-13M8 32l24 17m0-1 26-15','#5b4b39',1.6)+(kind==='stone'?line('M20 17 44 31m-28 5v9m31-13v13','#695e52',1.5):line('M13 29 25 37m14 3 13-8','#dfb78a',1.8));
 const house=(large=false)=>path('M11 27 31 15 53 29 53 51 30 59 11 47Z','#b78853')+path('M30 58 30 31 53 25 53 51Z','#805a3e')+path('M5 30 29 5 60 23 49 36 29 17 13 36Z','#68805d')+line('M12 30 29 11 52 26M11 37l19 12m0-5 23-9','#e1c397',2)+path('M20 34 29 39 29 54 20 49Z','#664d37')+rect(38,35,9,10,1,'#f1c57e')+(large?path('M36 10 42 7 52 13 52 20Z','#927553'):'');
 const wall=(stone=false,door=false)=>path('M6 53V19l25-11 26 14v30l-26 8Z',stone?'#828c87':'#926841')+path('M6 19 31 8 57 22 31 35Z',stone?'#b7b6a7':'#d7b47a')+line('M7 32l24 15 26-13M7 43l24 14 26-12M31 35v25','#4b463d',2)+(door?path('M23 33 38 32v23l-7 4-8-4Z','#5c4a37')+circle(34,44,2,gold):line('M18 27v28m27-24v24','#d6ba8c',1.5));
 const bottle=(c)=>path('M25 7h14v12l9 12v19q-15 10-32 0V31l9-12Z','#d6dfcf')+path('M19 36q13-6 26 0v13q-13 7-26 0Z',c)+rect(24,5,16,9,2,'#9c724b')+line('M23 26 23 45','#fff1cb',2.4);
 const M={
 twig:path('M9 53 38 16 52 6 55 11 42 25 24 45 14 58Z',wood)+path('M26 32 14 19 11 15 16 11 31 27Z',wood)+line('M15 51 40 22','#e0b47a',2),
 grass:leaf(22,52)+leaf(34,53,'#b1bd63')+leaf(42,53,'#6e975e')+path('M17 48 46 47 44 54 20 56Z','#c39a60'),
 flint:gem(32,33,'#a4babc')+path('M16 29 32 15 27 38 45 45 32 51 22 46Z','#879c9b')+line('M20 29 32 15','#f3ead3',2),
 stone:path('M8 40 11 23 28 11 48 15 57 33 49 50 23 54Z','#8b9690')+path('M11 23 28 11 48 15 36 29 19 34Z','#c4c8b6')+path('M36 29 48 15 57 33 49 50Z','#64766e')+line('M19 34 23 48m13-19 13 21','#5c6b65',1.5),
 berry:leaf(31,30)+circle(18,37,11,'#b85c62')+circle(42,34,10,'#ce7470')+circle(32,47,12,'#d77b70')+circle(28,43,3,'#f4b5a1','none')+line('M31 29 32 15','#89b66b',2),
 wood:path('M7 38 30 10 54 24 30 52Z','#805737')+ell(20,45,14,10,'#c59b68')+ell(20,45,8,5,'#a47446')+line('M15 44q6-4 10 1M25 28 43 16m-9 18 16-12','#e3bb7c',2),
 board:blocks('#ad8051','#d9b47b','#805938','wood'),
 rope:ell(31,41,21,12,'none','#685238',9)+ell(31,33,21,12,'none','#bf9a65',7)+ell(31,25,21,12,'none','#d6b47b',7)+line('M12 23q17-15 36 0m-36 10q17 13 37 0','#6c563a',1.5)+line('M44 42 56 54','#d6b47b',6),
 axe:tool('axe'),pick:tool('pick'),spear:tool('spear'),darkpick:tool('pick','#566d79','#6f5441','#afd1d1'),echoPick:tool('pick','#75aab0','#786c57','#d9eed6'),amberspear:tool('spear','#cb9654','#8d613d','#fbe3a2'),coreSpear:tool('spear','#6c9da9','#725540','#b5e2d9'),glyphSpear:tool('spear','#6fa9a1','#725944','#e4edb7')+star(41,19),scarletSpear:tool('spear','#b95f61','#795144','#f6b991')+star(43,20),
 torch:torch(),fire:path('M8 53 50 34 57 43 16 60Z','#925a3a')+path('M7 43 50 60 57 51 15 34Z',wood)+flame(32,48)+path('M32 48q-9-5-4-14l5-8q10 13 5 19Z','#ffe5a0'),
 science:book('#6d8f92')+star(43,15,'#efc56f')+path('M10 51h44l-6 7H16Z','#917052'),
 salve:bottle('#72a77d')+path('M29 34h6v6h6v6h-6v6h-6v-6h-6v-6h6Z','#f5e9bd',edge,1),
 water:bottle('#78bac9'),lantern:lantern('#7e948c','#f5d886'),deepLantern:lantern('#596878','#a8d9e9'),echoLantern:lantern('#6e858c','#d6efd2'),hearthlamp:lantern('#ba8b54','#ffdc8a'),
 meat:meat('#c87872'),roast:meat('#a5623e'),jerky:path('M11 13 47 9 55 23 48 49 17 57 8 40Z','#a86b47')+line('M17 20 46 16m-29 13 31-7m-30 17 27-7m-23 17 16-5','#e0a87a',3),
 cooked:circle(22,34,11,'#ae6545')+circle(41,36,11,'#ce8950')+circle(32,47,10,'#b76f42')+line('M20 31l8 5m9-6 8 5m-17 7 7 5','#f0be7c',2)+line('M23 14q-6-6 0-11m14 13q6-6 0-12','#eddcb2',1.9),
 crop:path('M21 26q-9 15 8 31 18-9 17-31Z','#d49b5d')+leaf(26,28)+leaf(35,29,'#a5b568')+line('M24 36 32 39m0 5 6 3','#f2d09b',2),
 bakedcrop:path('M14 32q9-15 30-13 15 9 3 26-16 16-32 6Z','#b77842')+line('M20 36l11 6m-3-14 14 7m-5 13 6 2','#edba76',2),
 stew:bowl('#b27c48',circle(24,28,4,'#cb8464',edge,1)+circle(40,30,4,'#e0bf69',edge,1)+line('M31 24l5 8','#759c5f',3)),
 soup:bowl('#d3b25d',circle(22,29,4,'#e1a05f',edge,1)+circle(37,30,4,'#84a16b',edge,1)),
 foreststew:bowl('#8d7c4e',path('M15 26q8-12 16 0Z','#d3b093',edge,1)+path('M34 26q7-12 15 0Z','#e4c18a',edge,1)+line('M24 24v8m16-8v8','#e7cba4',2)),
 flowertea:path('M13 21h35v26Q32 57 13 47Z','#a9b7a0')+ell(30,21,17,6,'#bc895c')+path('M48 26q16-3 11 10-3 6-11 4','none',gold,4)+star(30,34,'#e4c175')+line('M24 13q-4-6 1-10m10 10q4-6-1-10','#efd6ad',1.8),
 bloomElixir:bottle('#d6a3c7')+star(32,40,'#ffdfc0'),
 trailmeal:path('M12 29 21 10 43 10 52 29 48 53 16 53Z','#bf9968')+path('M12 29 52 29 43 10 21 10Z','#d9be8e')+line('M19 31v18m26-18v18M21 10l11 16 11-16','#745337',2)+leaf(33,43),
 seed:ell(21,36,7,12,'#bd9a63')+ell(40,27,7,12,'#d9b277')+line('M18 42 24 30m13 3 5-12','#755335',2),
 berryseed:ell(24,36,7,11,'#c29066')+ell(40,31,7,11,'#d4ac80')+leaf(30,31,'#86a66a'),
 herbseed:ell(22,36,8,9,'#b68f75')+ell(41,30,8,9,'#ddbc9d')+star(32,14,'#c2dec4'),
 mushroom:path('M27 30h10l4 24H23Z','#d3c8a4')+path('M8 30Q15 6 32 8 49 6 56 30 33 41 8 30Z','#80b1ae')+circle(23,22,3,'#d9f1c9','none')+circle(42,22,4,'#d9f1c9','none'),
 herb:path('M26 31h11l4 23H22Z','#e3cba6')+path('M8 31Q15 10 32 8 49 10 56 31 33 39 8 31Z','#bc875c')+circle(23,22,3,'#e8c18f','none')+circle(42,23,4,'#e8c18f','none'),
 crystal:gem(32,31,'#7ebec0'),deepore:gem(32,33,'#65748f'),ingot:blocks('#8b9eaa','#bdc9c5','#596871','stone'),amber:gem(32,32,'#e3af66'),frost:gem(32,32,'#b0dce2'),ember:gem(32,32,'#d87a52')+star(32,14,'#f7c77c'),bloom:leaf(31,56)+circle(32,24,15,'#cb96b6')+circle(23,19,7,'#e3b2cc')+circle(41,19,7,'#e3b2cc')+circle(32,27,7,'#e9cf84'),
 owlfeather:path('M13 54Q15 20 49 7 58 28 38 45L21 52Z','#a9a6ba')+line('M14 57 47 11M22 43l-4-14m13 4 13 0m-6-11 8 1','#e1d4c0',2.5),
 beetleplate:path('M9 36Q9 10 30 8 54 9 57 36L44 55 20 55Z','#537c77')+path('M12 35 31 14 31 54 20 55Z','#7ba69a')+line('M32 14v40M11 35l20 8 25-8','#d1d7b5',2),
 relicshard:gem(32,33,'#b3a5d2')+star(34,32,'#fbe5bf'),questcore:gem(32,31,'#849ac5')+star(32,31,'#e3efdd'),
 rot:path('M8 41Q1 29 15 24 17 8 30 18 45 7 52 25 64 42 48 53 19 61 8 41Z','#7b8854')+circle(22,34,4,'#b7a35f')+circle(42,32,3,'#c29d65')+line('M18 16q-5-5 0-10m26 10q6-5 0-10','#a7b67e',2),
 compost:path('M8 30 13 53 51 53 56 30Z','#a27b4c')+ell(32,29,25,10,'#786344')+leaf(30,26)+line('M16 36v14m13-12v14m14-14v14','#d7b47f',2),
 armor:armor('#a68052','#c69b61'),shellarmor:armor('#577e77','#8cb1a1'),runeArmor:armor('#748c98','#a7c9ba')+star(32,29),coat:cloak('#b89b66','#e6cda0','#c09a66'),shadecloak:cloak('#6f9869','#aec394','#d5c78b'),raincloak:cloak('#77a2ae','#c2d8cc','#a9d6d8'),frostcoat:cloak('#91afbd','#e0e4ce','#b8e1e2'),embercloak:cloak('#b76e48','#e8b06e','#f5d38a'),owlcloak:cloak('#8b82a4','#c1b6d2','#ddd9c3'),
 deck:blocks('#ad8051','#d9b47b','#805938','wood'),stoneDeck:blocks('#92968e','#c2c0ae','#606c67','stone'),panel:wall(),stonePanel:wall(true),doorpanel:wall(false,true),reinforcedDoor:wall(true,true),wall:wall(),stonewall:wall(true),gate:wall(false,true),
 cabin:house(),lodge:house(true),hall:house(true)+rect(34,39,17,15,1,'#6d5238'),
 chest:path('M9 24 9 48 32 58 55 47 55 24 32 15Z','#a97c4c')+path('M9 24Q11 7 32 11 53 9 55 24L32 35Z','#d1ab73')+path('M32 35 32 58 55 47 55 24Z','#855d3d')+line('M9 37 32 48 55 36M19 18 19 53m26-35v34','#6b533a',3)+rect(27,35,10,11,2,'#d5bc80'),
 pantry:path('M16 10 45 6 54 15 54 54 43 59 16 54Z','#987b52')+path('M16 10 43 15 43 59 16 54Z','#c1a575')+rect(20,17,19,16,2,'#708d85')+rect(20,36,19,13,2,'#708d85')+circle(36,26,2,'#e6c66b')+circle(36,42,2,'#e6c66b'),
 bed:path('M9 38 37 20 57 32 29 51 9 43Z','#b88d55')+path('M9 43 9 55 15 56 15 46m14 5v8h6v-11m22-15v14h-5v-12Z','#78563b')+path('M12 36 35 22 54 33 29 48Z','#90a575')+path('M16 33 27 26 37 30 26 38Z','#e5d5ac'),
 table:path('M8 24 33 12 57 25 32 39Z','#c19b65')+path('M8 24 8 31 32 45 57 32 57 25 32 39Z','#997046')+path('M12 34v21h6V38m29-1v19h6V34m-24 9v15h6V42Z','#7d5a3d'),
 hearth:path('M10 13 54 13v46H10Z','#8d9186')+path('M19 59V36q13-20 26 0v23Z','#423a31')+flame(32,54)+line('M11 23h42M11 31h10m22 0h10M12 44h7m26 0h8','#c0b9a4',2),
 forge:path('M9 16 55 16 57 56 7 56Z','#717b7b')+path('M17 29h30v27H17Z','#393b35')+flame(32,53)+line('M10 19h44M11 26h8m26 0h9M11 42h6m30 0h7','#a5af9f',2)+path('M21 16 21 6 43 6 43 16Z','#8f9688'),
 pot:path('M10 28Q12 53 32 54 52 53 54 28Z','#6c7671')+ell(32,28,22,8,'#b8b9a4')+ell(32,28,17,5,'#b59759')+line('M13 30 9 39m42-9 4 9M26 16q-4-6 2-10m12 11q5-6 0-10','#e5d2ab',2.2)+path('M16 50 9 58m39-8 7 8','none','#7a6245',3),
 plot:path('M6 28 34 12 58 28 32 55Z','#916344')+line('M13 30 32 47m-10-24 21 14m-9-20 18 12','#c79661',3)+leaf(31,32)+leaf(41,39,'#a0b870'),
 dew:path('M8 15 56 15 42 33H22Z','#a9bab1')+line('M23 33 17 52m24-19 6 19','#967347',4)+path('M32 35q-8 9 0 15 8-6 0-15Z','#8ac6dc')+ell(32,54,18,5,'#8c9e92'),
 cistern:path('M12 22 52 22 49 56 15 56Z','#8c7660')+ell(32,22,20,9,'#bfa782')+ell(32,22,15,6,'#80b6bb')+line('M15 37h34m-32 9h30','#ceae77',3)+path('M47 40h11v8h-7v-3h-4Z','#8aa7a3')+path('M56 49q-5 6 0 10 5-4 0-10Z','#9dd6df'),
 trap:path('M11 49 20 14 50 26 52 49Z','#8c6741')+line('M20 14 52 49M11 49 50 26m-34 6 28 13m-23-22 29 12','#e0bb76',3)+circle(23,49,4,'#d69570'),
 shelter:path('M6 32 31 9 58 31 51 37 31 19 13 38Z','#7a9a61')+line('M13 36v22m38-22v22M30 22v33','#c19b61',4)+line('M11 31 31 15 53 31','#b2bb7b',2),
 rack:path('M11 14h42v6H11Z','#b49158')+line('M13 16 7 56m44-40 6 40M11 51h42','#d6aa69',4)+meat('#b87d52').replace('<path','<g transform="translate(7 5) scale(.65)"><path')+'</g>',
 pen:path('M7 26 33 11 57 26 32 42 7 26Z','none','#9b7950',3)+line('M7 26v22l25 14 25-14V26M7 37l25 15 25-15M19 33v20m26-20v21M32 42v20','#c7a06b',3)
 };
 // Contextual, original action and status glyphs. No reused generic sparkle.
 const A={
  attack:path('M9 50 16 57 30 40 26 35Z',wood)+path('M20 32 31 43 36 38 25 27Z',gold)+path('M28 29 51 6 58 5 57 13 36 37Z','#c2d4d0')+path('M51 6 57 13 36 37 32 33Z','#7c9799')+line('M31 29 51 9','#f8eed3',2),
  gather:path('M20 54 13 38 16 32 25 38 25 14q5-8 10 0v15l4-5 7 4 4 5 5 5-6 16Z','#e1b982')+path('M35 29 39 24 46 28 50 33 55 38 49 54 37 55Z','#bd8c5c',edge,1.6)+leaf(14,25,'#9ab479'),
  dodge:path('M22 8 38 8 36 32 54 41 55 50 31 56 14 46 19 35Z','#a6b5ad')+path('M22 8 38 8 37 17 20 17Z','#d6c9a4')+path('M14 46 31 56 55 50 56 57 31 62 11 51Z','#668e83')+line('M5 21h12M4 30h11M0 39h10','#e0c78c',3),
  craft:tool('hammer','#a5b5ae','#a4784a','#ead4a4')+path('M9 47 23 47 29 54 16 59 8 55Z','#7f9690'),
  use:path('M18 33 11 40 16 49 32 57 50 49 54 39 44 30 37 36 37 12q-4-6-9 0v23l-5-7Z','#deb887')+line('M15 44l16 9','#f3d6a2',2)+circle(44,18,8,'#a9c3a0')+path('M44 12v12m-6-6h12','none','#f1edcf',2.6),
  eat:meat('#b77548')+star(48,17,'#f4d399'),
  feed:path('M10 37 54 37 48 54 16 54Z','#b78e5c')+ell(32,37,22,7,'#dec298')+circle(26,33,6,'#b96361')+circle(38,31,7,'#d0836c')+leaf(30,29),
  scan:path('M35 37 52 55 58 49 40 32Z','#c1a16c')+circle(27,25,17,'#8ab3b1')+circle(27,25,12,'#bedbd0')+leaf(27,32,'#7ca467'),
  lure:circle(19,35,10,'#b96361')+circle(36,41,12,'#d28670')+leaf(31,27)+line('M50 23q8 6 0 12m5-18q12 8 0 23','#e8d3a7',2),
  analyze:book('#54778a')+star(47,13,'#ffd27a')+line('M43 31 56 43 47 51 36 40','#e6c277',2.5),
  shadow:moon()+path('M8 47Q32 34 55 11L51 25Q35 44 16 55Z','#cc9adb')+line('M14 49Q37 35 54 15','#f6dfec',2),
  sun:sun(),moon:moon(),peach:peach(),
  chipbase:peach()+star(49,13,'#ffdeb4'),chipsun:sun()+'<g transform="translate(16 16) scale(.5)">'+peach()+'</g>',chiprain:path('M32 4Q7 32 13 45 24 63 41 54 57 45 50 29Z','#92c7d8')+'<g transform="translate(18 21) scale(.46)">'+peach()+'</g>',chipstorm:path('M37 3 12 34h18l-5 26 30-35H36Z','#c7b2eb')+star(45,13,'#e9dcf5'),chipdusk:moon()+'<g transform="translate(14 21) scale(.55)">'+peach()+'</g>',chipchaos:path('M9 39Q1 13 31 8 59 4 57 32 54 52 31 54 7 52 14 31 22 17 40 22 50 32 36 41 25 45 23 34','none','#e19d83',6)+star(34,31,'#f8d8aa'),
  change:peach()+line('M7 16Q16 5 31 8m-8-6 9 6-8 6M57 48Q48 59 33 56m8 6-9-6 8-6','#e4d6a8',3),
  more:circle(13,32,5,'#dfc890')+circle(32,32,5,'#dfc890')+circle(51,32,5,'#dfc890'),
  guard:path('M32 6 54 15 50 41Q42 55 32 59 22 55 14 41L10 15Z','#8fa583')+path('M32 14 47 20 43 39Q38 48 32 52Z','#cad6b4')+star(32,30,'#f4dbab'),
  heal:bottle('#b88888')+path('M29 29h6v7h7v6h-7v7h-6v-7h-7v-6h7Z','#f1e6bd',edge,1),
  rush:path('M19 37 32 9 47 9 40 28 55 28 30 58 31 39Z','#d1c27e')+line('M6 18h16M4 29h12M8 49h15','#d7e8ca',3),
  heart:path('M32 56C22 48 4 37 6 22 8 7 24 6 32 18 40 6 56 7 58 22 60 37 42 48 32 56Z','#d8867c')+path('M9 25q6-15 19-9-3 13 4 34Q14 39 9 25Z','#c15f5f','#c15f5f',1)+line('M13 22q4-7 11-5','#f7c5a5',3),
  food:meat('#ca9b66'),mind:path('M31 9q-16-8-20 7-11 3-7 18-2 18 15 17 5 10 13 4 8 6 13-4 17 1 15-17 4-15-7-18-4-15-20-7Z','#bd9ecc')+line('M32 12v42M15 18q11-2 9 10m-14 9q8-4 14 3m25-22q-11-2-9 10m14 9q-8-4-14 3','#806d9d',2.5),
  phaseDay:path('M4 38Q32 20 60 38v16H4Z','#718d75')+circle(32,26,14,'#f4c36b')+line('M5 43h54M16 48h32','#d9b67b',2)+line('M32 4v7M9 14l7 7m39-7-7 7','#f1d49b',3),
  phaseDusk:path('M4 35Q32 21 60 35v20H4Z','#998171')+path('M15 35a17 17 0 0 1 34 0Z','#df9866')+line('M5 35h54M12 43h40m-32 7h24','#e0b28b',2),
  phaseNight:path('M4 38Q32 21 60 38v17H4Z','#52647b')+path('M38 7Q16 9 18 26 22 41 42 32 28 31 38 7Z','#d2c5ef')+star(48,13,'#f1e3b1')+line('M6 43h52','#a5a5bd',2),
  temp:path('M26 8h12v31a12 12 0 1 1-12 0Z','#d6d2b1')+path('M30 14h4v29a7 7 0 1 1-4 0Z','#ca7c68')+line('M38 17h8m-8 10h6','#e5d5b5',2),
  wet:path('M32 5Q5 36 14 48 24 62 40 55 57 48 50 31Z','#7ab5c9')+path('M16 39q6 13 17 13-13-10-11-21Z','#a9d7df')+line('M23 28 20 37','#e4edce',2.6),
  gear:armor('#818d82','#a9b29f'),
  clear:sun(),rain:path('M8 34q-7-15 7-18 9-16 22-6 13-3 19 10 13 10 2 23H11Z','#a9bec5')+line('M19 43l-4 9m17-9-4 9m17-9-4 9','#7fbbd1',3),snow:path('M8 33q-7-15 7-18 9-16 22-6 13-3 19 10 13 10 2 23H11Z','#d3ded6')+star(17,49,'#bedde2')+star(35,53,'#e4eee0')+star(49,46,'#bedde2'),
  autumn:path('M32 56 29 44 10 34 17 29 9 18 23 20 26 7 35 17 42 9 44 24 55 23 49 40 36 44Z','#d1a05d')+line('M32 53 32 18m0 15-13-9m13 9 13-10','#eac18a',2),
  spring:leaf(32,55,'#a5bc73')+circle(32,20,14,'#dbb8ca')+circle(32,20,5,'#e3bf78'),
  summer:sun()+leaf(20,58,'#87ad75'),
  winter:path('M32 6v52M8 18l48 28M8 46l48-28M22 12l10 10 10-10M22 52l10-10 10 10M8 29l13-1-4-12m30 32-4-12 13-1M8 35l13 1-4 12m30-32-4 12 13 1','none','#d6e4de',3),
  terrain0:path('M6 50 16 22 24 39 32 12 41 39 49 23 59 50Z','#92ad72')+line('M8 54h48','#d0c68c',2),
  terrain1:stoneArt(),terrain2:path('M7 51 25 13 40 51Z','#648b71')+path('M31 51 47 19 60 51Z','#93a978')+line('M25 49v10m22-11v11','#b49767',3),terrain3:path('M7 47 18 27 31 37 43 20 58 47v10H7Z','#ac9a70')+line('M12 47h40','#dfc892',2),
  cave:path('M6 57V37Q13 6 32 6 51 6 58 37v20Z','#71818a')+path('M19 57V37q13-20 26 0v20Z','#39474e')+line('M22 46h20m-17 6h14','#aaa68b',2)
 };
 function stoneArt(){return path('M8 42 15 22 32 10 49 21 57 42 45 55 21 55Z','#929c95')+path('M15 22 32 10 49 21 33 29Z','#c3c5b2')+line('M33 29l-12 26m12-26 12 26','#69766d',2)}
 const wrap=(body,withShadow=false)=>'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" aria-hidden="true">'+(withShadow?shadow:'')+body+'</svg>';
 const cache=new Map();
 function art(key){if(!A[key])return null;if(!cache.has(key))cache.set(key,'url("data:image/svg+xml,'+encodeURIComponent(wrap(A[key]))+'")');return cache.get(key)}
 function item(key){return M[key]?wrap(M[key],true):null}
 function itemUrl(key){const k='item:'+key;if(!M[key])return null;if(!cache.has(k))cache.set(k,'url("data:image/svg+xml,'+encodeURIComponent(item(key))+'")');return cache.get(k)}
 return {art,item,itemUrl,keys:Object.keys(M),actionKeys:Object.keys(A)};
})();
