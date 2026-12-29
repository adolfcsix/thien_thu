test('PARADOX update retains old installed cache on missing Survival, then installs both modes offline',async()=>{
 const h=harness(),g=released.find(x=>x.id==='paradox'),prior='xi:'+scope+':game:paradox:0.39.1',marker=scope+'__xi_internal__/paradox/manifest';
 // Simulate a previously installed, valid marker (old content is a sentinel, not reconstructed).
 const oldFiles=[g.entry,'games/paradox/music.js','games/paradox/music.css','games/paradox/paradox-theme.mp3'];
 const oldBytes=new Map(oldFiles.map(p=>[scope+p,new Response('old:'+p)]));
 oldBytes.set(marker,new Response(JSON.stringify({id:'paradox',version:'0.39.1',files:oldFiles,bytes:100,installedAt:1})));h.maps.set(prior,oldBytes);
 await h.event('install');await h.event('activate');assert.equal((await h.rpc('DETAILS')).value.paradox.installedVersion,'0.39.1');
 h.setFail('games/paradox/survival.html');assert.equal((await h.rpc('UPDATE','paradox')).ok,false);assert(h.maps.has(prior));assert.equal((await h.rpc('DETAILS')).value.paradox.installedVersion,'0.39.1');
 h.setFail('');assert.equal((await h.rpc('UPDATE','paradox')).ok,true);assert(h.maps.has(prior));assert.equal((await h.rpc('DETAILS')).value.paradox.installedVersion,g.version);
 h.setOnline(false);for(const p of [g.entry,'games/paradox/survival.html']){const r=await h.event('fetch',{request:new Request(scope+p)});assert.equal(r.status,200);assert.equal(Buffer.compare(Buffer.from(await r.arrayBuffer()),readFileSync(new URL('../site/'+p,import.meta.url))),0)}
});
