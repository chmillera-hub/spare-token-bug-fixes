import os  # a copy of shapes-animation.html from the prime-mazes folder must sit beside this script
import asyncio,json
from playwright.async_api import async_playwright
# Fixed grids of size 12 on the eight sided grid (square fill in rooms) and the ten sided grid (bow tie fill in rooms)
# under the four rules for fill in rooms.  Also the two digit reading choices on growing ten sided rooms.
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page()
        await pg.goto('file://'+os.path.abspath('shapes-animation.html'))
        js='''([kind,src,mode,trials])=>{var out=[];for(var t=0;t<trials;t++){var T=makeGrid(kind,12),need=mode?bigCount(T):T.n,nums=numbersFor(src,need,"");if(mode)nums=spreadNums(T,nums);var M=newMaze(T,nums,mode);while(!M.done)stepMaze(M);var info=regionInfo(M),w=longestWalk(M);out.push([M.regions,info.big,w.len,info.door,info.big+w.len+info.door,maxScore(M),w.cut?1:0,T.n,bigCount(T)]);}return out;}'''
        for kind in ('oct','ten'):
            for src in ('pi','primedigits','wholeprime','counting','gap'):
                row=[]
                for mode in ('','closed','open','vanish'):
                    r=(await pg.evaluate(js,[kind,src,mode,1]))[0];row.append('%s %d+%d+%d=%d of %d%s'%(mode or 'read',r[1],r[2],r[3],r[4],r[5],' (at least)' if r[6] else ''))
                print(kind,src,'|',' | '.join(row))
            for mode in ('','closed','vanish'):
                r=await pg.evaluate(js,[kind,'random',mode,100]);print(kind,'random',mode or 'read','average %.1f%% of the highest possible score over 100 runs'%(sum(100*x[4]/x[5] for x in r)/len(r)),'rooms',r[0][7],'large',r[0][8])
        for src,hd,fs in [('harmonic',str(x),'sig') for x in (1,2,3,4,5,6)]+[('fractions',str(x),'sig') for x in (1,2,3,4,6)]+[('fractions',str(x),'point') for x in (1,2,3,4,6)]:
            r=await pg.evaluate('''([src,hd,fs])=>{el("harmDigits").value=hd;el("fracStart").value=fs;var Wd=newGrowWorld("ten",numbersFor(src,3600,""),"vanish");while(!Wd.done)stepGrow(Wd);var g=growScore(Wd),mv=0;Wd.tiles.forEach(function(t){if(t.visits>mv)mv=t.visits;});return [Wd.tiles.length,Wd.back,g.score,g.len,g.cut?1:0,mv];}''',[src,hd,fs])
            print(src,hd,fs,'rooms',r[0],'steps back',r[1],'score',r[2],'(at least)' if r[4] else '','walk',r[3],'most visits',r[5])
        await b.close()
asyncio.run(main())
