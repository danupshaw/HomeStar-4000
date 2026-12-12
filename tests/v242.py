"""Registry migration across independent browser contexts with a shared mock HA account."""
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
prefix = 'homestar_4000.v1.profile.demo.'
server = {
    prefix+'media': {'media_players':['media_player.first','media_player.other'], 'extension':{'keep':42}},
    prefix+'cameras': {'cameras':['camera.shared']},
    prefix+'lighting': {'light_names':{'light.fixture':'Desk'},'selected_lights':['light.fixture']},
    prefix+'ticker': {'ticker_entities':['sensor.watts'], 'ticker_options':{'row_order':['entities:sensor.watts']}},
    prefix+'weather_source': {'weather':'weather.old','_hs':{'origin':'user','keys':{'weather.old':'registry:weather-original'}}},
    prefix+'timers': {'timer_options':{'devices':['device:speaker'],'alerts':True}},
}
writes=[]
errors=[]

def write(key,value):
    writes.append(key)
    server[key]=value

fixture="""({stage,local})=>{
 window.cfg={type:'custom:homestar-4000',rooms:[],hs_profile:'demo',climate:'climate.original',climate_label:'Office'};
 const localKey=hsLocalKey('user','demo');
 if(local){
  localStorage.setItem(localKey,JSON.stringify({scope:{cameras:'device'},prefs:{entities:{cameras:['camera.private']}},migrated:true}));
  localStorage.setItem(localKey+'.observed.v1.shared.lighting',JSON.stringify({'light.fixture':'registry:light-old'}));
  localStorage.setItem(localKey+'.before-review.media.shared','unchanged');
 }
 const states={}, entities={}, devices={speaker:{id:'speaker',name:'Example'}};
 function add(id,key,name,device){
   states[id]={entity_id:id,state:id.startsWith('media_player.')?'playing':'on',attributes:{friendly_name:name,media_title:name,current_temperature:name==='Right thermostat'?71:95}};
   entities[id]={entity_id:id,id:key,device_id:device};
   if(device)devices[device]={id:device,name};
 }
 add('media_player.other','other','Second');
 if(stage!=='removed')add(stage==='initial'?'media_player.first':'media_player.renamed','original','Original track','unit-a');
 add(stage==='initial'?'climate.original':'climate.new','thermostat','Right thermostat','unit-b');
 add(stage==='initial'?'camera.private':'camera.new','private-camera','Private');
 if(stage!=='initial'){
   add('media_player.first','impostor','Wrong track','replacement');
   add('climate.original','wrong-thermostat','Wrong thermostat','replacement-b');
   add('camera.private','different-camera','Wrong camera');
 }
 add('camera.shared','shared-camera','Other camera');
 add('weather.old','weather-replacement','Wrong weather');
 add('weather.new','weather-original','Original weather');
 add('light.fixture','light-new','New lamp');
 add('light.moved','light-old','Original lamp');
 add('sensor.watts','new-sensor','Power','new-device');
 const display=JSON.parse(JSON.stringify(entities));
 if(stage==='initial')display['sensor.watts'].device_id='previous-device';
 window.h={user:{id:'user'},states,entities:display,devices,areas:{},connection:{connected:true},config:{time_zone:'UTC'},
 callApi:async()=>[],callWS:async({type,key,value})=>{
   if(type==='frontend/get_user_data')return {value:await readPreference(key)};
   if(type==='frontend/set_user_data'){await writePreference(key,value);return {};}
   if(type==='config/entity_registry/list')return Object.values(entities);
   if(type==='config/device_registry/list')return Object.values(devices);
   return [];
 }};
 window.c=document.createElement('homestar-4000');c.setConfig(cfg);document.body.append(c);c.hass=h;
}"""

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or None,args=['--no-sandbox'])
    def open_display(stage,local=False,context=None):
        context=context or browser.new_context()
        page=context.new_page()
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.expose_function('readPreference',lambda key:server.get(key))
        page.expose_function('writePreference',write)
        page.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html',body='<body></body>'))
        page.goto('https://example.test/demo/home')
        page.add_script_tag(path=str(root/'homestar-4000.js'))
        page.evaluate(fixture,dict(stage=stage,local=local))
        page.wait_for_function('hsSync.registry?.complete&&hsSync.ready&&!hsSync.pending&&!hsSync.loading')
        assert not page.evaluate('hsSync.lastError')
        return page

    a=open_display('initial',True)
    assert a.evaluate("c.activeMediaScreen().includes('Original track')&&c.cfg.weather==='weather.new'")
    assert a.evaluate("c.cfg.selected_lights[0]==='light.moved'&&c.lightName('light.moved')==='Desk'")
    assert a.evaluate("hsRead(hsAccountKey()).prefs._links.cameras.keys['camera.private']==='registry:private-camera'")
    assert a.evaluate("localStorage.getItem(hsAccountKey()+'.before-review.media.shared')==='unchanged'")
    assert 'private-camera' not in json.dumps(server)
    assert server[prefix+'media']['extension']=={'keep':42}
    assert server[prefix+'media']['media_players']==['media_player.first','media_player.other']
    proof=server[prefix+'media']['_hs']
    assert proof['keys']['media_player.first']=='registry:original'
    assert proof['evidence']['media_player.first']=='inferred'
    assert server[prefix+'bindings']['hs_base_links']['keys']['climate.original']=='registry:thermostat'
    assert server[prefix+'ticker']['_hs']['evidence']['sensor.watts']=='ambiguous'
    assert server[prefix+'weather_source']['_hs']=={'origin':'user','keys':{'weather.old':'registry:weather-original'}}
    assert prefix+'cameras' not in writes
    a.close()

    # Fresh local/session storage. Only the server, registry IDs and HA account survive.
    b=open_display('renamed')
    assert b.evaluate("!localStorage.getItem(hsAccountKey())")
    assert b.evaluate("c.cfg.media_players.join()==='media_player.renamed,media_player.other'")
    assert b.evaluate("c.activeMediaScreen().includes('Original track')&&!c.mediaScreen().includes('Wrong track')")
    assert b.evaluate("c.cfg.climate==='climate.new'&&c.climateRow(c.cfg.climate,c.cfg.climate_label).includes('71')")
    assert b.evaluate("c.cfg.cameras[0]==='camera.shared'&&!c.prefs.ticker_entities.includes('sensor.watts')")
    assert b.evaluate("c.cfg.selected_lights[0]==='light.moved'&&c.cfg.weather==='weather.new'")
    old_writes=len(writes)
    local_again=open_display('renamed',context=a.context)
    assert local_again.evaluate("c.cfg.cameras[0]==='camera.new'")
    missing=open_display('removed')
    assert missing.evaluate("!c.cfg.media_players.includes('media_player.first')&&!c.mediaScreen().includes('Wrong track')")
    assert len(writes)==old_writes, writes
    assert not errors,errors
    browser.close()
    print('PASS: shared HA registry bindings across clean browsers, old address reuse, ambiguous evidence, scoped overrides, removal and idempotence')
