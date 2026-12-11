"""HomeStar 1.2 browser regression: fake HA only, no device or Internet traffic."""
from pathlib import Path
import datetime, json, os, re, yaml
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
by_path={v['path']:v['cards'][0] for v in yaml.safe_load((ROOT/'tests/legacy-dashboard.yaml').read_text())['views']}
base,settings,entities,sports,groups,mapping=[by_path[p] for p in ('home','settings','entities','sports-settings','lighting-groups','room-mapping')]
# Make data deterministic and exercise migration from a previous version.
media=[f'media_player.test_{i}' for i in range(1,13)]
cameras=[f'camera.test_{i}' for i in range(1,15)]
for c in (base,entities,groups,mapping):
 c['media_players']=media[:4]; c['cameras']=cameras[:4]
states={}
def add(id,state,**attrs):states[id]=dict(entity_id=id,state=state,attributes=attrs)
add('climate.home','heat',current_temperature=68,temperature=70,current_humidity=42,hvac_action='idle')
add('climate.upstairs','heat',current_temperature=60,temperature=62,hvac_action='idle')
for r in base['rooms']:
 for sensor in r['sensors']:
  for field,id in sensor.items():add(id,'72' if field=='temperature' else '45' if field=='humidity' else '90',device_class=field)
for id in ('light.ceiling_1','light.ceiling_2','light.reading_lamp'):add(id,'on',friendly_name=id)
add('light.living_room_ceiling','on',entity_id=['light.ceiling_1','light.ceiling_2'])
add('fan.living_room','on',percentage=50)
add('calendar.home','off',friendly_name='Home calendar');add('calendar.work','off',friendly_name='Work calendar');add('calendar.fail','off',friendly_name='Failed calendar')
add('weather.home','partlycloudy',temperature=45,humidity=65,wind_speed=5,wind_bearing=315,pressure=30.1,pressure_unit='inHg',apparent_temperature=39,cloud_ceiling=1200)
add('sun.sun','above_horizon')
for i,id in enumerate(media):add(id,'playing',friendly_name=f'Player {i+1}',media_title='Track title',media_artist='Artist',media_album_name='Album title',entity_picture='data:image/png;base64,not-used')
for i,id in enumerate(cameras):add(id,'idle',friendly_name=f'Camera {i+1}',entity_picture=f'/api/camera_proxy/{id}?token=fake')
now=datetime.datetime.now(datetime.timezone.utc)
prior=now-datetime.timedelta(days=2); future=now+datetime.timedelta(days=2)
score={'season':{'year':now.year},'events':[{'date':d.isoformat(),'competitions':[{'status':{'type':{'completed':complete,'state':'post' if complete else 'pre'}},'competitors':[{'team':{'id':'1','abbreviation':'ATL'},'homeAway':'home','score':{'value':21}},{'team':{'id':'2','shortDisplayName':'Opponent'},'score':{'value':14}}]}]} for d,complete in [(prior,True),(future,False)]]}
with sync_playwright() as pw:
 kwargs={'args':['--no-sandbox']}
 if os.getenv('CHROMIUM_PATH'):kwargs['executable_path']=os.environ['CHROMIUM_PATH']
 browser=pw.chromium.launch(**kwargs)
 page=browser.new_page(viewport={'width':1150,'height':740},has_touch=True,reduced_motion='reduce')
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content(''.join(f'<{tag} style="display:{"block" if i==0 else "none"}"></{tag}>' for i,tag in enumerate(['homestar-4000','homestar-4000-settings','homestar-4000-entities','homestar-4000-sports-settings','homestar-4000-light-groups','homestar-4000-room-mapping'])))
 page.evaluate("""() => {const m=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}});localStorage.setItem('homestar-4000.preferences.v1',JSON.stringify({duration:120,clock_24h:true,page_order:['weather','climate','calendar','lights','fans','security','media','cameras','sports'],enabled_pages:['weather','climate','calendar','lights','fans','security','media','cameras','sports'],entities:{calendar:'calendar.home',media_players:['media_player.test_1'],cameras:['camera.test_1']}}));window.fetch=async()=>{throw Error('CORS blocked (test)')};}""")
 page.add_script_tag(path=str(ROOT/'homestar-4000.js'))
 page.evaluate("""({configs,states,score})=>{window.cards=[...document.body.children].filter(el=>el.tagName.startsWith('HOMESTAR'));[window.c,window.s,window.e,window.sp,window.g,window.r]=cards;window.events=[];window.requests=[];window.h={states,config:{time_zone:'UTC'},services:{},callApi:async(method,path)=>{requests.push(path);if(path.includes('calendar.fail'))throw Error('test unavailable');const name=path.includes('calendar.work')?'Work appointment':'Home appointment';const date=new Date().toISOString().slice(0,10);return [{summary:name,start:{date},end:{date:new Date(Date.now()+86400000).toISOString().slice(0,10)}}]},callWS:async req=>{requests.push(req);return {response:{status:200,content:score}}},callService:async()=>{throw Error('Unexpected device service')}};cards.forEach((x,i)=>{x.setConfig(configs[i]);x.hass=h});c.addEventListener('hass-more-info',e=>events.push(e.detail.entityId));window.show=i=>{cards.forEach((x,n)=>x.style.display=n===i?'block':'none');};window.go=id=>{show(0);c.page=c.pageIds.indexOf(id);c.paused=true;c.restart();c.render();c.resize();};window.savePrefs=patch=>hsSave({...hsPrefs(base),...patch});window.base=configs[0];}""",dict(configs=[base,settings,entities,sports,groups,mapping],states=states,score=score))
 page.wait_for_timeout(200)
 # migration and dynamic calendar fields
 assert page.evaluate('c.prefs.clock_24h') is True
 assert page.evaluate('c.prefs.page_order[0]')=='weather'
 assert page.evaluate('hsCalendars(c.cfg)')==['calendar.home']
 assert page.evaluate('c.cfg.media_players')==media[:1]
 page.evaluate('go("weather")');assert 'Feels like' not in page.locator('.weather-detail').inner_text();assert 'Ceiling' not in page.locator('.weather-detail').inner_text()
 # Reduced motion: explicit HomeStar On overrides OS; Follow device honors it.
 page.evaluate('go("fans")');assert page.evaluate('getComputedStyle(c.shadowRoot.querySelector(".fan-symbol")).animationName')=='fan-spin'
 assert page.evaluate('getComputedStyle(c.shadowRoot.querySelector(".ticker-track")).animationName')=='marquee'
 page.evaluate('savePrefs({motion:"auto"})');assert page.evaluate('getComputedStyle(c.shadowRoot.querySelector(".fan-symbol")).animationName')=='none'
 page.evaluate('savePrefs({motion:"on"})')
 # Actual touch events: horizontal one page, no parent handler, vertical no navigation, pinch no navigation.
 page.evaluate('''()=>{window.parentTouches=0;document.addEventListener('touchend',()=>parentTouches++);window.gesture=(dx,dy,multi=false)=>{const t=c.screen,make=(x,y,id)=>new Touch({identifier:id,target:t,clientX:x,clientY:y});const a=make(250,180,1),b=make(250+dx,180+dy,1),z=make(300,220,2);t.dispatchEvent(new TouchEvent('touchstart',{touches:multi?[a,z]:[a],bubbles:true,composed:true,cancelable:true}));t.dispatchEvent(new TouchEvent('touchmove',{touches:multi?[b,z]:[b],bubbles:true,composed:true,cancelable:true}));t.dispatchEvent(new TouchEvent('touchend',{touches:[],changedTouches:[b],bubbles:true,composed:true,cancelable:true}));};}''')
 start=page.evaluate('c.page');page.evaluate('gesture(-100,5)');assert page.evaluate('c.page')==(start+1)%9
 start=page.evaluate('c.page');page.evaluate('gesture(4,110)');assert page.evaluate('c.page')==start;page.evaluate('gesture(120,3,true)');assert page.evaluate('c.page')==start;assert page.evaluate('parentTouches')==0
 # Entity selections save immediately, no Save changes required.
 page.evaluate('show(2)')
 for id in media[1:]:page.locator('label.choice').filter(has_text=id).get_by_role('checkbox').check()
 for id in cameras[1:]:page.locator('label.choice').filter(has_text=id).get_by_role('checkbox').check()
 assert len(page.evaluate('c.cfg.media_players'))==12 and len(page.evaluate('c.cfg.cameras'))==14
 page.locator('label.choice').filter(has_text='calendar.work').get_by_role('checkbox').check()
 page.locator('label.field').filter(has_text='Days to display').locator('select').select_option('5')
 page.evaluate('go("calendar")');page.wait_for_timeout(1200)
 assert page.locator('.calendar-day').count()==5
 assert 'Home appointment' in page.locator('.calendar').inner_text() and 'Work appointment' in page.locator('.calendar').inner_text()
 assert 'Work calendar' in page.locator('.calendar').inner_text()
 assert page.locator('.heading').inner_text()=='5 Day Calendar'
 # Test all 1-5 day counts, no calendar selected, partial API error.
 for n in range(1,6):
  page.evaluate(f'savePrefs({{entities:{{...hsPrefs(base).entities,calendar_days:{n}}}}})');assert page.locator('.calendar-day').count()==n
 page.evaluate('savePrefs({entities:{...hsPrefs(base).entities,calendars:["calendar.home","calendar.fail"]}})');page.wait_for_timeout(1200);assert '1 CALENDAR(S) UNAVAILABLE' in page.locator('.calendar-status').inner_text();assert 'Home appointment' in page.locator('.calendar').inner_text()
 page.evaluate('savePrefs({entities:{...hsPrefs(base).entities,calendars:[]}})');assert 'NO CALENDAR SELECTED' in page.locator('homestar-4000 .body').inner_text()
 # Full dense grids and pagination, both orientations.
 page.evaluate('go("media")');assert page.locator('.media-tile').count()==12;assert 'Album title' in page.locator('.media-tile').first.inner_text();assert 'PLAYING' in page.locator('.media-tile').first.inner_text()
 page.wait_for_timeout(400);page.locator('.media-tile').first.click();assert page.locator('.hs-media-detail').count()==1;page.get_by_role('button',name='Native HA controls').click();assert page.evaluate('events.at(-1)')==media[0]
 assert page.locator('[data-command="tile-next"]').count()==0
 page.evaluate('go("cameras")');assert page.locator('.camera-tile').count()==12;assert '3 minutes' in page.locator('.tile-footer').inner_text();page.locator('.camera-tile').first.click();assert page.evaluate('events.at(-1)')==cameras[0]
 page.locator('[data-command="tile-next"]').click();assert page.locator('.camera-tile').count()==2;page.locator('[data-command="tile-prev"]').click()
 # Snapshot cache is stable within 3 minutes despite token updates.
 assert page.evaluate('c.cameraPicture("camera.x","https://example.test/snapshot?token=1")===c.cameraPicture("camera.x","https://example.test/snapshot?token=2")')
 def fits(selector):
  assert page.evaluate(f'''()=>{{const el=c.shadowRoot.querySelector('{selector}');return el.scrollHeight<=el.clientHeight+2}}'''),selector
 for dims in [(1150,740),(430,880)]:
  page.set_viewport_size({'width':dims[0],'height':dims[1]});page.evaluate('go("cameras")');page.wait_for_timeout(100);fits('.dense-cameras');page.evaluate('go("media")');page.wait_for_timeout(100);fits('.dense-media')
 # Lighting editors preloaded, edits survive entity saves and cross-view selection.
 page.set_viewport_size({'width':1150,'height':740});page.evaluate('show(4)');assert page.locator('.fixture').count()==2;assert 'Living room ceiling' in page.locator('.fixture').last.inner_text()
 page.locator('.fixture').last.locator('input').first.fill('Ceiling fixture');page.get_by_role('button',name='Save lighting settings').click();assert page.evaluate('c.cfg.light_groups[0].name')=='Ceiling fixture'
 page.evaluate('show(5)');assert 'Ceiling fixture' in page.locator('.mapping').first.inner_text();page.locator('.mapping').first.locator('select').select_option('Upstairs');page.get_by_role('button',name='Save lighting settings').click();assert page.evaluate('c.cfg.light_rooms["light.ceiling_1"]')=='Upstairs';assert page.evaluate('c.cfg.light_rooms["light.ceiling_2"]')=='Upstairs'
 page.evaluate('show(2)');page.get_by_role('button',name='Save changes').click();assert page.evaluate('c.cfg.light_groups[0].name')=='Ceiling fixture';assert page.evaluate('c.cfg.light_rooms["light.ceiling_1"]')=='Upstairs'
 # Offline search and optional HA relay simulation.
 page.evaluate('show(3)');page.locator('#team-search').fill('Falcons');page.get_by_role('button',name='Atlanta Falcons',exact=True).click();assert page.evaluate('hsPrefs(base).sports_teams[0].id')=='1'
 page.locator('#find').click();page.wait_for_timeout(100);assert 'Online lookup unavailable' in page.locator('homestar-4000-sports-settings .status').inner_text()
 page.evaluate('h.services={rest_command:{homestar_espn:{}}};go("sports")');page.wait_for_timeout(250);assert 'ATL 21 - Opponent 14' in page.locator('.sports-list').inner_text();assert page.evaluate('requests.some(x=>typeof x==="object"&&x.service==="homestar_espn"&&x.return_response)')
 # Detailed LCARS changes across pages and rail navigation.
 page.evaluate('savePrefs({theme:"lcars"});go("climate")');assert 'LIFE SUPPORT' in page.locator('.lcars-status').inner_text();assert page.locator('.lcars-rail button').count()==9
 page.locator('.lcars-rail button').filter(has_text='VISUAL SCAN').click();assert page.evaluate('c.currentPage()')=='cameras';assert 'OPTICAL SENSORS' in page.locator('.lcars-status').inner_text()
 assert not errors, errors
 print('PASS: v1.2 migration, motion, swipe, selectors, multi-calendar, 12 selected media/12 cameras, pagination, editors, offline sports/relay, LCARS')
 browser.close()
