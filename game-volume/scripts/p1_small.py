from p1_comp import *
from p1_keywords import traffic,SEEDS,FOUND
import glob,gzip,json
BIG=set('reddit.com youtube.com facebook.com instagram.com x.com twitter.com pinterest.com quora.com medium.com amazon.com wikipedia.org steampowered.com steamcommunity.com apple.com google.com microsoft.com xbox.com nintendo.com playstation.com epicgames.com imdb.com cnet.com softonic.com wired.com target.com bestbuy.com buzzfeed.com tiktok.com linkedin.com walmart.com etsy.com ebay.com fandom.com ign.com gamespot.com nytimes.com roblox.com'.split())
def base(d): return re.sub(r'^www\.','',d)
def cands():
    c=collections.Counter()
    for f in glob.glob(RAW+'/competitors_us*')+glob.glob(RAW+'/serp_competitors_us*'):
        for i in json.load(gzip.open(f,'rt'))['task']['result'][0]['items'] or []: c[base(i['domain'])]+=1
    for a in list(c):
        if a in BIG or re.search(r'\.gov|\.edu|google|wikipedia|\.in$',a) or a in SEEDS+FOUND: del c[a]
    return [a for a,_ in c.most_common(420)]
if __name__=='__main__':
    C=cands(); t=traffic(C,'bulk_traffic_us')
    I=sorted(t['result'][0]['items'],key=lambda i:-(i['metrics']['organic']['etv'] or 0))
    print(len(C)); print('; '.join(f"{i['target']} {i['metrics']['organic']['etv']:.0f}/{i['metrics']['organic']['count']}" for i in I if 800<=i['metrics']['organic']['etv']<=600000)); print('SPENT',spent())
