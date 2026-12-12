function identityInventory(registry,devices={},areas={},states={},complete=true){
 const rows=Array.isArray(registry)?registry:Object.values(registry||{});
 const byId=new Map(),byKey=new Map(),ambiguous=new Set();
 for(const e of rows){
  if(!e||typeof e.entity_id!=="string")continue;
  const key=typeof e.id==="string"&&e.id?"registry:"+e.id:null;
  if(!key)continue;
  const device=devices[e.device_id]||{},state=states[e.entity_id],area=e.area_id||device.area_id||null;
  const row={key,entityId:e.entity_id,deviceId:e.device_id||null,areaId:area,areaName:areas[area]?.name||null,name:e.name||state?.attributes?.friendly_name||e.original_name||e.entity_id,platform:e.platform||null,domain:e.entity_id.split(".")[0],deviceClass:state?.attributes?.device_class||e.device_class||e.original_device_class||null,features:state?.attributes?.supported_features||0,disabled:!!e.disabled_by||!!device.disabled_by,hidden:!!e.hidden_by,available:!!state&&!["unavailable","unknown"].includes(state.state)};
  if(byKey.has(key)||byId.has(row.entityId)){ambiguous.add(key);if(byId.has(row.entityId))ambiguous.add(byId.get(row.entityId).key);}
  byId.set(row.entityId,row);byKey.set(key,row);
 }
 return {complete,byId,byKey,ambiguous};
}

function identityBind(entityId,inventory,origin,verifiedKey){
 const row=inventory.byKey.get(verifiedKey);
 if(!origin||!row||inventory.ambiguous.has(verifiedKey))return {v:1,origin,legacy:entityId,key:null};
 return {v:1,origin,legacy:entityId,key:row.key};
}

function identitySelect(entityId,inventory,origin){
 const row=inventory.byId.get(entityId);
 if(!row||row.disabled||row.hidden||inventory.ambiguous.has(row.key))throw Error("Entity cannot be selected safely");
 return identityBind(entityId,inventory,origin,row.key);
}

function identityResolve(ref,inventory,origin){
 if(!ref||ref.v!==1||!ref.key||ref.origin!==origin)return {status:"unresolved",entityId:null};
 if(inventory.ambiguous.has(ref.key))return {status:"ambiguous",entityId:null};
 const row=inventory.byKey.get(ref.key);
 if(!row)return {status:inventory.complete?"removed":"uncertain",entityId:null};
 if(row.disabled||row.hidden)return {status:"disabled",entityId:null,row};
 return {status:row.available?"available":"unavailable",entityId:row.entityId,row};
}

function identityEligible(inventory,criteria={}){
 return [...inventory.byKey.values()].filter(r=>!r.disabled&&!r.hidden&&!inventory.ambiguous.has(r.key)&&(!criteria.domains||criteria.domains.includes(r.domain))&&(!criteria.deviceClasses||criteria.deviceClasses.includes(r.deviceClass))&&(!criteria.platform||r.platform===criteria.platform)&&(!criteria.features||(r.features&criteria.features)===criteria.features)).sort((a,b)=>a.name.localeCompare(b.name)||a.key.localeCompare(b.key));
}

function identityMigrationPlan(config,inventory,origin,proof={}){
 const scalar=new Set(["climate","secondary_climate","calendar","weather","sun","moon","cottage_light","entity","temperature","humidity","battery","condition"]);
 const arrays=new Set(["calendars","cameras","media_players","selected_lights","light_switches","exclude_lights","selected_security","exclude_security","ticker_entities","members","sensors","fans"]);
 const keyMaps=new Set(["light_names","light_rooms","entity_formats","alexa"]);
 const entityPattern=/^[a-z_]+\.[a-z0-9_]+$/;
 const refs=[];
 const capture=(value,path,kind)=>{if(typeof value==="string"&&entityPattern.test(value)){const ref=identityBind(value,inventory,origin,proof[value]);refs.push({path,kind,ref,status:identityResolve(ref,inventory,origin).status});}};
 function walk(v,path,mode){
  if(Array.isArray(v)){v.forEach((x,i)=>{if(mode==="entities"&&typeof x==="string")capture(x,[...path,i],"value");else walk(x,[...path,i],mode);});return;}
  if(!v||typeof v!=="object")return;
  for(const [k,x] of Object.entries(v)){
   const p=[...path,k],field=path.at(-1);
   if(keyMaps.has(field)){capture(k,p,"key");if(field==="alexa")capture(x,p,"value");continue;}
   if(field==="weather_sensors"){capture(x,p,"value");continue;}
   if(field==="source_entities"){walk(x,p,"entities");continue;}
   if(k==="row_order"&&Array.isArray(x)){x.forEach((s,i)=>{if(typeof s!=="string")return;const m=s.match(/^[a-z_]+:([a-z_]+\.[a-z0-9_]+)(?::\d+)?$/);if(m)capture(m[1],[...p,i],"ticker-key");});continue;}
   if(scalar.has(k))capture(x,p,"value");
   if(arrays.has(k)||k==="entities"&&Array.isArray(x)){walk(x,p,"entities");continue;}
   walk(x,p,null);
  }
 }
 walk(config,[],null);
 return {schema:1,origin,refs};
}
export {identityInventory,identityBind,identitySelect,identityResolve,identityEligible,identityMigrationPlan};
