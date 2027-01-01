const scope=self.registration.scope;
const entry=new URL('index.html',scope).href;
const cache='xi:paradox-preview:'+scope+':0.38-ea1';
self.addEventListener('install',event=>event.waitUntil(self.skipWaiting()));
self.addEventListener('activate',event=>event.waitUntil(self.clients.claim()));
self.addEventListener('fetch',event=>{
  const url=new URL(event.request.url);
  if(event.request.mode!=='navigate'||![scope,entry].includes(url.origin+url.pathname))return;
  event.respondWith((async()=>{
    try{return await fetch(event.request,{cache:'no-store'})}
    catch(error){
      const saved=await caches.match(entry,{cacheName:cache});
      if(saved)return saved;
      throw error;
    }
  })());
});
