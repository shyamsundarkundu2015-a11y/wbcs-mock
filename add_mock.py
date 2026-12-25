# নতুন মক যোগ: python add_mock.py mock14.json   (এই ফোল্ডার থেকেই চালাও)
import sys,re,json,base64,hashlib,os
P='data/index.js'
s=open(P,encoding='utf-8').read()
index=json.loads(s[s.index('['):s.rindex(']')+1])
for f in sys.argv[1:]:
    m=json.loads(open(f,encoding='utf-8-sig').read().strip().rstrip(','))
    mid=m['id']
    def walk(x):
        if isinstance(x,dict): return {k:walk(v) for k,v in x.items()}
        if isinstance(x,list): return [walk(v) for v in x]
        if not isinstance(x,str): return x
        def save(g):
            raw=base64.b64decode(g.group(2)); name=f"{mid}-{hashlib.md5(raw).hexdigest()[:8]}.{g.group(1)}"
            open('images/'+name,'wb').write(raw); return 'images/'+name
        return re.sub(r'data:image/(png|jpeg|gif|webp);base64,([A-Za-z0-9+/=]+)',save,x)
    q=walk(m.pop('questions'))
    body=',\n'.join(json.dumps(k)+':[\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in v)+'\n]' for k,v in q.items())
    open(f'data/{mid}.js','w',encoding='utf-8').write('window.MOCK_Q = window.MOCK_Q || {};\nwindow.MOCK_Q['+json.dumps(mid)+'] = {\n'+body+'\n};\n')
    m['counts']={k:len(v) for k,v in q.items()}
    old=[i for i,x in enumerate(index) if x['id']==mid]
    if old: index[old[0]]=m
    else: index.append(m)
    print('OK',mid,sum(m['counts'].values()),'questions')
open(P,'w',encoding='utf-8').write('window.MOCK_INDEX = [\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in index)+'\n];\n')
