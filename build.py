import os;os.chdir(os.path.dirname(os.path.abspath(__file__)))
s=open('src.html').read().replace('__DATA__',open('work/items.json').read())
open('index.html','w').write(s);print(len(s))
