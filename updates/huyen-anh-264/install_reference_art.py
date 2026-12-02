"""Embed reference-based, offline-compatible sprite sheets into Shadow Blade."""
import base64
import json
from pathlib import Path

ROOT = Path(__file__).parent
ASSETS = ROOT / 'reference-art'
BOSS_SHEETS = {
    'bosses-namek-and-super.webp': [
        'Xên hoàn thiện', 'Janemba', ['Broly', 2], 'Kid Buu',
        'Bill', 'Whis', 'Jiren', 'Nappa',
    ],
    'bosses-saiyan-and-frieza.webp': [
        'Raditz', 'Dodoria', ['Fide', 2], 'Golden Fide',
        'Black Fide', ['Cooler', 2], 'Cell Max', 'Hit',
    ],
    'bosses-super-and-saiyan.webp': [
        'Vegeta', ['Zamasu hợp thể', 0], ['Moro', 0], 'Granolah',
        'Gamma 1', 'Gamma 2', 'Champa', 'Vados',
    ],
    'bosses-movies-and-gt.webp': [
        'Bojack', 'Turles', 'Pikkon', 'Lord Slug',
        'Omega Shenron', ['Toppo', [0, 1]], 'Kefla', ['Gas', [0, 1]],
    ],
}
FORMS = {
    6: 'vegeta-ss4-gt.webp',
    17: 'orange-piccolo.webp', 18: 'orange-piccolo.webp',
    50: 'frieza-third-form.webp',
}


def data_uri(name):
    return 'data:image/webp;base64,' + base64.b64encode((ASSETS / name).read_bytes()).decode('ascii')


def install(source):
    def swap(old, new):
        nonlocal source
        assert source.count(old) == 1, old
        source = source.replace(old, new, 1)

    sheets = {data_uri(name): tiles for name, tiles in BOSS_SHEETS.items()}
    art = (ROOT / 'reference_bosses.js').read_text(encoding='utf-8')
    art = art.replace('__BOSS_SHEETS__', json.dumps(sheets, ensure_ascii=False))
    swap('const BossMaster59=(()=>{', art + '\nconst BossMaster59=(()=>{')
    swap("phase=Math.max(0,Math.min(2,phase|0));let f=Math.floor(Math.max(0,t)*10)%8,modern=",
         """phase=Math.max(0,Math.min(2,phase|0));
const reference=BossReferenceArt.draw(name,phase,pose,t,motion);
if(reference){metadata.set(reference,{name,phase,pose,t});return reference;}
let f=Math.floor(Math.max(0,t)*10)%8,modern=""")
    # Keep the preceding user-installed character packs ahead of the built-in reference renders.
    form_images = json.dumps({data_uri(name): [form for form, image in FORMS.items() if image == name]
                              for name in dict.fromkeys(FORMS.values())})
    swap(' const recolors=new Map(), hands=new WeakMap();',
         f""" const dedicatedReady=Promise.all(Object.entries({form_images}).map(async ([src,ids])=>{{
  const img=new Image();
  img.src=src;
  try{{await img.decode();for(const id of ids)formArt.set(id,img);}}catch{{}}
 }}));
 const recolors=new Map(), hands=new WeakMap();""")
    swap('  const dedicated=formArt.get(f);',
         '''  const dedicated=Forms89.belongs(f,r)?formArt.get(f):null;''')
    swap('  if(dedicated&&!method&&ArsenalSprite.forms[f]?.race===r)return dedicated;',
         '  if(dedicated&&!method)return dedicated;')
    swap('  const src=merged||atlas[r];',
         '''  const reference=!merged&&ReferenceForms.hasSeparateAtlas(f)?dedicated:null;
  const src=merged||reference||atlas[r];''')
    swap('   if(tintHair)paintHair', '   if(!reference&&tintHair)paintHair')
    swap('   const rosterForm=RosterForms.profiles[f]?.race===r;',
         '   const rosterForm=!reference&&RosterForms.profiles[f]?.race===r;')
    swap('   else if(colors&&(r!==1||ss4.has(f)))',
         '   else if(!reference&&colors&&(r!==1||ss4.has(f)))')
    swap('return {size,tint,details};', f'return {{size,tint,details,hasSeparateAtlas:id=>{list(FORMS)}.includes(id)}};')
    swap(' return {ready,select,draw,supports,hand,hasFormArt:',
         ' return {ready:Promise.all([ready,dedicatedReady]),select,draw,supports,hand,hasFormArt:')
    swap('0.265.12 · Hình thái theo mẫu', '0.265.13 · Boss và hình thái chibi')
    return source
