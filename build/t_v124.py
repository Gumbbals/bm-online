"""bm-v90: rolar de novo quando um poder permite (428) e regra de casa em que o 1 não anula sucesso (467)."""
from playwright.sync_api import sync_playwright
import re
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence',attr:{Strength:3,Dexterity:3,Stamina:3,Presence:1,Manipulation:1,Appearance:1,Perception:1,Intelligence:1,Wisdom:1},_bon:6}))")
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('#ra');pg.wait_for_timeout(800)
  pg.select_option('#ra','Strength');pg.select_option('#rb','');pg.select_option('#rd','6');pg.click('[data-act="roll"]');pg.wait_for_timeout(200)
  d1=pg.locator('#out .dice').inner_text()
  pg.click('#out [data-act="reroll"]');pg.wait_for_timeout(200)
  ok('reroll' in pg.locator('#out').inner_text() and pg.locator('.log div').first.inner_text().find('reroll')>=0,'rolar de novo refaz a mesma parada e marca a rolagem como refeita',pg.locator('.log div').first.inner_text()[:80])
  ok(len(pg.locator('#out .dice .d').all())==len(d1.split()),'mesmo número de dados na rolagem refeita')
  def net():
    t=pg.locator('#out .res').inner_text();return int(re.match(r'(-?\d+)',t).group(1))
  def calc(h1):
    ds=[int(x) for x in pg.locator('#out .dice').inner_text().split()]
    s=sum((2 if x==10 else 1) for x in ds if x>=6)-(0 if h1 else ds.count(1));return s
  good=True
  for _ in range(8):
    pg.click('[data-act="roll"]');pg.wait_for_timeout(80)
    if net()!=calc(False):good=False
  ok(good,'regra do livro: cada 1 anula um sucesso')
  pg.check('[data-ck="h1"]');pg.wait_for_timeout(200);good=True;seen1=False
  for _ in range(12):
    pg.click('[data-act="roll"]');pg.wait_for_timeout(80)
    if '1' in pg.locator('#out .dice').inner_text().split():seen1=True
    if net()!=calc(True):good=False
  ok(good,'regra de casa ligada: o 1 não anula sucesso',seen1)
  ok('house rule' in pg.locator('#out').inner_text(),'o resultado avisa que a regra de casa está ligada')
  ok(not errs,'sem erros',errs[:2]);b.close()
