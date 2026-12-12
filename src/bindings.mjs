// Registry proofs travel with each existing sync group. Project from the
// untouched original on every inventory change, never chain string replacements.
let hsInventoryCache, hsDynamicCache;
function hsInventory(){
 const h=hsSync.hass, r=hsSync.registry;
 if(!h)return null;
 if(hsInventoryCache?.h===h&&hsInventoryCache.r===r&&hsInventoryCache.remote===hsSync.remote&&hsInventoryCache.states===h.states)return hsInventoryCache.value;
 const devices=r?.devices||h.devices||{},areas=r?.areas||h.areas||{};
 const value=identityInventory(r?.rows||r?.entities||h.entities,devices,areas,h.states,!!r?.complete);
 // HA creates a random per-installation user UUID. Sharing is per HA account.
 value.origin=hsSync.user;
 value.devicesComplete=r?.devicesComplete;
 value.evidence=new Map();
 for(const g of Object.keys(HS_SYNC_GROUPS)){
  const group=hsScope(g)==='device'?(g==='bindings'?hsSync.local.hs_base_links:hsSync.local._links?.[g]):hsSync.remote[g];
  const proof=group?._hs||group?.hs_base_links||group;
  if(proof?.origin!==value.origin)continue;
  for(const [id,key] of Object.entries(proof.keys||{})){
   if(!value.evidence.has(id))value.evidence.set(id,new Set());
   value.evidence.get(id).add(key);
  }
 }
 value.devices=devices;value.areas=areas;
 value.enforce=!!(h.connection||r?.complete||value.byId.size);
 hsInventoryCache={h,r,remote:hsSync.remote,states:h.states,value};
 return value;
}
function hsReferences(group,inv){
 const rows=identityMigrationPlan(group,inv,inv.origin).refs;
 const add=(legacy,path,kind)=>rows.push({ref:{legacy},path,kind});
 for(const field of ['devices','view_only']){
  for(const [i,key] of (Array.isArray(group.timer_options?.[field])?group.timer_options[field]:[]).entries()){
   if(typeof key!=='string')continue;
   if(key.startsWith('entity:'))add(key.slice(7),['timer_options',field,i],'ticker-key');
   if(key.startsWith('device:'))add(key,['timer_options',field,i],'device');
  }
 }
 const room=(v,path)=>{if(typeof v==='string'&&v)add('area:'+v,path,'area');};
 for(const [k,v] of Object.entries(group.light_rooms||{}))room(v,['light_rooms',k]);
 for(const [field,key] of [['rooms','name'],['light_groups','room']]){
  if(Array.isArray(group[field]))group[field].forEach((x,i)=>room(x?.[key],[field,i,key]));
 }
 return rows;
}
function hsChoices(inv,id){
 if(id.startsWith('area:'))return Object.entries(inv.areas).map(([k,v])=>['area:'+k,v.name]);
 if(id.startsWith('device:'))return Object.entries(inv.devices).filter(([,v])=>!v.disabled_by).map(([k,v])=>['device:'+k,v.name||k]);
 return identityEligible(inv,{domains:[id.split('.')[0]]}).map(x=>[x.key,x.entityId+' · '+x.name]);
}
function hsProof(inv,id){
 if(id.startsWith('area:')){
  const matches=hsChoices(inv,id).filter(([,name])=>name===id.slice(5));
  return matches.length===1?matches[0][0]:'literal';
 }
 if(id.startsWith('device:'))return inv.devices[id.slice(7)]?id:null;
 return identitySelect(id,inv,inv.origin).key;
}
// A saved key (including a blocked null) ends legacy lookup for that reference.
// Old browser observations are migration input only. No new sidecar is written.
function hsLegacyLinks(group,inv,g,existing,profile=hsSync.profile){
 if(!inv?.enforce||!g||!hsSync.initialized||profile!==hsSync.profile||existing&&existing.origin!==inv.origin)return existing;
 const refs=hsReferences(group,inv);
 if(!refs.length)return existing;
 const bucket=hsAccountKey()+'.observed.v1.'+hsScope(g)+'.'+g;
 const cache=hsSync.observed??=new Map();
 if(!cache.has(bucket))cache.set(bucket,hsRead(bucket)||{});
 const saved=cache.get(bucket),keys={...existing?.keys},evidence={...existing?.evidence};
 let changed=false;
 function record(id,key,kind){
  keys[id]=key;evidence[id]=kind;changed=true;
 }
 for(const {ref:{legacy:id}} of refs){
  if(hsOwn(keys,id))continue;
  if(id.startsWith('area:')){record(id,'literal','label');continue;}
  if(!inv.complete||!hsSync.ready)continue;
  const prior=inv.evidence.get(id);
  if(hsOwn(saved,id)){
   const key=saved[id];
   // Even after a rename, transfer the original observation, never the new occupant.
   if(!key||prior?.size&&!prior.has(key)||prior?.size>1)record(id,null,'ambiguous');
   else record(id,key,'inferred');
   continue;
  }
  if(id.startsWith('device:')){
   if(!inv.devicesComplete)continue;
   record(id,id,'registry');continue;
  }
  const row=inv.byId.get(id),state=hsSync.hass.states?.[id];
  if(!row){
   if(inv.byId.size)record(id,null,'ambiguous');
   continue;
  }
  if(!state&&!row.disabled&&!row.hidden){hsSync.waitingStates?.add(id);continue;}
  if(row.deviceId&&!inv.devicesComplete)continue;
  const display=hsSync.hass.entities?.[id],player=group.timer_options?.alexa?.[id];
  if(inv.ambiguous.has(row.key)||state&&state.entity_id!==id||
     display?.id&&display.id!==row.key.slice(9)||
     display?.device_id&&display.device_id!==row.deviceId||
     row.deviceId&&!inv.devices[row.deviceId]||
     prior?.size>1||prior?.size===1&&!prior.has(row.key)||
     player&&(!row.deviceId||inv.byId.get(player)?.deviceId!==row.deviceId)){
   record(id,null,'ambiguous');continue;
  }
  // A consistent first sighting cannot prove ownership before tracking began.
  record(id,row.key,'inferred');
 }
 return changed?{...existing,origin:inv.origin,keys,evidence}:existing;
}

// Persist only identity metadata. Do not save projected IDs, normalize settings,
// promote browser overrides or copy private device settings to the server.
function hsMigrateBindings(){
 if(!hsSync.ready||hsSync.pending||hsSync.loading||hsSync.lastError||!hsSync.registry?.complete)return;
 const inv=hsInventory();
 const configs=[...hsSync.cards].filter(c=>c.isConnected).map(c=>c.baseCfg||c.cfg)
  .filter(c=>c&&hsProfileId(c)===hsSync.profile&&(!c.hs_dashboard_path||!hsDashboardPath()||c.hs_dashboard_path===hsDashboardPath()));
 if(!configs.length||!inv?.enforce)return;
 const cfg=configs.find(c=>c.type==='custom:homestar-4000')||configs[0];
 const raw=hsRaw(cfg),updates=[];
 for(const g of Object.keys(HS_SYNC_GROUPS)){
  const base=g==='bindings',field=base?'hs_base_links':'_hs';
  const original=base?raw.hs_base_links:raw._links?.[g];
  let links=original;
  if(base){
   for(const c of configs)if(!c.hs_dynamic)links=hsLegacyLinks(hsConfigBase(c),inv,g,links);
  }else links=hsLegacyLinks(hsGroup(raw,g),inv,g,links);
  if(links===original)continue;
  if(hsScope(g)==='device'){
   const old=hsSync.local;
   hsSync.local=base?{...old,hs_base_links:links}:{...old,_links:{...old._links,[g]:links}};
   try{hsPersistLocal();}catch{hsSync.local=old;hsStatus('Device identity could not be saved. Check browser storage.');}
  }else{
   const expected=hsSync.remote[g]??null;
   updates.push([g,{...expected,[field]:links},expected]);
  }
 }
 for(const [g,value,expected] of updates){
  hsSync.remote[g]=value;hsQueue(g,value,expected,true);
 }
}
function hsScheduleMigration(){
 if(hsSync.migrationScheduled)return;
 hsSync.migrationScheduled=true;
 queueMicrotask(()=>{hsSync.migrationScheduled=false;hsMigrateBindings();});
}
function hsLookup(inv,id,links){
 const key=links?.origin===inv.origin&&hsOwn(links.keys||{},id)?links.keys[id]:null;
 const area=id.startsWith('area:');
 if(area&&(!key||key==='literal'))return {value:id.slice(5),status:key?'custom label':'review label'};
 if(!key){
  if(links?.evidence?.[id]==='ambiguous')return {status:'ambiguous'};
  if(!hsSync.registry||!hsSync.initialized||hsSync.waitingStates?.has(id))return {status:'loading'};
  if(!inv.complete||id.startsWith('device:')&&!inv.devicesComplete)return {status:'uncertain'};
  const row=inv.byId.get(id);
  if(row?.disabled||row?.hidden)return {status:'disabled'};
  if(row&&inv.ambiguous.has(row.key))return {status:'ambiguous'};
  return {status:'review required'};
 }
 if(area||id.startsWith('device:')){
  if(typeof key!=='string'||!key.startsWith(area?'area:':'device:'))return {status:'invalid'};
  if(!area&&!inv.devicesComplete)return {status:'uncertain'};
  const row=(area?inv.areas:inv.devices)[key.slice(key.indexOf(':')+1)];
  return !row?{status:inv.complete?'removed':'uncertain'}:row.disabled_by?{status:'disabled'}:{value:area?row.name:key,status:'available'};
 }
 const resolved=identityResolve({v:1,origin:links.origin,key},inv,inv.origin);
 if(resolved.row&&resolved.row.domain!==id.split('.')[0])return {status:'incompatible'};
 return {status:resolved.status,value:resolved.entityId};
}
function hsProject(group,inv,links=group._hs){
 if(!inv||!inv.enforce&&!links)return group;
 const refs=hsReferences(group,inv);
 if(!refs.length)return group;
 const clone=hsClone(group),renames=[];
 // Use non-HA identifiers for unresolved references. Never fall through to
 // discovery when a previously selected resource is absent.
 for(const {ref:{legacy:id},kind,path} of refs){
  const parent=path.slice(0,-1).reduce((obj,k)=>obj[k],clone),k=path.at(-1);
  const value=hsLookup(inv,id,links).value||('!unresolved:'+id);
  if(kind==='key')renames.push([parent,k,value]);
  else parent[k]=kind==='ticker-key'?parent[k].replace(id,()=>value):value;
 }
 const moves=renames.map(([obj,k,to])=>[obj,k,to,obj[k]]);
 for(const [obj,k] of moves)delete obj[k];
 for(const [obj,k,to,v] of moves)obj[hsOwn(obj,to)?'!conflict:'+k:to]=v;
 return clone;
}
function hsResolved(raw,profile=hsSync.profile){
 const inv=hsInventory();if(!inv)return raw;
 const out={...raw,entities:{...raw.entities}};
 delete out._links;
 for(const g of Object.keys(HS_SYNC_GROUPS)){
  if(g==='bindings')continue;
  const group=hsGroup(raw,g);
  if(Object.keys(group).length)hsMergeGroup(out,g,hsProject(group,inv,hsLegacyLinks(group,inv,g,group._hs,profile)));
 }
 delete out._links;
 return out;
}
function hsBase(cfg){
 const inv=hsInventory();
 if(!inv)return cfg;
 if(cfg.hs_dynamic){
  if(hsDynamicCache?.inv!==inv||hsDynamicCache.cfg!==cfg){
   const home=hsHomeCard(hsDiscoverDashboard(cfg.hs_dynamic,hsSync.hass));
   hsDynamicCache={inv,cfg,value:hsConfigBase(home)};
  }
  return hsDynamicCache.value;
 }
 const base=hsConfigBase(cfg);
 return hsProject(base,inv,hsLegacyLinks(base,inv,'bindings',hsRaw(cfg).hs_base_links,hsProfileId(cfg)));
}
function hsBindGroup(group,g,original){
 const inv=hsInventory();if(!inv?.enforce||g==='bindings')return group;
 const refs=hsReferences(group,inv);
 if([group,hsProject(original||{},inv,hsLegacyLinks(original||{},inv,g,original?._hs))].some(v=>JSON.stringify(v).includes('!unresolved:')))throw Error('Review unavailable references in Settings before saving.');
 if(!refs.length)return group;
 const keys=Object.fromEntries(refs.map(({ref:{legacy:id}})=>[id,hsProof(inv,id)]));
 if(Object.values(keys).includes(null))throw Error('Wait for the device registry and retry.');
 const before=hsLegacyLinks(original||{},inv,g,original?._hs),evidence={};
 for(const [id,key] of Object.entries(keys)){
  const old=Object.keys(before?.keys||{}).find(k=>before.keys[k]===key);
  evidence[id]=old?(before.evidence?.[old]||'registry'):'selected';
 }
 return {...group,_hs:{origin:inv.origin,keys,evidence}};
}
function hsPortable(base,raw,p){
 // Preserve both the raw spelling and its proof, including unavailable rows.
 const out=hsSeedFrom(base,p);
 if(!hsInventory()?.enforce&&!raw._links)return out;
 out.entities={...hsConfigBase(base),...hsClone(raw.entities||{})};
 for(const g of Object.keys(HS_SYNC_GROUPS)){
  const value=hsGroup(raw,g);
  if(Object.keys(value).length)hsMergeGroup(out,g,value);
 }
 // Flattening the strategy into a copy also freezes its current inventory.
 for(const g of Object.keys(HS_SYNC_GROUPS)){
  if(g==='bindings')continue;
  const group=hsGroup(out,g),inv=hsInventory();
  const baseLinks=hsLegacyLinks(hsConfigBase(base),inv,'bindings',raw.hs_base_links,hsProfileId(base));
  const current=hsLegacyLinks(hsGroup(raw,g),inv,g,group._hs,hsProfileId(base));
  const keys={...baseLinks?.origin===inv.origin?baseLinks.keys:{},...current?.origin===inv.origin?current.keys:{}};
  if(base.hs_dynamic){
   const fromBase=hsGroup({entities:hsConfigBase(base)},g);
   for(const {ref:{legacy:id}} of hsReferences(fromBase,hsInventory())){
    if(!hsOwn(keys,id)&&!hsReferences(hsGroup(raw,g),hsInventory()).some(x=>x.ref.legacy===id)){
     try{keys[id]=hsProof(hsInventory(),id);}catch{}
    }
   }
  }
  const evidence={...baseLinks?.evidence,...current?.evidence};
  if(Object.keys(keys).length)out._links={...out._links,[g]:{origin:inv.origin,keys,evidence}};
 }
 return out;
}
function hsReviewButton(card,section){
 const button=document.createElement('button');button.textContent='Review saved references';
 section.append(button);
 button.onclick=async()=>{
  const dialog=document.createElement('dialog'),cfg=card.cfg,gen=hsSync.generation;
  const add=(tag,text)=>{const n=document.createElement(tag);n.textContent=text;dialog.append(n);return n;};
  dialog.style.cssText='width:min(90vw,620px);box-sizing:border-box;max-height:82vh;overflow:auto;overflow-wrap:anywhere;background:var(--card-background-color,#222);color:inherit';
  add('h2','Saved references');
  add('p','Check each original reference against the registry. A matching name can belong to a replacement. Only unresolved selections need attention. Save one group at a time. A private recovery copy downloads before each change.');
  add('button','Close').onclick=()=>dialog.close();
  dialog.onclose=()=>dialog.remove();card.shadowRoot.append(dialog);dialog.showModal();
  const inv=hsInventory(),raw=hsRaw(cfg);
  let source=cfg;
  if(!cfg.hs_dynamic&&hsDashboardPath()){
   try{
    const dashboard=await card._hass.callWS({type:'lovelace/config',url_path:hsDashboardPath()});
    const home=hsDashboardBase(dashboard,card._hass);
    if(home&&hsProfileId(home)===hsProfileId(cfg))source=home;
   }catch{/* Existing static settings can still be reviewed locally. */}
  }
  if(!inv||!hsSync.ready||!inv.complete)return add('p','Waiting for Home Assistant and registry access.');
  let count=0;
  for(const [g,[label]] of Object.entries(HS_SYNC_GROUPS)){
   if(g==='bindings'&&cfg.hs_dynamic)continue;
   const group=g==='bindings'?hsConfigBase(source):hsGroup(raw,g);
   const links=hsLegacyLinks(group,inv,g,g==='bindings'?raw.hs_base_links:group._hs);
   const key=hsAccountKey()+'.before-review.'+g+'.'+hsScope(g);
   const before=hsRead(key);
   const all=[...new Set(hsReferences(group,inv).map(x=>x.ref.legacy))];
   const ids=all.filter(id=>{
    const info=hsLookup(inv,id,links);
    return !info.value&&!['loading','uncertain'].includes(info.status);
   });
   const inferred=all.filter(id=>links?.evidence?.[id]==='inferred'&&hsLookup(inv,id,links).value);
   if(!ids.length&&!before&&!inferred.length)continue;
   count++;add('h3',label+' · '+hsScope(g));
   const fields=new Map();
   const optional=add('details','');
   if(inferred.length){
    const title=document.createElement('summary');
    title.textContent='Inferred matches ('+inferred.length+') · check if a device was replaced before tracking began';
    optional.append(title);
   }else optional.remove();
   for(const id of [...ids,...inferred]){
    const {value,status}=hsLookup(inv,id,links);
    const field=add('label',id+' · '+(inferred.includes(id)?'inferred · ':'')+status+(value?' → '+value:''));
    if(inferred.includes(id))optional.append(field);
    field.style.display='block';
    const sel=document.createElement('select');sel.style.cssText='display:block;width:100%;margin-bottom:10px';
    sel.append(new Option('Leave unchanged',''));
    if(id.startsWith('area:'))sel.append(new Option('Keep custom label','literal'));
    for(const [key,text] of hsChoices(inv,id))sel.append(new Option(text,key));
    field.append(sel);fields.set(id,sel);
   }
   const save=add('button','Confirm reviewed selections'),result=add('p','');
   if(before){
    const restore=add('button','Recover original '+label.toLowerCase());
    restore.onclick=async()=>{
     try{
      if(gen!==hsSync.generation||hsSync.pending||!hsSync.ready||!hsEqual(raw,hsRaw(cfg))||hsScope(g)!==(before.scope[g]||'shared'))throw Error('Reopen review after settings synchronize.');
      if(!confirm('Restore the first saved version of this group? Later edits in this group will be replaced.'))return;
      hsDownloadJson('homestar-before-recovery.json',{version:2,preferences:hsPortable(source,raw,hsPrefs(source)),device:hsSync.local,shared:hsSync.remote,scope:hsSync.scope});
      if(hsScope(g)==='device'){
       const old=hsSync.local;hsSync.local=hsPutGroup(hsClone(old),g,hsGroup(before.device,g));
       try{hsPersistLocal();}catch(e){hsSync.local=old;throw e;}
      }else{
       const prior=before.shared[g]??{},expected=hsSync.remote[g]??null;
       hsSync.remote[g]=prior;hsQueue(g,prior,expected);await hsSync.queue;
       if(hsSync.lastError)throw Error(hsSync.lastError);
      }
      dialog.close();hsNotify();
     }catch(err){result.textContent=err.message;}
    };
   }
   save.onclick=async()=>{
    try{
     if(gen!==hsSync.generation||hsSync.pending||!hsSync.ready||!hsEqual(raw,hsRaw(cfg))||hsSync.registry!==registry)throw Error('Settings or registry changed. Reopen review.');
     const keys=links?.origin===inv.origin?{...links.keys}:{};
     const evidence=links?.origin===inv.origin?{...links.evidence}:{};
     for(const [id,sel] of fields)if(sel.value){keys[id]=sel.value;evidence[id]='confirmed';}
     const next={origin:inv.origin,keys,evidence};
     if(hsEqual(links,next)||![...fields.values()].some(x=>x.value))return;
     const selected=all.map(id=>keys[id]).filter(x=>x&&x!=='literal');
     if(new Set(selected).size!==selected.length)throw Error('Two references point to the same resource. Check your selections.');
     const value=g==='bindings'?{...(hsScope(g)==='shared'?hsSync.remote[g]:{}),hs_base_links:next}:{...group,_hs:next};
     const backup={version:2,profile:hsSync.profile,scope:hsSync.scope,device:hsSync.local,shared:hsSync.remote,preferences:hsPortable(source,raw,hsPrefs(source)),base:hsConfigBase(source)};
     hsDownloadJson('homestar-before-review.json',backup);
     if(localStorage.getItem(key)==null)localStorage.setItem(key,JSON.stringify(backup));
     if(hsScope(g)==='device'){
      const old=hsSync.local;hsSync.local=hsPutGroup(hsClone(old),g,value);
      try{hsPersistLocal();}catch(err){hsSync.local=old;throw err;}
     }else{
      const expected=hsSync.remote[g]??null;hsSync.remote[g]=value;hsQueue(g,value,expected);
      await hsSync.queue;if(hsSync.lastError)throw Error(hsSync.lastError);
     }
     dialog.close();hsNotify();
    }catch(e){result.textContent=e.message;}
   };
   if(!ids.length&&!inferred.length)save.hidden=true;
   const registry=hsSync.registry;
  }
  if(!count)add('p',hsSync.waitingStates?.size||!inv.devicesComplete?'Waiting for source information.':'No saved references need review.');
 };
}
