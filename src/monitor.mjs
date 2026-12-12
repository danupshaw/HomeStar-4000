const HS_FINISH=['timer','finished'].join('.'),HS_CANCEL=['timer','cancelled'].join('.');
// A single owner per active dashboard profile. Optional adapters supply data
// only. Rendering, acknowledgement and explicit user actions stay local.
let hsMonitor=null,hsReleaseTimer;
function hsAttach(h,cfg,card){
 clearTimeout(hsReleaseTimer);
 if(!hsMonitor||hsMonitor.gen!==hsSync.generation||hsMonitor.connection!==h.connection){
  const reconnect=hsMonitor&&hsMonitor.gen===hsSync.generation;
  hsMonitor?.dispose();
  hsMonitor=new HSForeground(h,cfg);if(reconnect)hsMonitor.refresh();
 }
 hsMonitor.h=h;hsMonitor.host=card;
 if(card instanceof HomeStar4000||!hsMonitor.cfg)hsMonitor.cfg=cfg;
 hsMonitor.request();
}
function hsDetach(card){
 hsSync.cards.delete(card);
 if(![...hsSync.cards].some(c=>c.isConnected)){
  clearTimeout(hsReleaseTimer);
  hsReleaseTimer=setTimeout(()=>{hsMonitor?.dispose();hsMonitor=null;},1200);
 }
}
function hsTimerSource(local,adapter){
 return adapter?.available&&adapter.selected?adapter:local;
}
function hsTimerStamp(t){return JSON.stringify([t.source,t.key,t.end]);}
function hsAlertText(t){
 return ({expected:'Expected expiration',reported:'Provider reported expiration',gap:'Deadline passed during interruption · outcome unknown'})[t.reason]+(t.cleared?' · provider cleared':'');
}
class HSForeground {
 constructor(h,cfg){
  this.gen=hsSync.generation;this.connection=h.connection;this.h=h;this.cfg=cfg;
  this.cleanup=[];this.versions=new Map();this.samples=new Map();this.lost=new Set();
  this.commands=new Map();this.events=new Map();
  this.storage=hsAccountKey()+'.foreground.v1';
  this.alerts=[];this.prior=[];this.done=new Map();this.gap=true;
  this.status='Awaiting refreshed information';
  try{
   const saved=JSON.parse(sessionStorage.getItem(this.storage)||localStorage.getItem(this.storage));
   if(!Array.isArray(saved?.prior)||!Array.isArray(saved.alerts)||!Array.isArray(saved.done))throw Error('No snapshot');
   if(saved?.at>Date.now()-86400000){
    this.prior=saved.prior;this.alerts=saved.alerts;this.done=new Map(saved.done);
   }
  }catch{}
  this.online=h.connected!==false&&h.connection?.connected!==false;
  const on=(obj,name,fn)=>{
   if(!obj?.addEventListener)return;
   obj.addEventListener(name,fn);this.cleanup.push(()=>obj.removeEventListener?.(name,fn));
  };
  const interrupt=()=>{this.gap=true;this.status='Interrupted';clearTimeout(this.deadline);this.lastSaved=null;this.save();};
  const recover=()=>{
   interrupt();this.status='Awaiting refreshed information';
   this.refresh();this.request();
  };
  on(window,HS_PREF_EVENT,()=>this.request());
  on(window,'pagehide',interrupt);on(window,'pageshow',recover);
  on(document,'visibilitychange',()=>document.hidden?interrupt():recover());
  on(window,'offline',()=>{this.online=false;interrupt();});
  on(window,'online',()=>{this.online=this.connection?.connected!==false;recover();});
  on(this.connection,'disconnected',()=>{this.online=false;interrupt();});
  on(this.connection,'ready',()=>{this.online=true;recover();});
  const subscribe=(type,fn)=>{
   if(!this.connection?.subscribeEvents)return;
   Promise.resolve().then(()=>this.connection.subscribeEvents(e=>{if(!this.closed)fn(e);},type))
    .then(off=>{if(typeof off==='function')this.closed?off():this.cleanup.push(off);}).catch(()=>{this.limited=true;});
  };
  for(const k of ['entity','device','area','label'])subscribe(k+'_registry_updated',()=>this.refresh());
  for(const k of [HS_FINISH,HS_CANCEL,'alexa_media_notification_event'])subscribe(k,e=>this.event(k,e));
 }
 refresh(){
  clearTimeout(this.registryTimer);
  this.registryTimer=setTimeout(()=>{if(!this.closed)hsLoadRegistry(this.h,this.gen);},100);
 }
 request(){
  if(this.queued||this.closed)return;
  this.queued=true;queueMicrotask(()=>{this.queued=false;this.sync();});
 }
 dispose(){
  this.closed=true;for(const cmd of this.commands.values())cmd.finish?.();clearTimeout(this.registryTimer);clearTimeout(this.deadline);
  for(const off of this.cleanup)try{Promise.resolve(off()).catch(()=>{});}catch{}
  this.save();
 }
 save(){
  if(!this.started)return;
  const compact=({key,id,kind,source,end,notification,native,reason,cleared})=>({key,id,kind,source,end,notification,native,reason,cleared});
  const data=JSON.stringify({alerts:this.alerts.map(compact),prior:this.prior.map(compact),done:[...this.done]});
  if(data===this.lastSaved)return;
  try{sessionStorage.setItem(this.storage,JSON.stringify({...JSON.parse(data),at:Date.now()}));// Reopening a closed tab can infer missed deadlines, without replaying another display's alerts.
   localStorage.setItem(this.storage,JSON.stringify({at:Date.now(),prior:this.prior.map(compact),alerts:[],done:[...this.done]}));
   this.lastSaved=data;}catch{this.volatile=true;}
 }
 // A delayed state_changed must not undo a more recent sample or resurrect
 // a record removed by a newer full queue.
 sample(id,entity,source){
  const time=Date.parse(entity.last_updated),prev=this.samples.get(source);
  if(prev?.entity===entity)return prev.value;
  if(prev&&time<prev.time&&prev.entity.entity_id===id)return prev.value;
  const queue=hsAlexaQueue(entity.attributes);
  let value=entity;
  if(queue.structured&&queue.records.length&&hsTimerKind(entity)==='timer'){
   const records=queue.records.map(row=>{
    const key=JSON.stringify([source,row.identity]),old=this.versions.get(key);
    if(old&&(row.updated<old.updated||row.updated===old.updated&&row.version<old.version))return old;
    this.versions.set(key,row);return row;
   });
   value={...entity,hsQueue:{...queue,records}};
  }
  if(this.samples.size>=500&&!this.samples.has(source))this.samples.delete(this.samples.keys().next().value);
  while(this.versions.size>1000)this.versions.delete(this.versions.keys().next().value);
  this.samples.set(source,{time,entity,value});
  return value;
 }
 event(type,{data={},time_fired}){
  const now=Date.now(),time=Date.parse(time_fired)||now;
  if(Math.abs(now-time)>120000||!this.online||document.hidden)return;
  const id=data.device?.entity_id||data.entity_id;
  if(!id)return;
  const raw=Array.isArray(data.event)?data.event[1]:data.event;
  const token=raw?.id||raw?.notificationIndex;
  const candidates=new Map();
  for(const t of [...this.prior,...this.alerts,...this.recent||[]]){
   if(!t.end||t.source!==(hsRegistryInfo(this.h,id).e.id||id))continue;
   if(type==='alexa_media_notification_event'){
    if(t.native||hsRegistryInfo(this.h,id).e.platform!=='alexa_media')continue;
    if(t.notification?token!==t.notification:!raw||raw.type?.toLowerCase()!==t.kind)continue;
    if(raw.triggerTime&&Math.abs(Number(raw.triggerTime)-t.end)>1500)continue;
   }else if(!t.native)continue;
   if(type===HS_CANCEL?this.prior.includes(t)&&time>=Date.parse(this.h.states[id]?.last_changed||0):Math.abs(time-t.end)<5000)candidates.set(hsTimerStamp(t),t);
  }
  if(candidates.size!==1)return;
  const [stamp,t]=[...candidates][0];
  if(type===HS_CANCEL){
   this.done.set(stamp,now);this.alerts=this.alerts.filter(x=>hsTimerStamp(x)!==stamp);
  }else{
   this.events.set(stamp,now);
   const alert=this.alerts.find(x=>hsTimerStamp(x)===stamp);
   if(alert)alert.reason='reported';
   else if(this.options?.alerts&&now>=t.end&&!this.done.has(stamp))this.enqueue(t,'reported',now);
  }
  this.request();
 }
 enqueue(t,reason,now){
  const stamp=hsTimerStamp(t);if(this.done.has(stamp))return;
  this.done.set(stamp,now);this.alerts.push({...t,reason});
 }
 ack(){
  const t=this.alerts.shift();if(t)this.done.set(hsTimerStamp(t),Date.now());
  this.save();this.paint();
 }
 paint(){
  for(const c of hsSync.cards){
   if(!c.isConnected)continue;
   if(c instanceof HomeStar4000&&c.screen){c.hsTimerAlerts=this.alerts;c.render();}
   if(c instanceof HomeStarTimers)c.update();
   if(!c.shadowRoot||c instanceof HomeStarTimers)continue;
   let banner=c.shadowRoot.querySelector('.hs-deadline');
   const t=this.alerts[0];
   if(!t||c.currentPage?.()==='timers'){banner?.remove();continue;}
   if(!banner){
    banner=document.createElement('button');banner.className='hs-deadline';
    banner.style.cssText='position:fixed;bottom:12px;left:5%;max-width:90%;z-index:1000;padding:12px;background:#173653;color:white;border:2px solid gold;border-radius:8px;white-space:normal';
    banner.onclick=e=>{e.stopPropagation();this.ack();};c.shadowRoot.append(banner);
   }
   banner.textContent=hsAlertText(t)+' · '+t.name+' · Acknowledge display ('+this.alerts.length+')';
  }
 }
 sync(now=Date.now()){
  if(this.closed||this.gen!==hsSync.generation)return;
  clearTimeout(this.deadline);
  if(document.hidden||!this.online||this.h.connected===false||this.connection?.connected===false){
   this.gap=true;this.status='Interrupted';return;
  }
  if((!hsSync.ready&&!this.started)||!hsSync.registry||this.connection&&(!hsSync.registry.complete||!hsSync.registry.devicesComplete)){this.gap=true;this.status='Awaiting refreshed information';return;}
  this.started=true;
  const h=this.h,o=this.options=hsPrefs(this.cfg).timer_options;
  const selected=new Map(),missing=new Set();
  for(const id of hsTimerIds(h,o)){
   const reg=hsRegistryInfo(h,id).e,source=reg.id||id;
   selected.set(source,id);
   const entity=h.states[id];
   if(!entity||entity.state==='unavailable'||entity.state==='unknown'&&!hsAlexaQueue(entity.attributes).structured)missing.add(source);
  }
  const provider=hsTimerSource({items:hsTimerItems},this.adapter);
  const items=provider.items(h,{...o,paused:true},now);
  // A callback or queue clear may arrive a fraction before the expected deadline.
  for(const t of this.recent||[]){
   if(t.end<=now&&o.alerts&&selected.has(t.source)&&this.events.has(hsTimerStamp(t)))this.enqueue(t,'reported',now);
  }
  this.status=!hsSync.ready?'Reconnecting · last known preferences':missing.size?'Awaiting refreshed information':!selected.size?'Active · no selected sources':this.gap?'Monitoring active · earlier activity may be missing':'Monitoring active';
  const gap=this.gap||now-this.wake>5000;
  this.gap=false;this.wake=now+30000;
  const active=new Map(items.map(x=>[x.key,x])),keep=[];
  for(const t of items)if(!t.paused&&t.end>now&&this.done.get(hsTimerStamp(t))<now-120000)this.done.delete(hsTimerStamp(t));
  this.recent=(this.recent||[]).filter(t=>now-t.end<120000);
  for(const t of this.prior){
   const id=selected.get(t.source);
   if(!id||active.has(t.key))continue;
   t.id=id;
   if(missing.has(t.source)){this.lost.add(t.source);keep.push(t);continue;}
   if(!t.end)continue;
   const stamp=hsTimerStamp(t);
   if(t.end>now){
    if(now>=t.end-1500)this.recent.push(t);
    continue;
   }
   if(!o.alerts||now-t.end>3600000)continue;
   const fresh=h.states[id],queue=hsAlexaQueue(fresh?.attributes);
   const record=queue.records.find(r=>r.identity===t.notification);
   if(record&&['PAUSE','PAUSED','CANCELLED','CANCELED','DELETED'].includes(record.status))continue;
   const reason=this.events.has(stamp)?'reported':gap||this.lost.has(t.source)?'gap':'expected';
   this.enqueue({...t,name:t.name||hsTimerName(h,id)},reason,now);
  }
  this.lost=missing;
  this.prior=[...items,...keep];
  this.alerts=this.alerts.filter(t=>o.alerts&&selected.has(t.source)&&now-t.end<3600000);
  for(const t of this.alerts){
   t.id=selected.get(t.source);t.name=t.name||hsTimerName(h,t.id);
   t.player=t.native?'':hsTimerPlayer(h,o,t.id);
   const e=h.states[t.id],q=hsAlexaQueue(e?.attributes);
   if(!missing.has(t.source)&&e){
    if(t.native&&e.state==='idle'||t.kind==='timer'&&t.notification&&q.structured&&!q.records.some(r=>r.identity===t.notification&&r.status==='ON')||t.kind==='alarm'&&Date.parse(e.state)>t.end)t.cleared=true;
   }
  }
  for(const [key,at] of this.done)if(now-at>86400000)this.done.delete(key);
  for(const [key,at] of this.events)if(now-at>120000)this.events.delete(key);
  let next=now+30000;
  for(const t of [...items,...this.recent])if(t.end>now)next=Math.min(next,t.end);
  for(const [key,cmd] of this.commands){
   const row=active.get(key);
   if(now>cmd.until+60000){this.commands.delete(key);continue;}
   if(cmd.state!=='pending')continue;
   const e=h.states[cmd.item.id],q=hsAlexaQueue(e?.attributes);
   const fresh=e&&(!cmd.before.last_updated||Date.parse(e.last_updated)>Date.parse(cmd.before.last_updated));
   const cleared=q.structured&&!q.anonymous.length&&!q.records.some(r=>r.identity===cmd.item.notification&&['ON','PAUSE','PAUSED'].includes(r.status));
   if(fresh&&e!==cmd.before&&!missing.has(cmd.item.source)&&selected.has(cmd.item.source)){
    if(cmd.action==='stop'?cleared:row&&row.paused===(cmd.action==='pause')){
     cmd.state='confirmed';cmd.finish?.();cmd.show(cmd.action==='stop'?'Provider cleared this timer. Physical silence is unverified.':'Provider reports timer '+(row.paused?'paused.':'running.'));continue;
    }
   }
   if(now>=cmd.until){cmd.state='uncertain';cmd.show('Outcome unknown. Check Alexa before retrying.');}
   else next=Math.min(next,cmd.until);
  }
  this.wake=next;this.deadline=setTimeout(()=>this.sync(),Math.max(10,next-now));
  this.save();
  const signature=JSON.stringify(this.alerts);
  if(signature!==this.signature||this.alerts.length&&this.painted!==this.host){this.signature=signature;this.painted=this.host;this.paint();}
 }
}
function hsSpecific(h,o,item,action){
 const unavailable=reason=>{throw Error('Individual Alexa timer controls are unavailable. '+reason);};
 const current=hsTimerItems(h,{...o,paused:true}).find(t=>t.key===item.key);
 if(!current?.notification||current.source!==item.source||current.end!==item.end||current.paused!==item.paused||current.id!==item.id)unavailable('Refresh the timer details.');
 const {e,d}=hsRegistryInfo(h,item.id),speaker=hsRegistryInfo(h,current.player).e;
 if(!e.id||!e.device_id||e.platform!=='alexa_media'||!speaker.id||speaker.platform!=='alexa_media'||speaker.device_id!==e.device_id||speaker.disabled_by||d.disabled_by||current.player!==item.player||!h.services?.media_player?.play_media||!h.states[current.player]||['unavailable','unknown'].includes(h.states[current.player].state))unavailable('A verified matching Echo is required.');
 const siblings=hsTimerDeviceGroups(h).find(g=>g.device===e.device_id)?.ids||[];
 if(siblings.some(id=>id!==item.id&&hsTimerKind(h.states[id])==='timer'&&hsAlexaQueue(h.states[id]?.attributes).records.some(r=>['ON','PAUSE','PAUSED'].includes(r.status)&&r.identity!==item.notification)))unavailable('Multiple timer sources on this speaker cannot be distinguished.');
 const name=d.name?.trim();
 if(!name||!/^[\p{L}\p{N} ’'_-]{1,70}$/u.test(name)||Object.values(hsInventory().devices).filter(x=>x.name?.trim().toLowerCase()===name.toLowerCase()).length!==1)unavailable('The provider device name is missing or ambiguous.');
 const sample=hsMonitor.sample(item.id,h.states[item.id],item.source);
 const attrs=sample.attributes,q=sample.hsQueue||hsAlexaQueue(attrs);
 const peers=q.records.filter(r=>['ON','PAUSE','PAUSED'].includes(r.status));
 const target=peers.find(r=>r.identity===item.notification);
 if(!target||!peers.includes(target)||item.paused!==['PAUSE','PAUSED'].includes(target.status)||!item.paused&&target.end!==item.end||q.anonymous.length||Number(attrs.total_active)>peers.length||!['pause','resume','stop'].includes(action)||(action!=='stop'&&item.paused!==(action==='resume')))unavailable('Alexa cannot distinguish this request.');
 const label=target.label.toLowerCase();
 if(peers.length>1&&peers.some(r=>r.end&&r.end<Date.now()))unavailable('A previous timer may still be ringing.');
 let descriptor='';
 if(label&&/^[\p{L}\p{N} -]{1,40}$/u.test(label)&&peers.filter(r=>r.label.toLowerCase()===label).length===1)descriptor=target.label;
 else if(target.original>0&&target.original%1000===0&&peers.every(r=>r.original)&&peers.filter(r=>r.original===target.original).length===1){
  const seconds=target.original/1000;
  descriptor=seconds%60===0?seconds/60+' minute':seconds+' second';
 }
 if(!descriptor)unavailable('Use the Alexa app for timers without a unique label or duration.');
 return {player:current.player,phrase:action+' '+descriptor+' timer on '+name};
}
async function hsSendSpecific(card,item,action,show){
 const engine=hsMonitor;
 try{
  if(!engine?.online||engine.gap||engine.closed||!hsSync.ready||!hsSync.registry)throw Error('Wait for monitoring to reconnect.');
  const run=async lock=>{
   if(!lock||engine.commands.get(item.key)?.state==='pending')throw Error('Another request is pending.');
   const h=card._hass,o=hsPrefs(card.baseCfg||card.cfg).timer_options;
   const {player,phrase}=hsSpecific(h,o,item,action);
   if(!confirm('Send “'+phrase+'”? Alexa may interpret spoken instructions differently.'))return;
   if(engine!==hsMonitor||!engine.online||engine.closed||!card.isConnected)throw Error('Dashboard changed. Reopen controls.');
   const cmd={item,action,before:h.states[item.id],until:Date.now()+20000,state:'pending',show};
   engine.commands.set(item.key,cmd);show('Pending · waiting for provider confirmation…');engine.request();
   try{
    await h.callService('media_player','play_media',{entity_id:player,media_content_type:'custom',media_content_id:phrase});
    if(cmd.state==='pending')await new Promise(resolve=>{
     const timeout=setTimeout(resolve,Math.max(0,cmd.until-Date.now()));
     cmd.finish=()=>{clearTimeout(timeout);resolve();};
    });
    if(cmd.state==='pending'){cmd.state='uncertain';show('Outcome unknown. Check Alexa before retrying.');}
   }catch(err){if(cmd.state==='pending'){cmd.state='failed';show('Request failed. '+err.message);}}
  };
  if(navigator.locks)await navigator.locks.request('hs-timer-'+item.key,{ifAvailable:true},run);
  else await run(true);
 }catch(err){show(err.message);}
}
