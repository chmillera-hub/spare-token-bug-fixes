"""Generate and compile an instrumented copy of the original program. No network I/O."""
from pathlib import Path
import hashlib, subprocess, sys
here=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else here/'../../../opus-5.6/experiments/nineteen-rules/creatures.c'
data=src.read_bytes().replace(b'\r\n',b'\n')
if hashlib.sha256(data).hexdigest()!='f771e525ef57f049a3e04220c3a0ccd940b1a149994126ee886f994d03d987bf':
    raise SystemExit('Expected the original creatures.c. See README for the pinned version.')
s=data.decode().split('static int cmp(')[0]
def patch(before,after):
    global s
    assert s.count(before)==1,before
    s=s.replace(before,after)
patch('static double run(World w,unsigned rules,', '#include "care.h"\nstatic double run(World w,unsigned default_rules,')
patch('int hands=0;', 'if (t%40==20 && disputes) encounter(a,G,t);\n    int hands=0;')
patch('if(!c->alive)continue;', '''if(!c->alive)continue;
      unsigned rules=default_rules;
      if(i<G && kind[i]!=4) rules &= ~(1u<<BORED);''')
patch('if(lawless>=2)act=', '''if (kind[i]<4 && (kind[i]&1) && c->same>=3 && c->E>=10 &&
            c->H>=6 && c->F<=5 && track[i].lessons<6) act=6;
      if(lawless>=2)act=''')
patch('if(act==1){c->F=', '''if(act==6){
          track[i].lessons++;
          c->same=0; c->F=fmin(10,c->F+1); cost=tuition;
      }
      else if(act==1){c->F=''')
patch('if(c->E<=0||c->H<=0)', '''track[i].hungry+=(c->E<4);
      track[i].hurt+=(c->H<4);
      track[i].ticks++;
      if(c->E<=0||c->H<=0)''')
patch('double m=0,sv=0;', 'memcpy(endstate,a,sizeof a); double m=0,sv=0;')
(here/'life.generated.c').write_text(s)
subprocess.run(['gcc','-O3','-ffp-contract=off','-std=c11','-Wall','care.c','-lm','-o','care'],cwd=here,check=True)
