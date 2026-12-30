"""A week of free hours and what it takes to know somebody. Being known by one person takes a lot of hours to
begin with and then some every week to keep. How many deep bonds fit in the free hours that a job leaves?"""
def deep(free,start=200,keep=3,weeks=52):
    # hours to build one bond in a year and keep it after
    year=free*weeks; k=0
    while (k+1)*(start+keep*weeks/2)<=year: k+=1
    return k
if __name__=='__main__':
    for work,commute,care in ((40,5,10),(50,7,10),(60,8,15),(68,9,20),(24,2,10)):
        awake=112; chores=21; body=14
        free=awake-work-commute-care-chores-body
        print('paid work',work,'commute',commute,'care',care,'-> free hours a week',free,'; if a fifth of them can be spent on somebody new',round(free*.2,1),'hours ->',deep(free*.2),'new deep bonds a year; if half',deep(free*.5))
