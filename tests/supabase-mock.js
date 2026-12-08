// Heartbeat: wie echtes Supabase verschwindet ein Tab ohne Abmeldung nach ~4 s aus der Presence.
window.supabase={createClient(){return {channel(name,opts){return new MockCh(name,opts)},removeChannel(c){c.close()}}}};
class MockCh{constructor(name,opts){this.n=name;this.key=(opts&&opts.config&&opts.config.presence&&opts.config.presence.key)||String(Math.random());this.h=[];this.pres={};this.mine=null;this.bc=new BroadcastChannel('mock-'+name);this.bc.onmessage=e=>this._in(e.data);this.seen={};this.hb=setInterval(()=>{if(this.mine)this.bc.postMessage({k:'pj',key:this.key,p:this.mine,hb:1});const now=Date.now();let ch=0;for(const k in this.pres)if(k!==this.key&&now-(this.seen[k]||now)>4000){delete this.pres[k];delete this.seen[k];ch=1}if(ch)this._sync()},1000)}
 on(type,f,cb){this.h.push({type,ev:f.event,cb});return this}
 subscribe(cb){setTimeout(()=>{cb('SUBSCRIBED');this.bc.postMessage({k:'pq'})},50);return this}
 send({event,payload}){this.bc.postMessage({k:'b',event,payload});return Promise.resolve('ok')}
 track(p){this.mine=p;this.pres[this.key]=[p];this.bc.postMessage({k:'pj',key:this.key,p});this._sync();return Promise.resolve()}
 untrack(){delete this.pres[this.key];try{this.bc.postMessage({k:'pl',key:this.key})}catch(e){}this.mine=null;return Promise.resolve()}
 presenceState(){return JSON.parse(JSON.stringify(this.pres))}
 close(){this.untrack();clearInterval(this.hb);this.bc.close()}
 _in(d){if(d.k==='b'){this.h.filter(x=>x.type==='broadcast'&&x.ev===d.event).forEach(x=>x.cb({payload:JSON.parse(JSON.stringify(d.payload))}))}
  else if(d.k==='pj'){const nw=!this.pres[d.key];this.seen[d.key]=Date.now();this.pres[d.key]=[d.p];if(nw||!d.hb)this._sync()}else if(d.k==='pl'){delete this.pres[d.key];this._sync()}else if(d.k==='pq'){if(this.mine)this.bc.postMessage({k:'pj',key:this.key,p:this.mine})}}
 _sync(){setTimeout(()=>this.h.filter(x=>x.type==='presence').forEach(x=>x.cb()),0)}}
