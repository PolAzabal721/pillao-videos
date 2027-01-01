import re,json,time,urllib.request,urllib.error
s=open('com.py').read();exec(s[:s.index('R={}')].replace('import json','import json'));import urllib.parse
R=json.load(open('com/r.json'))
for vuelta in range(3):
  for k,qs in Q.items():
    if R.get(k):continue
    q=qs[-1] if vuelta==0 else qs[0]
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',maxlag=5,generator='search',gsrnamespace=6,gsrsearch=q+' filetype:bitmap',gsrlimit=24,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=330,iiextmetadatafilter='LicenseShortName|Artist'))
    try:d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))
    except urllib.error.HTTPError as e:t=int(e.headers.get('retry-after') or 30);print(k,e.code,t,flush=True);time.sleep(min(t,90)+5);continue
    L=[]
    for p in (d.get('query',{}).get('pages') or {}).values():
        i=p['imageinfo'][0];m=i.get('extmetadata',{});L.append(dict(t=p['title'],u=i['url'],m=i.get('thumburl'),w=i['width'],h=i['height'],l=m.get('LicenseShortName',{}).get('value'),a=re.sub('<[^>]+>','',m.get('Artist',{}).get('value',''))[:60].strip()))
    R[k]=L;json.dump(R,open('com/r.json','w'),ensure_ascii=False);print(k,len(L),flush=True);time.sleep(20)
print('FIN',flush=True)
