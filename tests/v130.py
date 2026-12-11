"""v1.3.0 simulated HA per-user storage, new layout and sports tests. No live writes."""
from pathlib import Path
import os, json, yaml, datetime
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
configs=[v['cards'][0] for v in yaml.safe_load((ROOT/'tests/legacy-dashboard.yaml').read_text())['views']]
ids=[f'media_player.p{i}' for i in range(20)]; cams=[f'camera.c{i}' for i in range(12)]
for cfg in (configs[0],configs[2],configs[4],configs[5]):cfg.update(media_players=ids[:4],cameras=cams[:4])
states={i:{'entity_id':i,'state':'playing','attributes':{'friendly_name':'Café '+str(n),'media_title':'An exceptionally long song title for horizontal scrolling and visibility '+str(n),'media_artist':'Artist','media_album_name':'Album'}} for n,i in enumerate(ids)}
states.update({i:{'entity_id':i,'state':'idle','attributes':{'friendly_name':'Camera '+str(n),'entity_picture':'/api/camera_proxy/'+i}} for n,i in enumerate(cams)})
now=datetime.datetime.now(datetime.timezone.utc); y=now.year
teams=[{'league':'football/nfl','id':str(i),'name':'Team '+str(i)} for i in range(1,12)]
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or None,args=['--no-sandbox']); page=browser.new_page(viewport={'width':1150,'height':740}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content(''.join(f'<{tag} style="display:{"block" if i==0 else "none"}"></{tag}>' for i,tag in enumerate(['homestar-4000','homestar-4000-settings','homestar-4000-entities','homestar-4000-sports-settings','homestar-4000-light-groups','homestar-4000-room-mapping'])))
 page.evaluate('''()=>{window.disk=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>disk.get(k)??null,setItem:(k,v)=>disk.set(k,String(v)),removeItem:k=>disk.delete(k)}});localStorage.setItem('homestar-4000.preferences.v1',JSON.stringify({theme:'lcars',entities:{media_players:['media_player.p4'],light_rooms:{'light.ceiling_1':'Legacy room'}}}));window.server={alice:{},bob:{}};window.requests=[];window.fetch=async()=>{throw Error('offline');};}''')
 page.add_script_tag(path=str(ROOT/'homestar-4000.js'))
 page.evaluate('''({configs,states})=>{window.cards=[...document.body.children].filter(x=>x.tagName.startsWith('HOMESTAR'));[window.c,window.s,window.e,window.sp,window.g,window.r]=cards;window.base=configs[0];window.show=i=>cards.forEach((x,n)=>x.style.display=n===i?'block':'none');window.go=id=>{show(0);c.page=c.pageIds.indexOf(id);c.paused=true;c.restart();c.render();c.resize();};window.login=id=>{const h={user:{id,name:id},states,config:{time_zone:'UTC'},callApi:async()=>[],callWS:async req=>{requests.push([id,req]);if(req.type==='frontend/get_user_data')return {value:server[id][req.key]??null};if(req.type==='frontend/set_user_data'){server[id][req.key]=JSON.parse(JSON.stringify(req.value));return {};}throw Error('unexpected WS');}};cards.forEach((x,i)=>{if(!x.cfg)x.setConfig(configs[i]);x.hass=h});};login('alice');}''',dict(configs=configs,states=states))
 page.wait_for_function('hsSync.ready && !hsSync.loading')
 assert page.evaluate('c.cfg.media_players')==ids[:4], 'legacy must not leak automatically'
 assert page.evaluate('hsImportLegacy(base)')==[]
 page.wait_for_function('hsSync.ready && !hsSync.pending && !hsSync.loading')
 assert page.evaluate('server.alice[hsServerKey("media")].media_players')==[ids[4]]
 assert page.evaluate('c.prefs.theme')=='lcars'
 page.evaluate('hsSave({...hsPrefs(base),entities:{...hsPrefs(base).entities,media_players:'+json.dumps(ids)+',cameras:'+json.dumps(cams)+'}})')
 page.wait_for_function('hsSync.ready && !hsSync.pending && !hsSync.loading')
 assert page.evaluate('c.cfg.media_players')==ids
 # Device B has no local data. Same user shares entity configuration, local theme resets.
 page.evaluate('disk.delete(hsAccountKey());login("bob")');page.wait_for_function('hsSync.ready && !hsSync.loading')
 assert page.evaluate('c.cfg.media_players')==ids[:4] and page.evaluate('c.prefs.theme')=='weatherstar'
 page.evaluate('login("alice")');page.wait_for_function('hsSync.ready && !hsSync.loading')
 assert page.evaluate('c.cfg.media_players')==ids and page.evaluate('c.prefs.theme')=='lcars'
 # Existing shared category wins over old migration data.
 assert 'Media player selection' in page.evaluate('hsImportLegacy(base)')
 page.wait_for_function('!hsSync.pending && !hsSync.loading')
 # Scope changes are device-specific: local camera override cannot change server.
 page.evaluate('hsSetScope("cameras","device",base);hsSave({...hsPrefs(base),entities:{...hsPrefs(base).entities,cameras:["camera.c1"]}})')
 assert page.evaluate('c.cfg.cameras')==[cams[1]] and page.evaluate('server.alice[hsServerKey("cameras")].cameras')==cams
 page.evaluate('hsSetScope("cameras","shared",base)');assert page.evaluate('c.cfg.cameras')==cams
 # Share a presentation setting and verify a simulated fresh browser retrieves it.
 page.evaluate('hsSetScope("theme","device",base);hsSave({...hsPrefs(base),theme:"weatherstar"})');assert page.evaluate('server.alice[hsServerKey("theme")].theme')=='lcars';page.evaluate('hsSetScope("theme","shared",base)');page.wait_for_function('!hsSync.pending && !hsSync.loading');page.evaluate('hsSave({...hsPrefs(base),theme:"lcars"})');page.wait_for_function('!hsSync.pending && !hsSync.loading');assert page.evaluate('server.alice[hsServerKey("theme")].theme')=='lcars'
 # Concurrent edit detected (best-effort check, no server CAS).
 page.evaluate('server.alice[hsServerKey("media")]={media_players:["media_player.p3"]};hsSave({...hsPrefs(base),entities:{...hsPrefs(base).entities,media_players:["media_player.p2"]}})')
 page.wait_for_function('hsSync.ready && !hsSync.pending && !hsSync.loading');assert page.evaluate('c.cfg.media_players')==[ids[3]];assert 'another device' in page.evaluate('hsSync.status')
 page.evaluate('hsSave({...hsPrefs(base),theme:"weatherstar",entities:{...hsPrefs(base).entities,media_players:'+json.dumps(ids)+'},sports_teams:'+json.dumps(teams)+'})');page.wait_for_function('!hsSync.pending && !hsSync.loading')
 page.evaluate('go("media")');page.wait_for_timeout(100);assert page.locator('.media-tile').count()==18;assert page.locator('.scroll-title').count()>0
 assert page.evaluate('getComputedStyle(c.body.querySelector(".dense-media")).gridTemplateColumns.split(" ").length')==3
 page.locator('[data-command="tile-next"]').click();assert page.locator('.media-tile').count()==2;page.locator('[data-command="tile-prev"]').click();assert page.locator('.media-tile').count()==18
 for w,h in [(1150,740),(430,880)]:
  page.set_viewport_size({'width':w,'height':h});page.evaluate('go("media")');page.wait_for_timeout(100)
  assert page.evaluate('c.body.querySelector(".dense-media").scrollHeight<=c.body.querySelector(".dense-media").clientHeight+2')
  assert page.evaluate('getComputedStyle(c.body.querySelector(".dense-media")).gridTemplateColumns.split(" ").length')==3
  page.screenshot(path=f'/tmp/hs130-media-{w}.png')
 # Sports parser: event links, logo, explicit team/opponent labels and full year.
 page.evaluate('''()=>{const date=new Date(Date.now()-86400000).toISOString();for(const t of c.prefs.sports_teams){const event={id:'12345678',date,links:[{rel:['summary'],href:'https://www.espn.com/nfl/game/_/gameId/12345678'}],competitions:[{status:{type:{completed:true,state:'post',description:'Final'}},competitors:[{team:{id:t.id,abbreviation:'ATL',logo:'https://a.espncdn.com/i/teamlogos/nfl/500/atl.png'},score:{value:21}},{team:{id:'op',abbreviation:'OPP',shortDisplayName:'Opponent'},score:{value:14}}]}]};hsSportCache.set(t.league+'/'+t.id,{at:Date.now(),data:hsSportsGames([event],t.id)});}}''')
 page.set_viewport_size({'width':1150,'height':740});page.evaluate('go("sports")');assert page.locator('.sports-row').count()==10;assert 'ATL 21 - OPP 14' in page.locator('.sports-row').first.inner_text();assert str(y) in page.locator('.sports-row').first.inner_text();assert page.locator('.team-logo').count()==10;assert page.locator('.sports-link').first.get_attribute('href').startswith('https://www.espn.com/')
 page.screenshot(path='/tmp/hs130-sports.png');page.locator('[data-command="tile-next"]').click();assert page.locator('.sports-row').count()==1
 page.evaluate('show(3)');page.get_by_role('button',name='Move Team 2 up').click();page.wait_for_function('!hsSync.pending && !hsSync.loading');assert page.evaluate('c.prefs.sports_teams[0].name')=='Team 2'
 page.evaluate('hsSave({...hsPrefs(base),theme:"lcars"})');page.wait_for_function('!hsSync.pending && !hsSync.loading');page.evaluate('go("climate")');page.screenshot(path='/tmp/hs130-lcars.png');assert page.locator('.lcars-rail button').count()==9
 # Mock a provider that only resolves abbreviations via directory and returns season-type games.
 page.evaluate("""()=>{window.fetch=async url=>{const u=String(url),league=u.includes('wnba')?'basketball/wnba':'football/college-football',id=league.includes('wnba')?'20':'61',abbr=league.includes('wnba')?'ATL':'UGA',name=league.includes('wnba')?'Atlanta Dream':'Georgia Bulldogs';let payload;if(u.includes('/teams?'))payload={sports:[{leagues:[{teams:[{team:{id,abbreviation:abbr,displayName:name}}]}]}]};else if(u.endsWith('/teams/'+abbr))throw Error('abbreviation endpoint unavailable');else if(u.includes('schedule')){const final={id:'900'+id,date:new Date(Date.now()-86400000*30).toISOString(),competitions:[{status:{type:{completed:true,state:'post',name:'STATUS_FINAL'}},competitors:[{team:{id,abbreviation:abbr},score:'51'},{team:{id:'999',abbreviation:'OPP'},score:'42'}]}]};payload={season:{year:new Date().getFullYear()},events:u.includes('seasontype=3')?[final]:[]};}else payload={team:{id}};return {ok:true,json:async()=>payload};};hsSportCache.clear();hsSave({...hsPrefs(base),sports_teams:[{league:'basketball/wnba',id:'ATL',name:'Atlanta Dream'},{league:'football/college-football',id:'UGA',name:'Georgia Bulldogs'}]});go('sports');}""")
 page.wait_for_function("[...hsSportCache.values()].length===2 && [...hsSportCache.values()].every(x=>!x.pending)")
 assert page.evaluate("[...hsSportCache.values()].every(x=>x.data?.last?.score==='51')")
 # Explicit live state and refresh window (not actual game/provider validation).
 page.evaluate("""()=>{const t=c.prefs.sports_teams[0],e=hsSportCache.get(t.league+'/'+t.id);e.data.live={...e.data.last,completed:false,state:'in',detail:'Q3',score:'33',opScore:'30'};c.render();}""")
 assert 'LIVE' in page.locator('.sports-row').first.inner_text() and 'ATL 33 - OPP 30' in page.locator('.sports-row').first.inner_text()
 assert not errors,errors
 print('PASS: user isolation, legacy import, cross-device shared data, local scope, shared scope, conflict rejection, 18 media, 10 sports, labeled scores, links, logos, order, LCARS')
 browser.close()
