// Registry proofs travel with each existing sync group. Project from the
// untouched original on every inventory change, never chain string replacements.
let hsInventoryCache, hsDynamicCache;
function hsInventory(){
 const h=hsSync.hass, r=hsSync.registry;
 if(!h)return null;
 if(hsInventoryCache?.h===h&&hsInventoryCache.r===r&&hsInventoryCache.states===h.states)return hsInventoryCache.value;
 const devices=r?.devices||h.devices||{},areas=r?.areas||h.areas||{};
 const value=identityInventory(r?.entities||h.entities,devices,areas,h.states,!!r?.complete);
 // HA creates a random per-installation user UUID. Sharing is per HA account.
 value.origin=hsSync.user;
 value.devices=devices;value.areas=areas;
 value.enforce=!!(h.connection||r?.complete||value.byId.size);
 hsInventoryCache={h,r,states:h.states,value};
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
function hsLookup(inv,id,links){
 const key=links?.origin===inv.origin&&hsOwn(links.keys||{},id)?links.keys[id]:null;
 const area=id.startsWith('area:');
 if(area&&(!key||key==='literal'))return {value:id.slice(5),status:key?'custom label':'review label'};
 if(!key)return {status:'review required'};
 if(area||id.startsWith('device:')){
  if(typeof key!=='string'||!key.startsWith(area?'area:':'device:'))return {status:'invalid'};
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
function hsResolved(raw){
 const inv=hsInventory();if(!inv)return raw;
 const out={...raw,entities:{...raw.entities}};
 delete out._links;
 for(const g of Object.keys(HS_SYNC_GROUPS)){
  if(g==='bindings')continue;
  const group=hsGroup(raw,g);
  if(Object.keys(group).length)hsMergeGroup(out,g,hsProject(group,inv));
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
 return hsProject(hsConfigBase(cfg),inv,hsRaw(cfg).hs_base_links);
}
function hsBindGroup(group,g,original){
 const inv=hsInventory();if(!inv?.enforce||g==='bindings')return group;
 const refs=hsReferences(group,inv);
 if([group,hsProject(original||{},inv)].some(v=>JSON.stringify(v).includes('!unresolved:')))throw Error('Review unavailable references in Settings before saving.');
 if(!refs.length)return group;
 const keys=Object.fromEntries(refs.map(({ref:{legacy:id}})=>[id,hsProof(inv,id)]));
 if(Object.values(keys).includes(null))throw Error('Wait for the device registry and retry.');
 return {...group,_hs:{origin:inv.origin,keys}};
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
  const group=hsGroup(out,g),keys={...raw.hs_base_links?.origin===hsInventory().origin?raw.hs_base_links.keys:{},...group._hs?.origin===hsInventory().origin?group._hs.keys:{}};
  if(base.hs_dynamic){
   const fromBase=hsGroup({entities:hsConfigBase(base)},g);
   for(const {ref:{legacy:id}} of hsReferences(fromBase,hsInventory())){
    if(!hsOwn(keys,id)&&!hsReferences(hsGroup(raw,g),hsInventory()).some(x=>x.ref.legacy===id)){
     try{keys[id]=hsProof(hsInventory(),id);}catch{}
    }
   }
  }
  if(Object.keys(keys).length)out._links={...out._links,[g]:{origin:hsInventory().origin,keys}};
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
  add('p','Check each original reference against the registry. A matching name can belong to a replacement. Unconfirmed selections stay inactive. Save one group at a time. A private recovery copy downloads before each change.');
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
  if(!inv||!hsSync.ready)return add('p','Waiting for Home Assistant and registry access.');
  let count=0;
  for(const [g,[label]] of Object.entries(HS_SYNC_GROUPS)){
   if(g==='bindings'&&cfg.hs_dynamic)continue;
   const group=g==='bindings'?hsConfigBase(source):hsGroup(raw,g);
   const links=g==='bindings'?raw.hs_base_links:group._hs;
   const ids=[...new Set(hsReferences(group,inv).map(x=>x.ref.legacy))];
   if(!ids.length)continue;
   count++;add('h3',label+' · '+hsScope(g));
   const fields=new Map();
   for(const id of ids){
    const {value,status}=hsLookup(inv,id,links);
    const field=add('label',id+' · '+status+(value?' → '+value:''));
    field.style.display='block';
    const sel=document.createElement('select');sel.style.cssText='display:block;width:100%;margin-bottom:10px';
    sel.append(new Option('Leave unchanged',''));
    if(id.startsWith('area:'))sel.append(new Option('Keep custom label','literal'));
    for(const [key,text] of hsChoices(inv,id))sel.append(new Option(text,key));
    field.append(sel);fields.set(id,sel);
   }
   const save=add('button','Confirm reviewed selections'),result=add('p','');
   const key=hsAccountKey()+'.before-review.'+g+'.'+hsScope(g);
   const before=hsRead(key);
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
     for(const [id,sel] of fields)if(sel.value)keys[id]=sel.value;
     const next={origin:inv.origin,keys};
     if(hsEqual(links,next)||![...fields.values()].some(x=>x.value))return;
     const selected=ids.map(id=>keys[id]).filter(x=>x&&x!=='literal');
     if(new Set(selected).size!==selected.length)throw Error('Two references point to the same resource. Check your selections.');
     const value=g==='bindings'?{hs_base_links:next}:{...group,_hs:next};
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
   const registry=hsSync.registry;
  }
  if(!count)add('p','No saved resource references to review.');
 };
}
