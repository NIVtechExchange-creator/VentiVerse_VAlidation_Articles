import requests,sys,json
UA={'User-Agent':'VentiVerseBook/1.0 (bill.truschel@gmail.com)'}
API='https://commons.wikimedia.org/w/api.php'
def s(q,n=5):
    r=requests.get(API,params=dict(action='query',generator='search',gsrsearch=q,gsrnamespace=6,gsrlimit=n,prop='imageinfo',iiprop='url|size|extmetadata',format='json'),headers=UA).json()
    out=[]
    for p in (r.get('query',{}).get('pages',{}) or {}).values():
        ii=p['imageinfo'][0]; m=ii.get('extmetadata',{})
        g=lambda k:(m.get(k,{}).get('value','') or '')[:60].replace('\n',' ')
        out.append((p['title'][5:][:70],ii['width'],ii['height'],g('LicenseShortName'),g('Artist')))
    return out
for q in sys.argv[1:]:
    print('##',q)
    for o in s(q): print('  ',o)
