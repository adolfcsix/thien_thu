// Cyclic smoothstep: dusk lasts the existing 22% of the day (52.8 s
// at DAY=240), dawn spans the day boundary. No changes to game rules.
function solar93(time){
 const n=((time%DAY)+DAY)%DAY/DAY;
 const ease=(a,b,v)=>{const u=Math.max(0,Math.min(1,(v-a)/(b-a)));return u*u*(3-2*u)};
 const night=n<.06?1-ease(-.06,.06,n):n>=.94?1-ease(.94,1.06,n):ease(.55,.77,n);
 const dusk=ease(.55,.77,n);
 const dawn=n<.06?ease(-.06,.06,n):n>=.94?ease(.94,1.06,n):0;
 const warm=.22*4*dusk*(1-dusk)+.10*4*dawn*(1-dawn);
 return {night,warm,maskAlpha:night*224/255,part:n};
}
