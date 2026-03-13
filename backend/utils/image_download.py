import requests

def download_image(url,path):

 r=requests.get(url)

 with open(path,"wb") as f:

  f.write(r.content)

 return path

import requests

