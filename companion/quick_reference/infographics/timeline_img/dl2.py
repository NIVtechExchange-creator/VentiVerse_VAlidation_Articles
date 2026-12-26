import requests,re,json,io
from PIL import Image
UA={'User-Agent':'VentiVerseBook/1.0 (bill.truschel@gmail.com)'}
F={'draeger':'HL Damals – Heinrich Dräger sen.jpg','harvey':'William_Harvey_2.jpg','priestley':'Joseph_Priestley_(NPG).jpg',
'hutchinson':'John_Hutchinson_(1811–1861).jpeg','macewen':'MacEwen-surgeon_and_neurosurgeon.jpg',
'sauerbruch':'Bundesarchiv_Bild_183-R45871,_Prof._Dr._Ferdinand_Sauerbruch.jpg','rhs':'A_man_recuperating_in_bed_at_a_receiving-house_of_the_Royal_Wellcome_V0016537.jpg',
'ecmo':'MeInEcmo.jpg','covid':'Covid-19_SP_-_UTI_V._Nova_Cachoeirinha.jpg','als':'ALS_Affected_neurons_and_muscles.png'}
cred=json.load(open('credits.json')); cred.pop('brochard',None)
for k,f in F.items():
    m=requests.get('https://commons.wikimedia.org/w/api.php',params=dict(action='query',titles='File:'+f,prop='imageinfo',iiprop='url|extmetadata',iiurlwidth=700,format='json'),headers=UA).json()
    ii=list(m['query']['pages'].values())[0]['imageinfo'][0]; e=ii['extmetadata']
    im=Image.open(io.BytesIO(requests.get(ii.get('thumburl') or ii['url'],headers=UA).content)).convert('RGB'); im.save(k+'.jpg',quality=92)
    cred[k]=dict(file=f,lic=e.get('LicenseShortName',{}).get('value',''),artist=re.sub(r'\s+',' ',re.sub('<[^>]+>','',e.get('Artist',{}).get('value',''))).strip()[:80],
      credit=re.sub(r'\s+',' ',re.sub('<[^>]+>','',e.get('Credit',{}).get('value',''))).strip()[:100],page=ii['descriptionurl'])
    print(k,im.size,'|',cred[k]['lic'],'|',cred[k]['artist'],'|',cred[k]['credit'])
json.dump(cred,open('credits.json','w'),indent=1,ensure_ascii=False)
