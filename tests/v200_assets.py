"""Explicit asset consent, admin gating and visible result, using mock HA only."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or None,args=['--no-sandbox'])
    page=browser.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content('<homestar-4000-settings></homestar-4000-settings>')
    page.evaluate("""()=>{const m=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}});window.fetch=async()=>{throw Error('no external network')};}""")
    page.add_script_tag(path=str(ROOT/'homestar-4000.js'))
    page.evaluate("""()=>{window.calls=[];window.card=document.querySelector('homestar-4000-settings');window.h={user:{id:'test',is_admin:true},states:{},config:{time_zone:'UTC'},services:{homestar_companion:{asset_status:{},install_assets:{}}},callWS:async r=>{if(r.type==='call_service'){calls.push(r);return {response:{groups:{fonts:{present:3,total:3},weather:{present:23,total:23},moon:{present:5,total:5}},installed:['Test.gif'],skipped:[],failed:[]}}}return {}}};card.setConfig({rooms:[]});card.hass=h;}""")
    page.evaluate("document.querySelector('homestar-4000-settings').shadowRoot.querySelectorAll('.hs-settings-fold').forEach(x=>x.open=true)")
    check=page.locator('homestar-4000-settings #hs-asset-check');install=page.locator('homestar-4000-settings #hs-asset-install');consent=page.locator('homestar-4000-settings #hs-asset-consent')
    assert install.is_disabled();assert not check.is_disabled();assert page.evaluate('calls.length')==0
    check.click();page.wait_for_timeout(100);assert page.evaluate('calls[0].service')=='asset_status';assert 'Fonts: 3/3' in page.locator('homestar-4000-settings #hs-asset-counts').inner_text()
    consent.check();assert not install.is_disabled();install.click();page.wait_for_timeout(100)
    assert page.evaluate('calls[1].service_data.accept_personal_use') is True;assert install.is_disabled();assert '1 installed' in page.locator('homestar-4000-settings #hs-asset-status').inner_text()
    page.evaluate("card.hass={...h,user:{...h.user,is_admin:false}}")
    assert check.is_disabled() and install.is_disabled();assert not errors,errors
    print('PASS: no automatic download, status check, admin/consent gates, result and reset')
    browser.close()
