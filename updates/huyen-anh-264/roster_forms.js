const RosterForms = (() => {
  const fusionSource = 'Dragon Ball Z · dung hợp Namếc; chiêu chuyển thể';
  const androidSource = 'Dị bản SHADOW BLADE · chế độ vận hành của Số 18';
  const namekSource = 'Dị bản SHADOW BLADE · chiêu của Piccolo';
  const friezaSource = 'Dragon Ball Z · Namek; chiêu chuyển thể';
  const added = [
    {name:'Piccolo · Dung hợp Nail',race:2,level:3,route:1,attack:1.42,speed:1.11,guard:.11,cost:.13,
      colors:['#67945d','#9de98c','#e8ffcb'], garment:'#5a527e', shape:[1.03,1.04], source:'Dragon Ball Z · Namek'},
    {name:'Piccolo · Dung hợp Kami',race:2,level:4,route:5,attack:1.64,speed:1.14,guard:.18,cost:.16,
      colors:['#557d51','#a8d587','#f2ffd0'], garment:'#403961', shape:[1.07,1.06], source:'Dragon Ball Z · Cell'},
    {name:'Số 18 · Lõi Hộ Vệ',race:4,level:3,route:1,attack:1.33,speed:1.02,guard:.20,cost:.10,
      colors:['#356295','#a0e4ff','#e6fbff'], garment:'#394b72', shape:[1,1], source:androidSource},
    {name:'Số 18 · Song Lõi Đồng Bộ',race:4,level:6,route:16,attack:1.88,speed:1.24,guard:.14,cost:.20,
      colors:['#66509e','#e0a8f8','#fff2ff'], garment:'#553a72', shape:[1,1], source:androidSource},
    {name:'Frieza · Dạng 1',race:3,level:2,route:1,attack:1.24,speed:1.04,guard:.10,cost:.10,
      colors:['#71416f','#da88b8','#fff0f7'], garment:'#7b4884', skin:'#d99ab3', shape:[.88,.91], crest:'short', source:'Dragon Ball Z · Namek'},
    {name:'Frieza · Dạng 2',race:3,level:3,route:3,attack:1.47,speed:1.03,guard:.17,cost:.14,
      colors:['#87436c','#fe9cbe','#ffedf4'], garment:'#68316c', skin:'#d28ba2', shape:[1.28,1.16], crest:'tall', source:'Dragon Ball Z · Namek'},
    {name:'Frieza · Dạng 3',race:3,level:4,route:4,attack:1.58,speed:1.20,guard:.10,cost:.15,
      colors:['#54478c','#b4a7ff','#f1eaff'], garment:'#624585', skin:'#e6d7ef', shape:[1.12,1.02], crest:'long', source:'Dragon Ball Z · Namek'},
    {name:'Frieza · Dạng Cuối Giải Phóng',race:3,level:4,route:4,attack:1.71,speed:1.19,guard:.12,cost:.17,
      colors:['#663394','#c69aff','#f8edff'], garment:'#59437b', skin:'#eee9f2', shape:[.99,1.02], source:'Dragon Ball Z · Namek'},
    {name:'Frieza · Toàn Công Suất 100%',race:3,level:5,route:4,attack:1.86,speed:1.10,guard:.19,cost:.23,
      colors:['#743a92','#efafed','#ffdfff'], garment:'#634183', skin:'#ede0f2', shape:[1.25,1.09], source:'Dragon Ball Z · Namek'}
  ];
  const profiles = Object.freeze(Object.fromEntries(added.map((form,i)=>[44+i,form])));
  const techniques = {
    16:[['makanko','Makankosappo · Khai Tiềm Năng',230,29,6.0,namekSource,{pierce:true}]],
    17:[['lightGrenade','Long Ấn Phản Chấn',278,35,7.8,namekSource,{radius:92}]],
    18:[['bomb','Chấn Địa Cự Long',285,36,8.5,namekSource,{radius:164,hpCost:0}]],
    27:[['rootbeam273','Xuyên Quang Namếc',246,30,6.4,namekSource,{pierce:true}]],
    31:[['plasmaShield','Lá Chắn Tái Tạo · Lõi Vô Hạn',0,15,6.0,androidSource,{guardSeconds:4.8}]],
    34:[['heal','Diệp Giáp · Hồi Sinh',0,22,8.2,namekSource,{healScale:1.32}]],
    35:[['bomb','Hổ Phách · Cự Thể Giáng',263,34,7.8,namekSource,{radius:151,hpCost:0}]],
    38:[['rail','Xung Lam · Xuyên Tuyến',246,26,5.7,androidSource,{pierce:true}]],
    39:[['plasmaShield','Màn Chắn Tách Pha',0,26,7.5,androidSource,{guardSeconds:5.4}]],
    42:[['deathSaucer','Đĩa Tử Vong Hoàng Kim',268,34,6.7,'Dị bản SHADOW BLADE · Golden Frieza',{pierce:true}]],
    43:[['blackPlanet','Hắc Cầu Tận Diệt',320,46,8.8,'Dị bản SHADOW BLADE · Black Frieza',{radius:113}]],
    44:[['makanko','Makankosappo · Hợp Lực Nail',223,26,5.9,fusionSource,{pierce:true}],
        ['heal','Tái Sinh Namếc',0,19,7.2,fusionSource,{healScale:1.25}]],
    45:[['hellzone','Hellzone Grenade · Vòng Vây',258,30,6.6,'Dragon Ball Z · Piccolo đấu Số 17',{radius:85}],
        ['lightGrenade','Light Grenade · Hội Tụ Kami',269,33,7,fusionSource,{radius:70}]],
    46:[['plasmaShield','Lá Chắn Lõi Hộ Vệ',0,17,6.5,androidSource,{guardSeconds:4.6}],
        ['androidDisc','Kienzan · Đĩa Cắt Phản Công',227,22,5.5,androidSource,{pierce:true}]],
    47:[['androidWave','Photon Strike · Song Lõi',273,32,6.9,androidSource],
        ['barrage','Accel Dance · Liên Kích Đồng Bộ',252,28,6.0,androidSource,{hits:4}]],
    48:[['deathFinger','Tia Tử Vong · Kìm Nén',192,14,3.8,friezaSource],
        ['deathBall','Cầu Khí Tử Vong',222,27,5.7,friezaSource]],
    49:[['blackStrike','Giáp Sừng · Trọng Kích',246,24,5.1,friezaSource],
        ['bomb','Sóng Chấn Dạng 2',255,30,6.7,friezaSource,{radius:134,hpCost:0}]],
    50:[['barrage','Liên Xạ Tử Quang',251,25,5.2,friezaSource,{hits:5}],
        ['deathFinger','Tử Quang Xuyên Tuyến',223,19,4.5,friezaSource,{pierce:true}]],
    51:[['deathSaucer','Death Saucer · Dạng Cuối',259,30,6.1,friezaSource,{pierce:true}],
        ['deathFinger','Death Beam · Điểm Xạ',226,18,4.1,friezaSource]],
    52:[['blackStrike','Trọng Quyền · Toàn Công Suất',282,28,5.9,friezaSource],
        ['blackPlanet','Cầu Nổ Toàn Lực',302,41,8.2,'Dị bản SHADOW BLADE · Frieza 100%',{radius:102}]]
  };
  function moves(form) {
    return (techniques[form]||[]).map(([base,name,damage,cost,cool,source,stats],index)=>({
      id:'roster-'+form+'-'+index, base, name, source,
      accent:profiles[form]?.colors[1], stats:{damage,cost,cool,...stats}
    }));
  }
  return {profiles,moves};
})();
