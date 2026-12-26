import json,datetime as D,sys
sys.path.insert(0,'/home/claude/work/m50');from opisy import O,KOL,opis,tagi
OS={o['id']:o for o in json.load(open('/home/claude/work/re2/os.json'))}
X={'2026-12-26':'11:30','2026-12-27':'11:30','2026-12-31':'12:00','2027-01-03':'11:30','2027-01-08':'12:30','2027-01-15':'16:30','2027-01-22':'13:00','2027-01-29':'17:00'}
R=[]
for n,i in enumerate(KOL):
    d=D.date(2026,12,26)+D.timedelta(n);h=X.get(str(d)) or ('17:00' if d>=D.date(2027,2,1) else '15:00')
    f=f"{d:%m-%d}-{h[:2]}-{i}.mp4";s=OS[i]['s'][0];t=O[i][0]
    R.append(dict(id=i,date=f'{d}T{h}:00',file=f,info={"autoPublish":True,"draft":False,"media":["https://raw.githubusercontent.com/JungleJohny/kvora-social/main/rolki/nowe/"+f],"providers":[{"network":x} for x in('facebook','instagram','tiktok','youtube')],"publicationDate":{"dateTime":f'{d}T{h}:00',"timezone":"Europe/Warsaw"},"text":opis(i),"videoCoverMilliseconds":int(min(max(.9,s['d']*.7),s['d']-.25)*1000),"facebookData":{"type":"REEL"},"instagramData":{"type":"REEL","isAiGenerated":True},"tiktokData":{"privacyOption":"PUBLIC_TO_EVERYONE","commercialContentOwnBrand":True,"title":t,"isAigc":True},"youtubeData":{"title":t+' #shorts',"type":"short","privacy":"public","tags":tagi(i),"category":"EDUCATION","madeForKids":False}}))
json.dump(R,open('/home/claude/work/m50/plan50.json','w'),ensure_ascii=False,indent=0)
if __name__=='__main__':
    for r in R:print(r['date'][:16],r['id'],r['info']['videoCoverMilliseconds'],r['info']['tiktokData']['title'])
