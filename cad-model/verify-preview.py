from pathlib import Path
from playwright.sync_api import sync_playwright
import json
folder=Path(__file__).resolve().parent/'preview'
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--no-sandbox'])
 page=browser.new_page(viewport={'width':900,'height':760},device_scale_factor=1)
 errors=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto((folder/'preview-local.html').as_uri())
 frame=page.frame_locator('iframe')
 frame.locator('canvas[data-rendered]').wait_for()
 for view in ['relief','face','dos','profil']:
  frame.locator('[data-view='+view+']').click()
  page.screenshot(path=str(folder/('check-'+view+'.png')))
  assert int(frame.locator('canvas').get_attribute('data-rendered'))>100
 frame.locator('[data-view=relief]').click()
 old=frame.locator('canvas').screenshot()
 frame.locator('#levier-yaw').fill('65')
 frame.locator('#levier-yaw').dispatch_event('input')
 assert old!=frame.locator('canvas').screenshot(),'Rotation sans effet'
 for width in [360,736]:
  page.set_viewport_size({'width':width,'height':760})
  page.wait_for_timeout(100)
  size=frame.locator('#levier-davenport-v1').evaluate('(el)=>({w:el.clientWidth,s:el.scrollWidth})')
  assert size['s']<=size['w']+1,size
  page.screenshot(path=str(folder/f'check-{width}.png'))
 assert not errors,errors
 print(json.dumps({'erreurs_javascript':errors,'vues_verifiees':4,'rotation':'OK','largeurs':[360,736]},indent=2))
 browser.close()
