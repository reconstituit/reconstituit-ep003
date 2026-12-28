import json,re,difflib,sys
a=json.load(open(sys.argv[1])); n=lambda s: re.sub(r'[^a-zăâîșț0-9 ]','',re.sub(r'\[.*?\]','',s).lower().replace('ş','ș').replace('ţ','ț').replace('-',' ')).split()
for k,v in a.items():
    x,y=n(v['text']),n(v['asr'])
    d=[(' '.join(x[i:j]),' '.join(y[p:q])) for t,i,j,p,q in difflib.SequenceMatcher(None,x,y).get_opcodes() if t!='equal']
    if d: print(k,d)
