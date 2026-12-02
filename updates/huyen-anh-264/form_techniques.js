const FormTechniques = (() => {
  // Each form gets a separate move key. Base move IDs reuse the appropriate animation and hit pipeline.
  const signatures = [
    ['godBlast', 'Khẩu Pháo Đại Viên', 'Dragon Ball · Đại Viên', 248],
    ['finalFlash271', 'Final Flash · Siêu Xayda', 'Dragon Ball Z · Vegeta đấu Cell', 276],
    ['bomb', 'Final Explosion · Quyết tử', 'Dragon Ball Z · Vegeta đấu Majin Buu', 305],
    ['dragonFist', 'Long Quyền · Siêu Xayda 3', 'Dragon Ball Z · Wrath of the Dragon', 267],
    ['bind', 'Thần Phược Đỏ', 'Dị bản SHADOW BLADE', 35],
    ['galickCannon', 'Galick Gun Lam Thần', 'Dị bản SHADOW BLADE · Vegeta Blue', 260],
    ['ssj4Beam271', 'Kamehameha ×10 · Toàn lực', 'Dragon Ball GT', 280],
    ['superKame', 'Kamehameha · Né đòn Vô Cực', 'Dragon Ball Super · chuyển thể', 276],
    ['hakaiBall271', 'Hủy Diệt Cầu · Bản Ngã', 'Dragon Ball Super · chuyển thể', 279],
    ['warpKame', 'Kamehameha Lướt Khí', 'Dragon Ball Super · Vô Cực Điềm Báo', 253],
    ['giganticRoar', 'Gigantic Roar · Cuồng Nộ', 'Broly · bản chuyển thể', 281],
    ['bomb', 'Final Explosion · Lam Tiến Hóa', 'Dragon Ball Super · Vegeta đấu Toppo', 318],
    ['roseScythe', 'Thần Liềm Xé Không Gian', 'Dragon Ball Super · chuyển thể', 261],
    ['ssj4Beam271', 'Kamehameha Đại Ma Giới', 'Dragon Ball DAIMA · chuyển thể', 280],
    ['masenko', 'Masenko Giải Phóng', 'Dị bản SHADOW BLADE · theo lối đánh Gohan', 235],
    ['beastBeam271', 'Makankosappo · Nộ Thú', 'Dragon Ball Super: Super Hero', 302],
    ['hellzone', 'Hellzone Grenade · Vây Diệt', 'Dị bản SHADOW BLADE · chiêu của Piccolo', 249],
    ['lightGrenade', 'Light Grenade · Long Ấn Cam', 'Dị bản SHADOW BLADE · chiêu của Piccolo', 285],
    ['bomb', 'Địa Chấn Namếc Khổng Lồ', 'Dị bản SHADOW BLADE', 290],
    ['combo', 'Phản Kích Chân Ngã', 'Dị bản SHADOW BLADE · Vô Cực Chân Thực', 270],
    ['kaiokenWave', 'Kamehameha Lam Hỏa', 'Dragon Ball Super · chuyển thể', 281],
    ['galickVolley', 'Mưa Khí Đạn Nộ Long', 'Dị bản SHADOW BLADE', 250],
    ['dragonFist', 'Long Quyền Phá Giới Hạn', 'Dị bản SHADOW BLADE', 291],
    ['roseScythe', 'Hồng Liêm Tam Ảnh', 'Dị bản SHADOW BLADE', 287],
    ['darkBeam', 'Lam Quang Trấn Tà', 'Dị bản SHADOW BLADE', 271],
    ['kaiokenWave', 'Kamehameha · Kaioken ×20', 'Dragon Ball Z · chuyển thể', 265],
    ['kame', 'Kamehameha Tĩnh Khí', 'Dị bản SHADOW BLADE', 238],
    ['makanko', 'Xuyên Ma Quang Thần Khí', 'Dị bản SHADOW BLADE', 275],
    ['kaiokenWave', 'Lam Hỏa · Song Xung', 'Dị bản SHADOW BLADE', 290],
    ['destructionWave', 'Hakai · Phá Hủy Thần Lực', 'Dragon Ball Super · cảm hứng từ Thần Hủy Diệt', 300],
    ['drain', 'Ma Thực Hấp Sinh', 'Dị bản SHADOW BLADE', 239],
    ['androidDisc', 'Song Kienzan · Vô Hạn', 'Dị bản SHADOW BLADE · lấy cảm hứng từ Số 18', 247],
    ['sunbeam273', 'Liệt Dương Phá Trận', 'Dị bản SHADOW BLADE', 237],
    ['combo', 'Bạch Vũ · Phản Kích Tam Đoạn', 'Dị bản SHADOW BLADE', 253],
    ['rootbeam273', 'Xuyên Diệp Phá Giáp', 'Dị bản SHADOW BLADE', 244],
    ['bomb', 'Hổ Phách · Nện Địa Mạch', 'Dị bản SHADOW BLADE', 282],
    ['moonorb273', 'Huyết Nguyệt Tàn Quang', 'Dị bản SHADOW BLADE', 260],
    ['deathSaucer', 'U Uyên Luân Trảm', 'Dị bản SHADOW BLADE', 272],
    ['arcrail273', 'Lôi Xạ Xung Lam', 'Dị bản SHADOW BLADE', 253],
    ['androidWave', 'Phản Vật Chất · Phá Tầng', 'Dị bản SHADOW BLADE', 283],
    ['judgment273', 'Thiên Quan Giáng Lôi', 'Dị bản SHADOW BLADE', 283],
    null,
    ['goldenRay', 'Death Beam · Hoàng Kim Liên Xạ', 'Dị bản SHADOW BLADE · Golden Frieza', 274],
    ['blackStrike', 'Hắc Quyền · Nhất Kích', 'Dragon Ball Super · chuyển thể', 325]
  ];
  const zeno = [
    {id:'zenoErase30', base:'destructionWave', name:'Xóa Hiện Hữu · 30%', source:'Zeno · mức giải phóng của game',
     accent:'#98d9ff', stats:{kind:'blast', erasure:.30, needs:false, hpCost:0, cost:35, cool:13, radius:155, wind:.75, impact:1.03, duration:1.53}},
    {id:'zenoErase100', base:'judgment273', name:'Xóa Dòng Thời Gian · 100%', source:'Zeno · arc Trunks Tương Lai; mức giải phóng của game',
     accent:'#e6b8ff', stats:{kind:'blast', erasure:1, needs:false, hpCost:0, cost:70, cool:25, radius:265, wind:1.20, impact:1.55, duration:2.18}}
  ];
  const zenoNote = 'Dị bản Zeno. 30% và 100% là mức giải phóng trong game. Tuyệt kỹ chỉ tác động lên kẻ địch trong tầm.';
  function personal(form) {
    if (form === 41) return zeno;
    const entry = signatures[form];
    const extras = RosterForms.moves(form);
    if (!entry) return extras;
    const [base, name, source, damage] = entry;
    const stats = {damage, cost:32, cool:6};
    if (base === 'bomb') Object.assign(stats, {radius:150, hpCost:[2,11].includes(form)?.20:0});
    if ([19,31,33,42].includes(form)) stats.hits = 3;
    return [{id:'signature'+form, base, name, source, stats},...extras];
  }

  const pairTechniques = {
    potara:{
      '1':['vegitoSpirit','Spirit Sword · Super Vegito','Dragon Ball Z · chuyển thể'],
      '5':['vegitoFinal','Final Kamehameha · Vegito Blue','Dragon Ball Super'],
      '11':['vegitoFinal','Final Kamehameha · Lam Tiến Hóa','Dị bản SHADOW BLADE']
    },
    dance:{
      '1':['gogetaStar','Stardust Breaker · Gogeta','Fusion Reborn · chuyển thể'],
      '5':['gogetawave272','Kamehameha · Gogeta Blue Toàn Lực','Dragon Ball Super: Broly'],
      '6':['gogetaHundred','Big Bang Kamehameha ×100','Dragon Ball GT · chuyển thể'],
      '22':['gogetaHundred','Tinh Quang Phá Giới Hạn','Dị bản SHADOW BLADE']
    }
  };
  function fusion(method, form, raceId, pair) {
    const dance = method === 'dance';
    const move = pair && pairTechniques[method][form];
    const base = dance?'gogetashot272':'vegitoblade272';
    const state = form >= 0 ? ArsenalSprite.forms[form].n : raceNames[raceId];
    const [attack, name, source] = move || [base, (dance?'Tinh Vũ Đồng Điệu':'Lưỡng Cực Trảm')+' · '+state, 'Dị bản SHADOW BLADE'];
    return {id:'bond-'+method+'-'+form, base:attack, name, source, fusion:true,
      accent:ArsenalSprite.forms[form]?.hi, stats:{damage:form>=0?299:246,cost:40,cool:8}};
  }

  function erase(s, h, a, hit, loot) {
    // Keep safe zones, encounter phases and normal defeat rewards in the combat pipeline.
    if (s.x <= 210 || safeHome271(s.m)) return;
    const targets = h.mobs.filter(m => m.hp > 0 && m.x > 210 &&
      Math.hypot(m.x - s.x, m.y - s.y) <= a.f.radius && Environment97.revealed(s,m))
      .sort((a,b) => Math.hypot(a.x-s.x,a.y-s.y)-Math.hypot(b.x-s.x,b.y-s.y)).slice(0,6);
    for (const m of targets) {
      const amount = m.boss53 || m.elite
        ? Math.min(a.f.erasure === 1 ? 680 : 350, Math.max(1,m.max*a.f.erasure*.18))
        : Math.min(a.f.erasure === 1 ? 1500 : 450, Math.max(1,m.hp*a.f.erasure));
      CombatVFX65.record(a,m,hit(s,h,m,amount,'darkorb',loot));
    }
  }

  function drawErasure(c, s, a, h, soft) {
    const age = h.time-a.start;
    const pulse = Math.max(0,Math.min(1,(age-a.f.wind)/.65));
    const charge = Math.max(0,Math.min(1,age/a.f.wind));
    const radius = 18+Math.max(0,a.f.radius-18)*pulse;
    const fade = 1-pulse*.84;
    c.save();c.translate(s.x,s.y-43);c.globalAlpha*=Math.max(0,fade);
    c.lineWidth = soft?2:4;
    for(let i=0;i<(soft?2:4);i++) {
      c.strokeStyle=i%2?a.f.fusionAccent:'#f6eeff';
      c.beginPath();c.ellipse(0,0,radius*(.72+i*.08),radius*(.34+i*.06),0,0,Math.PI*2);c.stroke();
    }
    c.fillStyle=a.f.fusionAccent;
    for(let i=0;i<(soft?12:24);i++) {
      const angle=i*2.39996+age*.3, distance=radius*(.75+(i%5)*.06), size=2+charge*(i%3);
      c.fillRect(Math.cos(angle)*distance,Math.sin(angle)*distance*.46,size,size);
    }
    c.restore();
  }

  return {personal,fusion,zenoNote,erase,drawErasure};
})();
