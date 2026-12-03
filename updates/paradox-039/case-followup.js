/* Second investigation phase: corroboration, not a second copy of the first answer. */
const followup42={
 17:{name:'Dấu niêm phong',notes:['Ba túi niêm phong có dấu Trăng, Lá, Sao. Chỉ túi cần kiểm tra mang dấu không có góc nhọn.','Sổ vật chứng: dấu Lá có đầu nhọn; dấu Sao có năm góc; dấu Trăng là hình tròn không góc.'],question:'Túi nào cần mở để kiểm tra?',answers:['Túi Lá','Túi Trăng','Túi Sao'],correct:1,explain:'Chỉ dấu Trăng không có góc nhọn.'},
 18:{name:'Địa chỉ thất lạc',notes:['Ba nơi nhận thư: Tháp, Bến, Vườn. Thư đỏ không gửi ra bến.','Thư xanh gửi tới Tháp. Mỗi nơi nhận đúng một thư; thư vàng gửi tới Bến.'],question:'Thư đỏ phải chuyển tới đâu?',answers:['Tháp','Bến','Vườn'],correct:2,explain:'Tháp và Bến đã nhận thư xanh và vàng. Thư đỏ tới Vườn.'},
 19:{name:'Đường đi của người giao hàng',notes:['Sau khi xếp quầy, người giao hàng bắt đầu từ quầy Bánh. Chỉ đi qua quầy kề cạnh, không đi chéo.','Người đó ghé Hoa trước khi ghé Trà và kết thúc ở Sách, không ghé lại quầy nào.'],question:'Tuyến giao hàng hợp lệ?',answers:['Bánh → Trà → Hoa → Sách','Bánh → Hoa → Trà → Sách','Bánh → Sách → Hoa → Trà'],correct:1,explain:'Bánh ở tây bắc, Hoa đông bắc, Trà đông nam và Sách tây nam; tuyến này đi qua các cạnh.'},
 20:{name:'Kiểm tra độ tin cậy',notes:['Mâu thuẫn giữa lời kể và dấu giờ chỉ cho thấy hai thông tin không đồng nhất.','Không có nhân chứng về ý định của An, cũng chưa kiểm tra đồng hồ cá nhân của An.'],question:'Kết luận nào có đủ căn cứ?',answers:['An chắc chắn cố ý nói dối','Vé và lời kể của An không khớp','Người gác chắc chắn sửa vé'],correct:1,explain:'Chứng cứ đủ để xác định mâu thuẫn, không đủ để xác định động cơ.'},
 21:{name:'Thứ tự phục hồi',notes:['Cầu thiếu ván giữa; hồ dâng cao. Người sửa cầu chỉ được vào khu vực sau khi nước hạ dưới vạch an toàn.','Đèn đang sáng và không cản đường. Không cần tắt đèn để sửa cầu.'],question:'Việc nào phải thực hiện trước khi sửa cầu?',answers:['Tắt đèn','Hạ nước xuống mức an toàn','Thay chiếc ghế'],correct:1,explain:'Điều kiện an toàn về mực nước phải được đáp ứng trước.'},
 22:{name:'Bóng kiểm chứng',notes:['Nguồn sáng cố định ở B2. Một cọc mới đứng tại B1, ngay phía bắc nguồn sáng.','Bóng kéo dài từ chân cọc theo đường ra xa nguồn, không có nguồn sáng thứ hai.'],question:'Bóng cọc B1 hướng về đâu?',answers:['Nam','Đông','Bắc'],correct:2,explain:'B1 ở phía bắc B2, nên bóng kéo dài về bắc.'},
 23:{name:'Gương của người gác',notes:['Mira dựng thêm một gương ngang. Gương ngang đổi bắc thành nam và nam thành bắc, giữ nguyên đông và tây.','Mũi tên gốc chỉ về đông bắc. Gương thứ hai dựng thẳng, đổi đông và tây, giữ nguyên bắc và nam.'],question:'Sau hai lần phản chiếu, mũi tên hướng nào?',answers:['Tây nam','Đông nam','Tây bắc'],correct:0,explain:'Gương ngang cho đông nam, gương đứng cho tây nam.'},
 24:{name:'Đơn hàng cuối của thợ kim hoàn',notes:['Lá nặng 1 đơn vị, Đá nặng 2, Trăng nặng 3, Sao nặng 5. Mỗi dấu chỉ có một bản.','Người thợ cần đúng hai dấu khác nhau, tổng khối lượng 7 đơn vị để cân kiện hàng.'],question:'Chọn hai dấu nào?',answers:['Lá và Sao','Đá và Sao','Đá và Trăng'],correct:1,explain:'Đá 2 + Sao 5 = 7.'},
 25:{name:'Biên nhận bưu kiện',notes:['Người đưa thư đã giao kiện giấy. Mira ghi rằng kiện cần giữ khô và người nhận phải xác nhận đúng dấu.','Dấu biên nhận khớp kiện hàng; nhưng dấu nhận chưa được ghi vào sổ của Mira.'],question:'Bước nào hoàn tất giao nhận?',answers:['Gửi lại kiện hàng','Đổi đường giao','Ghi dấu biên nhận vào sổ'],correct:2,explain:'Kiện đã tới đúng nơi; cần hoàn tất sổ nhận, không gửi lại.'},
 26:{name:'Phiên trực tiếp theo',notes:['Người gác đã thắp đèn. Ca đêm cần cả đèn sáng và bưu kiện đã đóng dấu, giao đúng bến.','Mira xác nhận đóng dấu; người đưa thư đã giao; người gác xác nhận đèn sáng.'],question:'Có đủ điều kiện bàn giao ca trực chưa?',answers:['Đủ cả ba điều kiện','Thiếu dấu của Mira','Phải tắt đèn trước'],correct:0,explain:'Dấu, giao nhận và đèn đều được xác nhận. Có thể bàn giao.'}
}; 
const followPoints42=[{x:850,y:185,name:'Chứng cứ bổ sung I'},{x:850,y:570,name:'Chứng cứ bổ sung II'},{x:915,y:285,name:'Bàn kiểm chứng'}];
const followState42={mask:0,solved:false,errors:0};
function resetFollow42(){Object.assign(followState42,{mask:0,solved:false,errors:0})}
function currentFollow42(){return scene==='room'&&followup42[stageIndex]&&(stageIndex<23?caseSolved23:opened())?followup42[stageIndex]:null}
function canFinishFollow42(){return !followup42[stageIndex]||followState42.solved}
function nearFollow42(){if(!currentFollow42()||followState42.solved)return null;let i=followPoints42.findIndex(a=>dist(p,a)<52);return i<0?null:{type:'follow42',index:i,name:followPoints42[i].name}}
function actFollow42(i){
 const data=currentFollow42();if(!data)return;
 if(i<2){followState42.mask|=1<<i;notice(followPoints42[i].name,data.notes[i]);hud();invalidate();return}
 if(followState42.mask!==3){notice(data.name,'Hãy kiểm tra cả hai chứng cứ bổ sung trước.');return}
 notice(data.name,data.question,'case');const root=$('extra');root.className='stack40';
 for(const [index,answer] of data.answers.entries()){const b=button40(answer,()=>{if(index!==data.correct){followState42.errors++;feedback.textContent='Chưa đủ căn cứ. Đọc lại hai chứng cứ và thử lại.';return}followState42.solved=true;notice('Kiểm chứng hoàn tất',data.explain+' Hãy tới mảnh thời gian.');hud();invalidate()});root.append(b)}
 const feedback=text40('p','');feedback.setAttribute('role','status');root.append(feedback);
}
function drawFollow42(){
 if(!currentFollow42()||followState42.solved)return;
 for(const [i,a] of followPoints42.entries()){const ready=i===2?followState42.mask===3:!!(followState42.mask&(1<<i));ellipse(ctx,a.x,a.y+12,24,9,'#1c3033');rect(ctx,a.x-18,a.y-20,36,29,ready?'#82a38a':'#9d8962');rect(ctx,a.x-12,a.y-24,24,22,'#e3d4ac');for(let k=0;k<3;k++)rect(ctx,a.x-8,a.y-19+k*5,15,1,'#7f7157');label(a.x,a.y+25,i===2?'KIỂM CHỨNG':(ready?'✓ ':'')+'CHỨNG CỨ '+(i+1))}
}
function hudFollow42(){const data=currentFollow42();if(!data)return;if(followState42.solved){$('hint').textContent='Hồ sơ đã được kiểm chứng. Đến mảnh thời gian.';return}$('hint').textContent='Thử thách ban đầu đã xong. Kiểm tra hai chứng cứ mới, rồi tới bàn kiểm chứng.';$('route').textContent='Kiểm chứng · '+(Number(!!(followState42.mask&1))+Number(!!(followState42.mask&2)))+'/2 dấu vết · Sai '+followState42.errors}
