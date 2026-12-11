from pathlib import Path
from playwright.sync_api import sync_playwright
import yaml
import datetime
import os

ROOT = Path(__file__).resolve().parents[1]
views = yaml.safe_load((ROOT / 'tests/legacy-dashboard.yaml').read_text())['views']
by_path = {v['path']: v['cards'][0] for v in views}
assert by_path['credits']['type'] == 'custom:homestar-4000-credits'
cfg, settings, entities, sports, groups, mapping = [by_path[p] for p in ('home', 'settings', 'entities', 'sports-settings', 'lighting-groups', 'room-mapping')]
cfg['media_players'] = entities['media_players'] = ['media_player.demo']
cfg['cameras'] = entities['cameras'] = ['camera.demo']
states = {}
def add(id, state, **attributes):
    states[id] = dict(entity_id=id, state=str(state), attributes=attributes)
add('climate.home', 'heat', current_temperature=68, temperature=65, current_humidity=45, hvac_action='idle')
add('climate.upstairs', 'cool', current_temperature=70, temperature=72, hvac_action='idle')
for r in cfg['rooms']:
    for source in r['sensors']:
        for kind, id in source.items():
            add(id, 70 if kind == 'temperature' else 45 if kind == 'humidity' else 80, device_class=kind)
for id in ['light.ceiling_1', 'light.ceiling_2', 'light.reading_lamp']:
    add(id, 'on', friendly_name=id)
add('light.living_room_ceiling', 'on', entity_id=['light.ceiling_1', 'light.ceiling_2'])
add('fan.living_room', 'on', percentage=50)
add('calendar.home', 'off')
add('weather.home', 'partlycloudy', temperature=45, humidity=70, wind_speed=5, wind_bearing=315, wind_speed_unit='mph')
add('sun.sun', 'above_horizon')
add('binary_sensor.demo_door', 'on', device_class='door', friendly_name='Demo door')
add('camera.demo', 'idle', friendly_name='Demo camera')
add('media_player.demo', 'playing', media_title='Demo track', media_artist='Demo artist', volume_level=0.4, supported_features=16389)
now = datetime.datetime.now(datetime.timezone.utc)
def event(offset, complete):
    return dict(date=(now+datetime.timedelta(days=offset)).isoformat(), competitions=[dict(status=dict(type=dict(completed=complete,state='post' if complete else 'pre')),competitors=[dict(team=dict(id='1'),score='24',homeAway='home'),dict(team=dict(id='2',shortDisplayName='Demo opponent'),score='17')])])
with sync_playwright() as pw:
    kwargs = {'args':['--no-sandbox']}
    if os.getenv('CHROMIUM_PATH'): kwargs['executable_path'] = os.environ['CHROMIUM_PATH']
    browser = pw.chromium.launch(**kwargs)
    page = browser.new_page(viewport={'width':1440,'height':820}, has_touch=True)
    errors = []; page.on('pageerror', lambda e:errors.append(str(e)))
    page.set_content('<homestar-4000></homestar-4000><homestar-4000-settings style="display:none"></homestar-4000-settings><homestar-4000-entities style="display:none"></homestar-4000-entities><homestar-4000-sports-settings style="display:none"></homestar-4000-sports-settings>')
    page.evaluate("""() => {const m=new Map(); Object.defineProperty(window,'localStorage',{value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})}""")
    page.evaluate("""data=>{window.fetch=async url=>({ok:true,json:async()=>String(url).includes('/teams?')?data.teams:data.schedule})}""", {'teams':{'sports':[{'leagues':[{'teams':[{'team':{'id':'1','displayName':'Demo team'}}]}]}]},'schedule':{'season':{'year':now.year},'events':[event(-1,True),event(2,False)]}})
    page.add_script_tag(path=str(ROOT/'homestar-4000.js'))
    page.evaluate('''({cfg,settings,entities,sports,states})=>{window.c=document.querySelector('homestar-4000');window.s=document.querySelector('homestar-4000-settings');window.e=document.querySelector('homestar-4000-entities');window.sp=document.querySelector('homestar-4000-sports-settings');window.calls=[];window.events=[];const h={states,config:{time_zone:'UTC'},callApi:async()=>[],callService:async(...a)=>calls.push(a)};c.setConfig(cfg);c.hass=h;s.setConfig(settings);s.hass=h;e.setConfig(entities);e.hass=h;sp.setConfig(sports);c.addEventListener('hass-more-info',ev=>events.push(ev.detail.entityId));}''',dict(cfg=cfg,settings=settings,entities=entities,sports=sports,states=states))
    page.wait_for_timeout(200)
    assert page.evaluate('c.pageIds.length') == 9
    assert 'Main HVAC' in page.locator('homestar-4000 .body').inner_text()
    page.evaluate("c.page=c.pageIds.indexOf('lights');c.render()")
    assert page.locator('[data-group="light.living_room_ceiling"]').count()==1
    page.evaluate("c.page=c.pageIds.indexOf('fans');c.render()")
    assert '50%' in page.locator('.fan-row').inner_text()
    page.evaluate("c.page=c.pageIds.indexOf('media');c.render();c.paused=true;c.restart()")
    assert 'Demo track' in page.locator('.media-tile').inner_text()
    page.locator('.media-tile').click()
    page.get_by_role('button',name='Native HA controls').click()
    assert page.evaluate('events.at(-1)') == 'media_player.demo'
    page.evaluate("c.page=c.pageIds.indexOf('cameras');c.render()")
    page.locator('.camera-tile').click()
    assert page.evaluate('events.at(-1)') == 'camera.demo'
    page.evaluate("c.style.display='none';s.style.display='block'")
    page.locator('#hs-theme').select_option('lcars')
    assert page.evaluate('c.screen.dataset.theme') == 'lcars'
    assert page.locator('homestar-4000-settings .hs-settings-fold').filter(has_text='Slideshow pages').first.evaluate('e=>!e.open')
    page.locator('homestar-4000-settings .hs-settings-fold > summary').filter(has_text='Slideshow pages').click()
    page.locator('[aria-label="Enable cameras"]').uncheck()
    assert 'cameras' not in page.evaluate('c.pageIds')
    page.locator('[aria-label="Move weather up"]').click()
    assert page.evaluate('c.prefs.page_order.indexOf("weather")<c.prefs.page_order.indexOf("sports")')
    # Exercise a real mouse drag on the pointer-capture handle, not just arrow ordering.
    grip=page.locator('[aria-label="Drag fans"]');grip.scroll_into_view_if_needed()
    target=page.locator('[aria-label="Drag lights"]');target.scroll_into_view_if_needed()
    a,b=grip.bounding_box(),target.bounding_box()
    page.mouse.move(a['x']+a['width']/2,a['y']+a['height']/2);page.mouse.down()
    page.mouse.move(b['x']+b['width']/2,b['y']+b['height']/2,steps=8);page.mouse.up()
    assert page.evaluate("c.prefs.page_order.indexOf('fans') < c.prefs.page_order.indexOf('lights')")
    page.evaluate("s.style.display='none';sp.style.display='block'")
    page.locator('#find').click();page.get_by_role('button',name='Demo team',exact=True).click()
    page.evaluate("sp.style.display='none';c.style.display='block';c.page=c.pageIds.indexOf('sports');c.render();c.resize()")
    page.wait_for_timeout(400)
    assert '24 -' in page.locator('.sports-list').inner_text()
    page.evaluate("c.page=c.pageIds.indexOf('weather');c.render()")
    assert 'PARTLY CLOUDY' in page.locator('.weather-now').inner_text()
    assert not errors, errors
    print('PASS: HomeStar generic smoke test')
    browser.close()
