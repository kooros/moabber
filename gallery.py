import json,base64
from PIL import Image,ImageDraw,ImageFont
t=json.load(open('titles.json'));N=[('traction_inverter','Traction inverter'),('multilevel_inverter','Multi-level inverter'),('multilevel_softswitching_inverter','Multi-level soft-switching inverter'),('obc','On-board charger'),('dcdc','DCDC converter'),('body_electronics','Body electronics'),('emc_filter','EMC active filter'),('ecg','Portable ECG'),('eeg','EEG'),('laundry_controller','Laundry machine controller'),('autoclave','Autoclave controller'),('diffusion','Diffusion measurement'),('3d_measurement','3D measurement tool')]
h='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Pick your project pictures</title><style>body{font:16px/1.5 Arial,sans-serif;color:#222;margin:0 auto;max-width:980px;padding:20px 20px 110px;background:#fff}h1{font-size:24px;margin:0}h2{font-size:18px;margin:28px 0 8px}.r{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px}.o{border:3px solid #ddd;border-radius:10px;padding:10px;cursor:pointer;display:block}.o:has(input:checked){border-color:#0078ff;background:#f0f7ff}.o img{width:100%;border-radius:8px;display:block;margin-bottom:8px}.o a{color:#005fcc}#b{position:fixed;bottom:0;left:0;right:0;background:#2a2a2a;color:#fff;padding:12px 20px;display:flex;gap:14px;align-items:center}#p{flex:1;font-size:14px}button{font:inherit;padding:8px 16px;border:0;border-radius:6px;background:#0078ff;color:#fff;cursor:pointer}</style><h1>Pick your project pictures</h1><p>Choose one option per project, then copy your picks into the chat. Download saves the picture under the file name your page expects.</p>'''
for i,(k,n) in enumerate(N,1):
    h+=f'<h2>{i}. {n}</h2><div class="r">'
    for l in 'AB':
        d=base64.b64encode(open(f'options/{k}_{l}.jpg','rb').read()).decode()
        h+=f'<label class="o"><img alt="{t[k+"_"+l]}" src="data:image/jpeg;base64,{d}"><input type="radio" name="{i}" value="{i}{l}"> <b>{i}{l}</b> {t[k+"_"+l]}<br><a download="{k}.jpg" href="data:image/jpeg;base64,{d}">Download {k}.jpg</a></label>'
    h+='</div>'
h+='''<div id="b"><span id="p" aria-live="polite">No picks yet</span><button>Copy picks</button></div><script>const p=document.getElementById('p'),g=()=>[...document.querySelectorAll('input:checked')].map(e=>e.value).join(', ');document.onchange=()=>p.textContent='My picks: '+g();document.querySelector('button').onclick=async()=>{if(!g())return p.textContent='Choose a picture first';const s='My picks: '+g();try{await navigator.clipboard.writeText(s);p.textContent=s+' (copied)'}catch{p.textContent=s;getSelection().selectAllChildren(p)}}</script></html>'''
open('picture-picker.html','w',encoding='utf-8').write(h)
f=ImageFont.truetype('arialbd.ttf',24)
def sheet(part,out,start):
    im=Image.new('RGB',(1800,len(part)//2*0+(-(-len(part)//2))*390),'white');d=ImageDraw.Draw(im)
    for j,(k,n) in enumerate(part):
        x,y=j%2*900,j//2*390;d.text((x+15,y+12),f'{start+j}. {n}',fill='#222',font=f)
        for q,l in enumerate('AB'):
            im.paste(Image.open(f'options/{k}_{l}.jpg').resize((430,322)),(x+10+q*440,y+48));d.rectangle((x+10+q*440,y+48,x+439+q*440,y+369),outline='#bbb');d.text((x+20+q*440,y+338),l,fill='#0078ff',font=f)
    im.save(out)
sheet(N[:7],'overview-automotive.png',1);sheet(N[7:],'overview-non-automotive.png',8)
