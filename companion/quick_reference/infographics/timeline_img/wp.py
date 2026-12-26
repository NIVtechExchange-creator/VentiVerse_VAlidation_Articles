import requests,sys,re
UA={'User-Agent':'VentiVerseBook/1.0 (bill.truschel@gmail.com)'}
T=sys.argv[1:]
r=requests.get('https://en.wikipedia.org/w/api.php',params=dict(action='query',titles='|'.join(T),prop='pageimages',piprop='name',redirects=1,format='json'),headers=UA).json()
names={p['title']:p.get('pageimage') for p in r['query']['pages'].values()}
for t,f in names.items():
    if not f: print(t,'-- none'); continue
    m=requests.get('https://en.wikipedia.org/w/api.php',params=dict(action='query',titles='File:'+f,prop='imageinfo',iiprop='url|size|extmetadata',format='json'),headers=UA).json()
    ii=list(m['query']['pages'].values())[0]['imageinfo'][0]; e=ii.get('extmetadata',{})
    a=re.sub('<[^>]+>','',e.get('Artist',{}).get('value',''))[:50]
    print(f"{t} | {f} | {ii['width']}x{ii['height']} | {e.get('LicenseShortName',{}).get('value','')} | {a}")
