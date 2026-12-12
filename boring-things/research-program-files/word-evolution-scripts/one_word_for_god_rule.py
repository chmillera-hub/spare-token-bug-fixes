# Personal rule set by the repository author for the selections he chose: the personal Hebrew name of God is replaced by the word "god"
# in a key phrase file so that the selection uses one word for God. Usage: python3 one_word_for_god_rule.py ph_personal.json
import json,sys
N='yah'+'weh'  # the personal Hebrew name of God written in two pieces so the full name never appears in this file
M={N:'god',N+'s':'gods'}
for f in sys.argv[1:]:
    D=json.load(open(f));uid={};u=[];new=[]
    for x in D['u']:
        y=' '.join(M.get(w,w) for w in x.split())
        if y not in uid: uid[y]=len(u);u.append(y)
        new.append(uid[y])
    D['u']=u;D['seq']=[new[k] for k in D['seq']];json.dump(D,open(f,'w'))
