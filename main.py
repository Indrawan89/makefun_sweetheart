import json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
F=re.findall
def W(s):return F(r'[^\W_]+',s)
def N(s):return[x for x in W(s)if x!='I'and x[0].isupper()]
def S(c):
 n=c['name'];m=c['message'];h=c['history']
 u=[x[6:]for x in h if x[:6]=='user: ']
 o=[x[11:]for x in h if x[:11]=='companion: ']
 g={x.lower()for x in W(m)if len(x)>2}
 r=[]
 for l in u:
  if any(len(x)>2 and x.lower()in g for x in W(l)):r+=[x for x in N(l)if x not in r]
 p=n+', '+M[c['mood']]+'!'
 if r:p+=' I remember '+', '.join(r)+'.'
 if o and[x.lower()for x in W(p)]==[x.lower()for x in W(o[-1])]:p+=' again'
 d=list(dict.fromkeys(N(m)))
 R=[]
 for x in d:
  if R and len(R[-1])+1+len(x)<101:R[-1]+=' '+x
  else:R+=[x]
 return{'reply':p,'remember':R[:10]}
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
for f in os.listdir(I):
 if f.endswith('.in'):
  d=json.load(open(I+'/'+f,encoding='utf-8'))
  open(O+'/'+f[:-3]+'.out','w',encoding='utf-8').write(json.dumps(S(d),ensure_ascii=False)+'\n')
