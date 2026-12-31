// The last night. Every life ends here and the scene is built from what the player did.
const has=(g,w)=>g.includes(w);
const AWAY={ // people you know who have no way down tonight
 pip:s=>['pip','I cannot manage the stairs tonight. I am looking right at you though. Save me the end of something.','warm'],
 ada:s=>['n','Adaeze is on until eleven and there is no bus after nine. She has sent a clementine down with somebody. There is a face drawn on it.'],
 emil:s=>['n','Emil is at the ovens. There is a loaf on your step with a towel around it and a note. "I am there from the waist up" it says.'],
 juno:s=>['n','Juno looks down from behind her curtain. There is not a safe way to do this yet that somebody else is minding. She holds up the dog so that he can wave.'],
 noor:s=>['n','Noor has nobody to sit with him tonight. Her window is open. You can hear him telling her that his brother is outside.'],
 desk:s=>['n','The bubble on your phone says "i can see you from here. i am waving. i do not know if you can tell."'],
 sol:s=>['n','The lamp in the top window goes off and on again. That is on purpose.']
};
const ARRIVE={
 pip:(s,g)=>[['n','A door. Then one stair. Then a long wait and then another stair.'],['pip','Nobody help me. Well. Somebody help me.','smile'],['n','She gets to the bottom and she stands there with her hand on the rail and looks at the street as if somebody had given it back to her.']],
 ada:(s,g)=>[['n','You can hear her before you see her. She has the motor off and she is singing anyway.'],['ada','I brought forty clementines. Do not ask.','laugh']],
 emil:(s,g)=>s.couch==='sold'?[['n','Somebody is walking backwards out of the front door and saying sorry to it.'],['you','Emil. That is my couch.','raise'],['emil','You needed somewhere for them all to sit.','warm'],['n','He sets it down in the street under the lamp. It leans to the left the way it always did. He took it out of your house in four minutes and it has taken twenty-eight days for it to get back.']]
   :[['emil','I have brought the footstools.','small'],['n','He has got all five of them up both arms.'],['emil','And the goose.','smile']],
 juno:(s,g)=>[['n','The dog gets there first. He goes around and puts his nose on every knee as if he is counting.'],['n','Juno has walked out with no earphones in.'],['juno','It is loud out here. When did it get so loud?','smile']],
 noor:(s,g)=>s.fixes.care==='b'?[['n','She walks up at twenty past seven. She is walking so slowly.'],['noor','Am I late?','laugh'],['you','You are really late.','laugh'],['noor','Oh good.','soft']]
   :[['n','"There they are!" shouts an old man from the front step. "All of my brothers!"'],['noor','I am going to let him have that one.','smile'],['n','He goes around the whole table and he kisses every one of you on the forehead.']],
 desk:(s,g)=>[['n','A man you have only ever seen as a blue light is standing by the mailboxes with a bowl in both hands.'],['desk','Hi there. Thanks for reaching out.','small'],['n','He hears himself. He starts to laugh and he has to put the bowl down.']],
 sol:(s,g)=>[['n','Sol has got the radio under one arm.'],['sol','It gets one station. I told you that. Move over.',s.flags.intent==='date'?'warm':'smile'],...(s.flags.intent==='date'?[['n','You move over. She did not need that much room and neither of you mentions it.']]:[])]
};
const ANSWER={pip:'Play it badly on purpose. All the way through.',ada:'Sing with the motor off.',emil:'Sleep at night and see what everybody does with a morning.',juno:'Walk home the short way.',noor:'Be late.',desk:'Nothing. But with somebody.',sol:'Look out of the window until it got dark and then keep looking.'};
const NAMETAG=s=>s.fixes.houses?[['n',s.fixes.houses==='a'?'A man is walking down from the hill with a chair on his shoulder. It takes you a moment. He has no name tag on tonight.':'A man is walking up from the store with a chair on his shoulder. It takes you a moment. He has no name tag on tonight.'],['n','"It is out of my kitchen" he says. He says the word kitchen again. He just wants to say it.']]
  :[['n','The man with the name tag has stopped at the edge of the light with his bag on his back.'],['n','"Is this private?"'],['you','No.','warm'],['n','He sits. Somebody has already put a plate there. He eats with his arm around it for a minute and then he takes his arm away.']];
const MUSIC=(s,g)=>s.flags.piano==='dry'?(has(g,'pip')?[['n','There is something under the awning with a sheet over it. You had not told her.'],['pip','You did not.','raise'],['you','It was only going to get wet.','smile'],['n','She sits down and she does not play for the longest time. Then it is a waltz. When she gets to the end of it nobody wants to be the one who stops so she plays it again.']]
  :[['n','The piano has got its sheet off. No one out here can play. Somebody presses one key.'],['n','From a window up above somebody shouts what the next one is. Then the next one. You go up the whole tune like that and it takes twenty minutes and it is terrible and people cry.']])
  :(has(g,'ada')?[['n','The piano swelled up in the rain and it will not open. Adaeze looks at it.'],['ada','Fine.','raise'],['n','She sings the wedding song. All of it. The street is very good for singing in. Nobody had ever tried.']]
  :[['n','The piano swelled up in the rain and it will not open. So somebody taps a glass with a spoon. Then there are two glasses. It turns out that you can get quite a long way on two glasses.']]);
const HILLPICK={keys:['There is a chair. Bring the keys.','He looks at the chair for a while. You can see him working out what it costs. Then he goes back up for something.'],first:['The houses first. Then the chair.','"That is not how it works" he says. "It is tonight" says somebody behind you. He is writing something down on his hand.'],none:['Say nothing and pass him a plate','He holds it. It has been a long time since anybody gave him something that he had not paid for. He does not know where to put his face.']};
const HILL=s=>[['n','The long quiet car has stopped at the corner. The man from the hill is standing beside it. He has nine bathrooms and he has never been to this street.']];
const HILLEND=s=>s.fixes.houses?'Behind him you can see the hill. Twelve of the forty-one have their lights on.':'Behind him the hill is dark except for one house. Everybody at the table is looking at it now and he can feel them look.';
const MINE={this:['This.','Nobody laughs. It gets quiet in a good way.'],gone:['Go and see who is not here yet.','People look up at the building. You can see them counting windows.'],dishes:['The dishes. I like it when there are too many.','"You can do mine" says everybody.']};

function finale(s,E,nm){
 const g=E.guests(s), e=E.ending(s), known=E.WHO.filter(w=>s.n[w].ch>0&&!has(g,w)); const b=[];
 const say=(...l)=>b.push({say:l});
 say(['n','Ten to seven. You carry a table down to the street because somebody has to go first.'],
   ...(s.couch!=='sold'?(g.length?[['n','Then you go back up for the couch. You get it as far as the landing and it will not turn. Then somebody has got the other end.']]:[['n','Then you go back up for the couch. You get it down four flights by yourself. You say sorry to the wall.']]):[]),
   ['n','You sit down. A sprinkler ticks. It is seven. It is four minutes past.'],['you','Where is everybody?','small']);
 if(e.id==='wall'){
  say(['n','It gets to be eight. You carry the table up again. It is all right. You sat out there and the street saw somebody do it.'],['n','You sit on the floor with your back against the wall. It is nine.'],['knock',''],['n','Knock knock.'],['n','It is not a pipe. It is about six inches from the back of your head.']);
  b.push({pick:'wall',opts:{back:['Knock back. Twice',[['n','You can hear somebody laugh. It turns into the cough.'],['pip','I am Pip!','laugh'],['n','She has to shout it through the plaster.'],['you',`I am ${nm}!`,'laugh']]],
    name:['Say your name to the wall',[['you',`I am ${nm}.`,'soft'],['n','Nothing. Then very close.'],['pip','Pip. I have been trying to think of an excuse to do that for four years.','warm']]],
    hand:['Put your hand flat on the wall',[['n','You leave it there. After a while it seems warmer in one place. You will never be able to prove that.'],['pip','Good night then.','soft'],['n','She says it quite clearly. She must have her face right up to it.']]],
    bed:['Go to bed',[['n','That is allowed. You lie there. You have got your eyes open.'],['n','It is there the next night at nine as well. And the next. She is not in a hurry. She has got the time and she knows where you live.']]]}});
  say(['n','You waited twenty-eight days for the neighbors to knock. One did.']);
  return {beats:b,e,g,known,title:'Six inches'};
 }
 if(e.id==='doorstep'){
  const w=known.includes('pip')?'pip':known[0];
  known.forEach(k=>say(AWAY[k](s)));
  say(['n','You look at the table. You look up at the building.'],['n','Nobody has built the road from them to you. It does not say anywhere that you cannot carry a table.'],['n','You go up. You knock with your elbow because your hands are full.'],[w,'You brought the TABLE.','laugh'],['you','You could not get to the street. So here is the street.','warm'],['n','It does not fit through the door. You have supper on both sides of it.']);
  say(['n','You waited twenty-eight days for somebody to turn up at the door with supper. Somebody did. It was you.']);
  return {beats:b,e,g,known,title:'Supper in a doorway'};
 }
 const order=['noor','desk','ada','juno','sol','pip','emil'].filter(w=>has(g,w));
 order.forEach((w,i)=>{ b.push({arrive:w}); say(...ARRIVE[w](s,g)); });
 if(s.couch==='sold'&&!has(g,'emil')) say(['n','There is a couch by the curb. You would know that lean anywhere. There is a note pinned to it. "It was always leaning toward somebody. E."']);
 if(known.length) known.slice(0,3).forEach(k=>say(AWAY[k](s)));
 b.push({arrive:'tag'}); say(...NAMETAG(s));
 if(s.flags.bags&&has(g,'noor')) say(['n','You are watching Noor tie the handles on a bag for somebody to take home. It is a particular sort of knot.'],['you','That was you.','raise'],['noor','I do not know what you mean.','smile']);
 if(g.length>=2){ const a=order.slice(0,4); say(['n','Somebody tears the bread and somebody reads the question off the back of an envelope.'],['n',Q],...a.map(w=>[w,ANSWER[w],w==='noor'||w==='ada'?'laugh':'soft']),['n','Then they are all looking at you.']); }
 else say(['n','There are two chairs and too much food.'],[g[0],'If I knew that somebody would love me just as much on a day that I got nothing done. That is what I keep thinking about.','soft'],[g[0],ANSWER[g[0]],'smile'],[g[0],'What about you?','warm']);
 b.push({pick:'mine',opts:Object.fromEntries(Object.entries(MINE).map(([k,v])=>[k,[v[0],[['you',v[0],'warm'],['n',v[1]]]]]))});
 say(...MUSIC(s,g));
 say(...HILL(s));
 b.push({pick:'hill',opts:Object.fromEntries(Object.entries(HILLPICK).map(([k,v])=>[k,[v[0],[['n',v[1]]]]]))});
 say(['n',HILLEND(s)]);
 if(has(g,'desk')) say(['n','A bus slows down. "What is this?" the driver calls out.'],['desk','This?','raise'],['desk','This is working as intended.','laugh']);
 else say(['n','Your phone lights up. It is the help bubble. There is no smile on it.'],['chip','hi there. i can see it from up here. this one is working as intended']);
 const last={village:['n','You asked the window where everybody was on the first night. You look down the table. It does not have an end that you can see from here.'],table:['n','You asked the window where everybody was on the first night. They were right here. They were all in there asking the same thing.'],chairs:['n','You asked the window where everybody was on the first night. You found out where one person was. It turns out that one is a completely different number from none.']}[g.length===2&&e.id==='chairs'?'table':e.id];
 say(last);
 return {beats:b,e,g,known,title:{village:'The whole street',table:'The long table',chairs:g.length===1?'Two chairs':'Three chairs'}[e.id]};
}
const AFTER={
 fix:{bench:'The bench has a groove in it now.',bus:'The late bus runs half empty. The half that is on it sings.',hall:'The hall is open on Thursdays. Someone has fixed the clock.',board:'The board has had one hundred and nine invitations. The paid person has said no on somebody\'s behalf eleven times and it stayed no.',care:'There is a waiting list for the two chairs. So now there are six.',breaks:'The line stops for eleven minutes at 3:40. It turns out that nothing happens.',houses:'Mr. Hale has written an angry letter. It was read out loud in the hall and he was invited to supper.',kitchen:'Nobody has ever filled in a form at the evening kitchen.'},
 who:{pip:'Pip knocks at nine. Twice. If you are late then she knocks three times and that means bring the kettle.',ada:'Adaeze works days now. She called you about it before she called anybody.',emil:'Emil has sold the goose. The lady with the knee drove over to buy it back and stayed for lunch.',juno:'Juno changed Rule 4. It says WRONG BOARD. RIGHT IDEA. HERE IS THE LINK.',noor:'Noor was late four times this month.',desk:'Wendell\'s number forty-two is the only answer that nobody has ever marked as unhelpful.',sol:s=>s.flags.intent==='date'?'You and Sol are not in a hurry. Both of you have mentioned it several times. You have started looking at bigger tables.':'Sol fixed the radio so that it gets two stations. You both went right back to the first one.'},
 no:{pip:'There is a cough on the other side of your wall. It has a name.',ada:'There is somebody peeling a clementine at 3:40 in the morning. You never sat down.',emil:'You never learned why the man downstairs has so much furniture.',juno:'You never found out what is playing in the earphones.',noor:'She is asleep in the checkout line right now. There is one melon.',desk:'You never asked the help bubble one more time.',sol:'There is a radio in pieces in the top window and an answer that nobody has asked for.'}
};
const REVIEWS=[[1,'It is not fun. I do not mean it is too tricky. I beat the one with the dragon.'],[1,'My lady is eighty. Nobody had been in for forty days. I thought the game had frozen.'],[2,'Why are there so many empty houses if my guy is asleep behind the store? You can click on them. It is the same landlord.'],[5,'I do not see what everyone is upset about. Mine started with a trust fund. You just have to make good choices.']];
const MYREVIEW=[null,'Whoever set it up this way ought to be ashamed.','There was nothing the matter with my person. It was the map.','You can change the map. Nobody tells you that. It is not in the tutorial.','The neighbors were there the whole time. It took me a month to find the button.','I would play it again just to learn the rest of the names.'];
if(typeof module!=='undefined') module.exports={finale,AFTER};
