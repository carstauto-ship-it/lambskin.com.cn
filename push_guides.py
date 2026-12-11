import os,sys,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import upload_oss as U
conf=U.load_conf(); import oss2
auth=oss2.Auth(conf["OSS_AK"],conf["OSS_SK"])
b=oss2.Bucket(auth,"https://"+conf["OSS_ENDPOINT"],conf["OSS_BUCKET"])
root=os.getcwd()
files=glob.glob("guides/*/index.html")+["guides/index.html","sitemap.xml","llms.txt","index.html"]
for f in files:
    ct=U.CONTENT_TYPES.get(os.path.splitext(f)[1],"application/octet-stream")
    b.put_object_from_file(f,f,headers={"Content-Type":ct,"Cache-Control":"public, max-age=600"})
    print("up",f)
print("done",len(files))
