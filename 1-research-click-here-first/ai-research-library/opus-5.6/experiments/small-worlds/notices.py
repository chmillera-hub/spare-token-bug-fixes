"""Paperwork as a sieve. A person who qualifies has to get through a number of steps each time. Each step goes
right with some chance. How many are left after two years when everything has to be done over every six months?"""
def left(p,steps,times): return p**(steps*times)
if __name__=='__main__':
    for p in (.99,.97,.95,.9):
        print('each step goes right',int(p*100),'times in 100:',' one round of 6 steps',round(100*left(p,6,1)),'%; four rounds',round(100*left(p,6,4)),'%; four rounds of 2 steps',round(100*left(p,2,4)),'%; once in two years with 2 steps',round(100*left(p,2,1)),'%')
