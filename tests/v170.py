"""v1.7 regression: nested HA icon rendering, LCARS alignment, original WeatherStar layout."""
from pathlib import Path
import os, yaml
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
cfgs=[v['cards'][0] for v in yaml.safe_load((ROOT/'tests/legacy-dashboard.yaml').read_text())['views']]
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or None,args=['--no-sandbox']);page=browser.new_page(viewport={'width':1150,'height':740});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content('<homestar-4000></homestar-4000><homestar-4000-entities style="display:none"></homestar-4000-entities>')
 page.evaluate("""()=>{
 customElements.define('ha-svg-icon',class extends HTMLElement{constructor(){super();this.attachShadow({mode:'open'}).innerHTML=`<style>:host{display:var(--ha-icon-display,inline-flex);align-items:center;justify-content:center;position:relative;vertical-align:middle;width:var(--mdc-icon-size,24px);height:var(--mdc-icon-size,24px);fill:currentColor}svg{width:100%;height:100%;display:block}</style><svg viewBox="0 0 24 24"><rect x="2" y="3" width="20" height="18"/></svg>`}});
 customElements.define('ha-icon',class extends HTMLElement{constructor(){super();this.attachShadow({mode:'open'}).innerHTML='<ha-svg-icon></ha-svg-icon>'}});
 }""")
 page.evaluate('''()=>{window.disk=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>disk.get(k)??null,setItem:(k,v)=>disk.set(k,String(v)),removeItem:k=>disk.delete(k)}});window.fetch=async()=>{throw Error('offline mock')};}''');page.add_script_tag(path=str(ROOT/'homestar-4000.js'))
 page.evaluate('''cfg=>{window.c=document.querySelector('homestar-4000');window.e=document.querySelector('homestar-4000-entities');window.remote={};window.base=cfg[0];const sun={entity_id:'sun.sun',state:'below_horizon',attributes:{next_rising:new Date(Date.now()+3600000*12).toISOString(),next_setting:new Date(Date.now()+3600000*23).toISOString()}};window.h={user:{id:'alice',name:'Alice'},states:{'sun.sun':sun,'sensor.moon_phase':{entity_id:'sensor.moon_phase',state:'waning_crescent',attributes:{}},[base.weather||'weather.kfty']:{entity_id:base.weather||'weather.kfty',state:'clear-night',attributes:{temperature:63,temperature_unit:'°F',humidity:94,dew_point:61,visibility:10,pressure:30.1,pressure_unit:'inHg',wind_speed:0}}},config:{time_zone:'UTC'},callApi:async()=>[],callWS:async req=>{if(req.type==='frontend/get_user_data')return {value:remote[req.key]??null};if(req.type==='frontend/set_user_data'){remote[req.key]=req.value;return {}}if(req.type==='lovelace/dashboards/list')return [{url_path:'example-home',title:'Example Home',icon:'mdi:home-heart'}];throw Error('offline mock')}};c.setConfig(base);c.hass=h;e.setConfig(cfg[2]);e.hass=h;window.go=id=>{c.page=c.pageIds.indexOf(id);c.paused=true;c.resize();c.render();};}''',cfgs)
 page.wait_for_function('hsSync.ready && !!hsSync.dashboardDefault')
 # Exercise an actual nested SVG rather than measuring only the empty host.
 for theme in ['lcars','weatherstar']:
  page.evaluate('theme=>hsSave({...hsPrefs(base),theme})',theme);page.wait_for_function('!hsSync.pending')
  for width,height in [(1150,740),(430,930)]:
   page.set_viewport_size({'width':width,'height':height});page.evaluate('go("weather")');page.wait_for_timeout(120)
   m=page.evaluate("""()=>{const a=c.shadowRoot.querySelector('.hs-shortcut'),i=a.querySelector('ha-icon'),inner=i.shadowRoot.querySelector('ha-svg-icon'),svg=inner.shadowRoot.querySelector('svg'),r=a.getBoundingClientRect(),q=i.getBoundingClientRect(),v=svg.getBoundingClientRect(),f=a.closest('.footer').getBoundingClientRect();return {hostX:(q.left+q.right-r.left-r.right)/2,hostY:(q.top+q.bottom-r.top-r.bottom)/2,svgX:(v.left+v.right-r.left-r.right)/2,svgY:(v.top+v.bottom-r.top-r.bottom)/2,edge:f.right-r.right,href:a.getAttribute('href'),icon:i.getAttribute('icon'),font:getComputedStyle(i).fontSize}}""")
   assert abs(m['hostX'])<1.5 and abs(m['hostY'])<1.5 and abs(m['edge'])<2,m
   if theme=='lcars':assert abs(m['svgX'])<1.5 and abs(m['svgY'])<1.5 and m['font']=='0px',m
   assert m['href']=='/example-home' and m['icon']=='mdi:home-heart',m
   assert page.locator('.hs-astronomy').is_visible()
   if theme=='lcars':page.screenshot(path=f'/tmp/hs170-lcars-{width}.png')
 assert not errors,errors
 print('PASS: nested native-style icon geometry in LCARS landscape and portrait, WeatherStar host geometry, shortcut path/icon and astronomy retained');browser.close()
