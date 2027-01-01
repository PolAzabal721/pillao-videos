import json,time,urllib.request,urllib.parse,urllib.error,re
UA={'User-Agent':'PillaoJuegos/1.0 (https://pillaojuegos.com; pillaoavisos@gmail.com)'}
G=[('ps5',dict(generator='search',gsrsearch='"PlayStation 5" slim CFI-2000',gsrnamespace=6,gsrlimit=30)),('ps5',dict(generator='categorymembers',gcmtitle='Category:PlayStation 5 Slim',gcmtype='file',gcmlimit=40)),('p9p',dict(generator='search',gsrsearch='"Pixel 9 Pro" back',gsrnamespace=6,gsrlimit=30)),('p9p',dict(generator='categorymembers',gcmtitle='Category:Google Pixel 9 Pro',gcmtype='file',gcmlimit=40)),('sw2',dict(generator='search',gsrsearch='"Nintendo Switch 2" dock',gsrnamespace=6,gsrlimit=30)),('p5p',dict(generator='search',gsrsearch='"PlayStation 5 Pro"',gsrnamespace=6,gsrlimit=30))]
R={}
for k,g in G:
    for t in range(6):
        u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=330,iiextmetadatafilter='LicenseShortName|Artist',**g))
        try:d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))
        except urllib.error.HTTPError as e:time.sleep(min(60,int(e.headers.get('retry-after') or 20))+3);continue
        P=(d.get('query',{}).get('pages') or {}).values();print(k,len(P),str(d.get('error',''))[:120],flush=True)
        for p in P:
            i=p['imageinfo'][0];m=i.get('extmetadata',{});R.setdefault(k,{})[p['title']]=dict(t=p['title'],u=i['url'],m=i.get('thumburl'),w=i['width'],h=i['height'],l=m.get('LicenseShortName',{}).get('value'),a=re.sub('<[^>]+>','',m.get('Artist',{}).get('value',''))[:60].strip())
        time.sleep(8);break
R={k:list(v.values()) for k,v in R.items()};json.dump(R,open('com/r.json','w'),ensure_ascii=False)
