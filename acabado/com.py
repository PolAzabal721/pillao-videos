import json,urllib.request,urllib.parse,sys,re
UA={'User-Agent':'PillaoJuegos/1.0 (https://pillaojuegos.com; pillaoavisos@gmail.com)'}
Q={'ps5-slim-disco':['PlayStation 5 Slim console','PS5 Slim'],'switch-2-atras':['Nintendo Switch 2 dock back','Nintendo Switch 2 back'],'ps5-pro-atras':['PlayStation 5 Pro back','PS5 Pro rear'],'iphone-14-128':['iPhone 14 back','iPhone 14 blue'],'iphone-15-128':['iPhone 15 back','iPhone 15 pink'],'iphone-15-pro-256':['iPhone 15 Pro back','iPhone 15 Pro titanium'],'iphone-16-128':['iPhone 16 back','iPhone 16 ultramarine'],'iphone-16-pro-256':['iPhone 16 Pro back','iPhone 16 Pro desert titanium'],'iphone-17-256':['iPhone 17 back','iPhone 17'],'iphone-17-pro-256':['iPhone 17 Pro back','iPhone 17 Pro orange'],'galaxy-s23-128':['Samsung Galaxy S23 back','Galaxy S23'],'galaxy-s24-ultra-256':['Samsung Galaxy S24 Ultra back','Galaxy S24 Ultra'],'galaxy-s25-256':['Samsung Galaxy S25 back','Galaxy S25'],'galaxy-s25-ultra-256':['Samsung Galaxy S25 Ultra back','Galaxy S25 Ultra'],'galaxy-s26-ultra-256':['Samsung Galaxy S26 Ultra'],'pixel-8-128':['Google Pixel 8 back','Pixel 8'],'pixel-9-128':['Google Pixel 9 back','Pixel 9'],'pixel-9-pro-256':['Google Pixel 9 Pro back','Pixel 9 Pro']}
R={}
for k,qs in Q.items():
    vis={}
    for q in qs:
        u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',generator='search',gsrnamespace=6,gsrsearch=q+' filetype:bitmap',gsrlimit=12,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=330))
        try:d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))
        except Exception as e:print(k,repr(e)[:100]);continue
        for p in (d.get('query',{}).get('pages') or {}).values():
            i=p['imageinfo'][0];m=i.get('extmetadata',{});vis[p['title']]=dict(t=p['title'],u=i['url'],m=i.get('thumburl'),w=i['width'],h=i['height'],l=m.get('LicenseShortName',{}).get('value'),a=re.sub('<[^>]+>','',m.get('Artist',{}).get('value',''))[:60].strip())
    R[k]=list(vis.values())[:16];print(k,len(R[k]))
json.dump(R,open('com/r.json','w'),ensure_ascii=False,indent=0)
