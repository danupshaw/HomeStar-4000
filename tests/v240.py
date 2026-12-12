"""In-place dashboard upgrade and mocked HA integration. No external calls."""
from pathlib import Path
import os
import subprocess
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
old = subprocess.check_output(['git','show','v2.3.1:homestar-4000.js'],cwd=ROOT).decode()
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or None,args=['--no-sandbox'])
    page=browser.new_page()
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html',body='<body></body>'))
    def boot(previous=False):
        page.goto('https://example.test/home/settings')
        if previous:
            page.add_script_tag(content=old)
        else:
            page.add_script_tag(path=str(ROOT/'homestar-4000.js'))
        page.evaluate("""()=>{
          window.cfg={rooms:[],hs_profile:'test'};
          window.calls=[];window.handlers={};window.listeners=new EventTarget();
          window.amp='sensor.test_next_timer'; window.player='media_player.example';
          window.now=Date.now();
          window.row=(id,n=60)=>({type:'Timer',version:1,id,status:'ON',triggerTime:now+n*1000,originalDurationInMillis:n*1000});
          window.state=(id,value,a={})=>({entity_id:id,state:value,attributes:a,last_updated:new Date(now).toISOString()});
          const states={[amp]:state(amp,new Date(now+60000).toISOString(),{sorted_all:[row('one'),row('two',120)]}),
            [player]:state(player,'idle'),'camera.old':state('camera.old','idle'),'light.a':state('light.a','on')};
          const entities=Object.fromEntries(Object.keys(states).map((id,i)=>[id,{entity_id:id,id:'r'+i,...(i<2?{platform:'alexa_media',device_id:'sp'}:{})}]));
          entities['camera.other']={entity_id:'camera.other',id:'r4'};
          states['camera.other']=state('camera.other','idle');
          const devices={sp:{id:'sp',name:'Example Echo',name_by_user:'Display alias'}};
          const areas={a:{area_id:'a',name:'Example room'}};
          window.h={user:{id:'example-user',is_admin:true},states,entities,devices,areas,config:{time_zone:'UTC'},
           services:{media_player:{play_media:{}}},connection:Object.assign(listeners,{connected:true,subscribeEvents:async(fn,k)=>{handlers[k]=fn;return ()=>delete handlers[k]}}),
           callService:async(...args)=>calls.push(args),callApi:async()=>[],
           callWS:async({type,key,value})=>{
             if(type==='frontend/get_user_data')return {value:JSON.parse(localStorage.getItem(key))};
             if(type==='frontend/set_user_data'){localStorage.setItem(key,JSON.stringify(value));return {};}
             if(type==='lovelace/config')return {views:[{cards:[{...cfg,type:'custom:homestar-4000'}]}]};
             return Object.values(({entity:h.entities,device:h.devices,area:h.areas})[type.split('/')[1]?.split('_')[0]]||{});
           }};
          window.mount=type=>{let card=document.createElement('homestar-4000-'+type);card.setConfig(cfg);document.body.append(card);card.hass=h;return card;};
          window.c=mount('settings');
        }""")
        page.wait_for_function('hsSync.ready&&!hsSync.loading&&!hsSync.pending&&hsSync.registry')
    boot(True)
    page.evaluate("""async()=>{
      localStorage.setItem('history','[1,2,3]');
      hsSave({...hsPrefs(cfg),theme:'lcars',entities:{cameras:['camera.old','camera.missing']}},cfg);
      await hsSync.queue;
    }""")
    page.wait_for_function('!hsSync.loading')
    boot()
    assert page.evaluate("hsPrefs(cfg).theme==='lcars'&&hsPrefs(cfg).entities.cameras[0]==='camera.old'&&hsPrefs(cfg).entities.cameras[1].startsWith('!unresolved:')")
    page.evaluate("""()=>{c.shadowRoot.querySelectorAll('button').forEach(b=>{if(b.textContent==='Review saved references')b.click()})}""")
    review=page.locator('homestar-4000-settings dialog')
    assert review.locator('select:visible').count()==1
    assert 'camera.missing' in review.inner_text()
    review.locator('select:visible').first.select_option('registry:r4')
    review.get_by_role('button',name='Confirm reviewed selections').first.click()
    page.wait_for_function("hsPrefs(cfg).entities.cameras[1]==='camera.other'&&!hsSync.loading&&!hsSync.pending")
    assert page.evaluate("hsSync.remote.cameras._hs.evidence['camera.missing']==='confirmed'&&hsSync.remote.cameras._hs.evidence['camera.old']==='inferred'")
    assert page.evaluate("JSON.parse(localStorage.getItem(hsAccountKey()+'.before-review.cameras.shared')).shared.cameras.cameras[0]==='camera.old'")
    page.evaluate("""async()=>{
      const options=hsTimerOptions({devices:['device:sp'],alerts:true,paused:true,alexa:{[amp]:player}});
      hsSave({...hsPrefs(cfg),timer_options:options,ticker_options:hsTickerConfig({row_order:['media:'+player],source_entities:{media:[player]}}),
       entities:{...hsPrefs(cfg).entities,light_rooms:{'light.a':'Example room'}}},cfg);
      await hsSync.queue;
    }""")
    page.wait_for_function('!hsSync.loading')
    boot()
    assert page.evaluate("localStorage.history==='[1,2,3]'&&hsPrefs(cfg).entities.cameras[0]==='camera.old'")
    page.evaluate("""()=>{
     window.rename=(id,next)=>{
       h.entities[next]={...h.entities[id],entity_id:next};delete h.entities[id];
       h.states[next]={...h.states[id],entity_id:next};delete h.states[id];
     };
     rename('camera.old','camera.new');rename(player,'media_player.renamed');player='media_player.renamed';
     h.entities['camera.old']={entity_id:'camera.old',id:'replacement'};
     h.states['camera.old']=state('camera.old','idle');h.areas.a.name='New room';
     handlers.entity_registry_updated({});
    }""")
    page.wait_for_function("hsPrefs(cfg).entities.cameras[0]==='camera.new'")
    assert page.evaluate("""()=>{
      const p=hsPrefs(cfg),copy=hsProfileConfig('copy',{effective:hsPortable(cfg,hsRaw(cfg),p)});
      return p.timer_options.alexa[amp]===player&&p.entities.light_rooms['light.a']==='New room'
       &&p.ticker_options.row_order[0]==='media:'+player&&hsPrefs(copy).entities.cameras[0]==='camera.new'
       &&hsProject(hsGroup(copy.hs_seed,'cameras'),{...hsInventory(),origin:'other'}).cameras[0].startsWith('!unresolved:');
    }""")
    page.evaluate("""async()=>{
      hsSetScope('cameras','device',cfg);
      hsSave({...hsPrefs(cfg),entities:{...hsPrefs(cfg).entities,cameras:['camera.old']}},cfg);
      if(hsSync.remote.cameras._hs.keys['camera.old']!=='registry:r2')throw Error('scope leaked');
      hsSetScope('cameras','shared',cfg);
      h.entities['camera.new'].disabled_by='user';await hsLoadRegistry(h,hsSync.generation);
    }""")
    assert page.evaluate("hsPrefs(cfg).entities.cameras[0].startsWith('!unresolved:')")
    page.evaluate("""async()=>{
      delete h.entities['camera.new'].disabled_by;h.states['camera.new'].state='unavailable';await hsLoadRegistry(h,hsSync.generation);
      if(hsLookup(hsInventory(),'camera.old',hsSync.remote.cameras._hs).status!=='unavailable')throw Error('availability');
      delete h.entities['camera.new'];await hsLoadRegistry(h,hsSync.generation);
      if(hsLookup(hsInventory(),'camera.old',hsSync.remote.cameras._hs).status!=='removed')throw Error('removal');
      const engine=hsMonitor;window.t=mount('timers');c.remove();
      if(engine!==hsMonitor)throw Error('duplicate engine');
      window.options=hsPrefs(cfg).timer_options;
      window.rows=()=>hsTimerItems(h,options);
      window.update=(list,ms)=>{h.states[amp]={...h.states[amp],last_updated:new Date(now+ms).toISOString(),attributes:{sorted_all:list}};t.hass=h;hsMonitor.sync();};
      if(hsSpecific(h,options,rows()[0],'pause').phrase!=='pause 1 minute timer on Example Echo')throw Error('wrong name');
      window.confirm=()=>true;
      window.item=rows()[0];window.msg='';
      hsSendSpecific(t,item,'pause',s=>window.msg=s);
    }""")
    page.wait_for_function("calls.length===1&&msg.startsWith('Pending')")
    assert page.evaluate("calls[0][2].entity_id===player&&calls[0][2].media_content_type==='custom'")
    page.evaluate("""()=>{
      update([{...row('one'),status:'PAUSED',remainingTime:40000,version:2},row('two',120)],1000);
      if(!msg.includes('paused')||!rows().some(x=>x.paused))throw Error('pause');
      update([row('one')],500);if(!rows().some(x=>x.paused))throw Error('out of order');
      if(!hsSpecific(h,options,rows().find(x=>x.paused),'resume').phrase.startsWith('resume'))throw Error('resume');
      update([row('a'),row('b')],2000);
      if(rows().length!==2)throw Error('simultaneous');
      let refused=false;try{hsSpecific(h,options,rows()[0],'stop')}catch{refused=true}
      if(!refused)throw Error('ambiguous stop');
      update([],3000);if(rows().length)throw Error('empty');
      const end=Date.now()+300;
      update([{...row('a'),triggerTime:end},{...row('b'),triggerTime:end}],4000);
      window.end=end;
    }""")
    page.wait_for_function("hsMonitor.alerts.length===2")
    page.evaluate("""()=>{
      const data={device:{entity_id:amp},event:[0,{...row('a'),triggerTime:end}]};
      for(let i=0;i<2;i++)handlers.alexa_media_notification_event({data});
      if(hsMonitor.alerts.filter(t=>t.reason==='reported').length!==1)throw Error('correlation');
      hsMonitor.ack();if(calls.length!==1||hsMonitor.alerts.length!==1)throw Error('ack');
    }""")
    boot()
    assert page.evaluate("hsMonitor.alerts.length===1")
    page.evaluate("""()=>{
      hsMonitor.ack();const previous=hsMonitor;
      window.t=mount('timers');
      const end=Date.now()+150;
      h.states[amp]={...h.states[amp],last_updated:new Date(now+1).toISOString(),attributes:{sorted_all:[{...row('gap'),triggerTime:end}]}};
      t.hass=h;hsMonitor.sync();
      listeners.dispatchEvent(new Event('disconnected'));
      if(hsMonitor.status!=='Interrupted')throw Error('connection');
      if(hsTimerSource(previous,{available:false,selected:true})!==previous||hsTimerSource(previous,{available:true,selected:true})===previous)throw Error('provider');
    }""")
    page.wait_for_timeout(250)
    page.evaluate("listeners.dispatchEvent(new Event('ready'))")
    page.wait_for_function("hsMonitor.alerts.some(t=>t.reason==='gap')")
    page.evaluate("t.remove();c.remove()")
    page.wait_for_function("hsMonitor===null&&Object.keys(handlers).length===0")
    assert not errors, errors
    print('PASS: 2.3.1 upgrade, registry review, isolation, command, events, recovery and teardown')
    browser.close()
