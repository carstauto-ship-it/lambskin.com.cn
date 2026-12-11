import json,re,os,glob,sys
sameAs_map={
 "lambskin.com.cn":["https://dumi-sheepskin.com","https://www.lambskin.com.cn"],
 "dumi-sheepskin.com":["https://dumi-sheepskin.com","https://www.lambskin.com.cn"],
 "soundproof-panel.com.cn":["https://soundproof-panel.com.cn","https://dumi-panel.com"],
 "dumi-panel.com":["https://soundproof-panel.com.cn","https://dumi-panel.com"],
 "dumi-auto.com":["https://dumi-auto.com"],
}
legal_map={"dumi-auto.com":"JINAN CARSTAUTO ACCESSORIES CO.,LIMITED"}
root,site=sys.argv[1],sys.argv[2]
files=glob.glob(os.path.join(root,"guides","*","index.html"))+[os.path.join(root,"guides","index.html")]
n=0
for f in files:
    h=open(f,encoding="utf-8").read()
    def fix(m):
        try: d=json.loads(m.group(1))
        except Exception: return m.group(0)
        g=d.get("@graph",[d])
        for node in g:
            if node.get("@type")=="Organization":
                node["sameAs"]=[u for u in sameAs_map[site]]
                if node.get("legalName") is None and site in legal_map:
                    node["legalName"]=legal_map[site]
        if "@graph" in d:
            d["@graph"]=g
        return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False)+'</script>'
    h2=re.sub(r'<script type="application/ld\+json">(.*?)</script>',fix,h,flags=re.S)
    if h2!=h:
        open(f,"w",encoding="utf-8").write(h2); n+=1
print(f"{site}: patched {n} files")
