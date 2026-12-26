import requests,re,json
UA={'User-Agent':'VentiVerseBook/1.0 (bill.truschel@gmail.com)'}
F={'vesalius':'Vesalius Fabrica portrait.jpg','pulmotor':'Reviving wounded German with Pulmotor LCCN2014699399.jpg','drinker':'Philip_Drinker_1939.jpg',
'ironlung':'Iron_lung_CDC.jpg','clark':'Dr._Leland_C._Clark_Jr_2005.jpg','bird':'Forrest_Bird_20081210-3_5e5u0049-515h.jpg','ards':'ARDSSevere.png',
'irds':'X-ray_of_infant_respiratory_distress_syndrome_(IRDS).png','cpap':'CPAP.png','brochard':'Laurent_BROCHARD.jpg','niv':'BIPAP.JPG',
'servo':'Servo_I_Ventilator.jpg','hfnc':'HFT_diagram.png','prone':'Supine_and_prone_diagrams-en.svg','clarkel':'Clark_Oxygen_Electrode.png'}
cred={}
for k,f in F.items():
    m=requests.get('https://en.wikipedia.org/w/api.php',params=dict(action='query',titles='File:'+f,prop='imageinfo',iiprop='url|extmetadata',iiurlwidth=700,format='json'),headers=UA).json()
    ii=list(m['query']['pages'].values())[0]['imageinfo'][0]; e=ii['extmetadata']
    url=ii.get('thumburl') or ii['url']
    if f.endswith('.svg'): url=ii['thumburl']
    open(k+'.'+url.split('.')[-1].split('?')[0].lower().replace('jpeg','jpg'),'wb').write(requests.get(url,headers=UA).content)
    cred[k]=dict(file=f,lic=e.get('LicenseShortName',{}).get('value',''),artist=re.sub(r'\s+',' ',re.sub('<[^>]+>','',e.get('Artist',{}).get('value',''))).strip()[:80],page=ii['descriptionurl'])
json.dump(cred,open('credits.json','w'),indent=1)
for k,v in cred.items(): print(k,'|',v['lic'],'|',v['artist'])
r=requests.get('https://en.wikipedia.org/w/api.php',params=dict(action='query',titles='Forrest Bird',prop='extracts',explaintext=1,format='json'),headers=UA).json()
t=list(r['query']['pages'].values())[0]['extract']
for s in re.split(r'(?<=\.)\s',t):
    if 'Mark 7' in s or 'Bird Universal' in s or 'Babybird' in s: print('>>',s[:300])
