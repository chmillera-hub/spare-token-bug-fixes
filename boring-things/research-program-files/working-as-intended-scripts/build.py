import re,pathlib
d=pathlib.Path(__file__).parent; parts=[]
for f in ['engine','content1','content2','content3','content4','art','sound','ui']:
    t=(d/f'{f}.js').read_text(); t=re.sub(r"^if\(typeof module.*$",'',t,flags=re.M)
    if f=='engine': t="const E=(()=>{\n"+t+"\nreturn ENGINE;\n})();"
    parts.append(f'// ==================== {f} ====================\n'+t)
h=(d/'shell.html').read_text().replace('/*CODE*/','\n'.join(parts))
(d/'play.html').write_text(h); print(len(h))
# the version that a chatbot plays by typing
parts=[]
for f in ['engine','content1','content2','content3','content4','text-player']:
    t=(d/f'{f}.js').read_text(); t=re.sub(r"^if\(typeof module.*$",'',t,flags=re.M)
    if f=='engine': t="const E=(()=>{\n"+t+"\nreturn ENGINE;\n})();"
    parts.append(f'// ==================== {f} ====================\n'+t)
(d/'play-in-text.js').write_text('\n'.join(parts))
