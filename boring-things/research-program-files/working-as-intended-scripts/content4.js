// The talk wheel. The same buttons and the same people in both games so the player feels the drop.
const WHEEL={hi:'Say hello',joke:'Tell a joke',real:'Ask something real',friend:'Say you could use a friend'};
const EASYTALK=[
 {who:'juno',at:'The sidewalk',r:{hi:'HI! You are new! I love you already!',joke:'Oh that is SO funny. You are my best friend now.',real:'Nobody has ever asked me that! Move in with me!',friend:'Me too! That is settled then! What time is supper?'}},
 {who:'emil',at:'The bus stop',r:{hi:'Sit down! Sit down! Have half of this!',joke:'HA! I am going to tell everybody that one at your birthday.',real:'My greatest fear is geese. What is yours?',friend:'I have been your friend since about four seconds ago.'}},
 {who:'ada',at:'Your front door',r:{hi:'I made you a pie. We all made you a pie.',joke:'Stop! Stop! I cannot breathe! Marry my cousin!',real:'Love. It is love that it is all about. Pie?',friend:'You have got seven. We voted.'}}
];
const PLACES=[['The store','OPEN 24 HOURS. Forty kinds of cereal and one aisle that smells of oranges.'],['The gym','OPEN 24 HOURS. Nine people in a row are running toward the same wall.'],['The elevator','Eleven floors of looking at the numbers.'],['The checkout','Six machines and one person watching the machines.'],['The bus','Thirty seats and thirty bags on the seat next to them.'],['The sidewalk','Everybody is on the way to somewhere else.']];
const GREY={hi:null,joke:'They will wonder what is wrong with you',real:'They will wonder what you want',friend:'They will tell somebody about this later'};
const COLD={
 hi:['"No thank you."','"I am good."','"Do I know you?"','"I have a boyfriend" says a man who is choosing a cucumber.','He points at his earphones. There is a small smile. He walks away backwards.','"Sorry I do not carry cash."','"Yep."','He looks behind him to see who you are talking to.','"I am just here for milk." You are standing in front of the milk.','"Are you filming this?"'],
 joke:['"Okay."','"Is that a joke?" It was. "Oh."','"Ha" says somebody without any of his face.','"My ride is here." It is an elevator.','He gives you a thumbs up from behind the bananas and the thumb goes away with him.','"I do not get it." You explain it. It takes a while. Now there are two of you who wish that you had not.','"You have too much time on your hands."','"Read the room" he says. It is a parking lot.'],
 real:['"Wow. Okay. That is a lot for a Tuesday."','"I do not really do that" he says. You ask him do what. He waves his hand at all of it.','"You should talk to somebody about that." You were. Just now.','"Are you with a church?"','"Are you selling something?"','"It is not that deep."','"Everyone is fine. You are overcomplicating it." He has been holding the same yogurt for four minutes.','"Dude. F*** off. I am doing legs."','A minus sign floats up off the top of his head. REPUTATION: INTENSE.'],
 friend:['"That is so brave of you to say" he says. He is already in another aisle.','"Aw." There is a tilt of the head. That is the entire thing.','"Have you tried an app?"','"You just have to love yourself first."','"I have got enough friends." He says it nicely. He is counting them.','"F*** off mate." That is at least a full sentence.','"Okay so I am going to go and stand over there now."','He laughs because he thinks that it is a bit. You wait. He stops laughing. He pays and goes.','"Good luck with that!" says somebody and he truly means it and he is gone.']
};
// lines are written with he. a stranger drawn as a woman gets she
const she=t=>t.replace(/\bHe\b/g,'She').replace(/\bhe\b/g,'she').replace(/\bhis\b/g,'her').replace(/\bhim\b/g,'her').replace(/\bman\b/g,'woman');
const WARM={
 hi:['"Hey." He takes one earphone out. He looks surprised at his own hand.','"Oh. Hi. Did you see that they put a bench in?"','"You are from the building. With the kettle. I have seen you at the thing."'],
 joke:['He laughs. It is the wrong kind of laugh. It is a snort. He is so embarrassed and you are both so happy.','"That is terrible" says the man with the bananas. "Tell me another one."','"My dad used to tell that one" he says. He does not walk off.'],
 real:['He puts the yogurt down. "Nobody has asked me that since my brother" he says.','"Can I think about it?" he says. "I am serious. I am here on Thursday."','"Huh" he says. Then he leans on the cart like a person who is going to be there for a minute.'],
 friend:['"Same" says the man behind you. He says it so quietly that you have to turn around.','"Yeah" he says. "I have been going to that hall. It is a bit strange. You should go."','"What are you doing on Thursday?" You look behind you. He means you.']
};
// people you sort of know. each one goes three rounds and then remembers dinner
const TELL=[
 {who:'Your cousin',at:'On the phone',l:[['You just have not met the right people yet!',0],['But have you put yourself out there?',1],['It happens when you stop looking!',2]],exit:'Okay well I have to go and see what to thaw!'},
 {who:'A man from work',at:'By the printer',l:[['Must be nice. All that free time.',3],['You should hit the gym. It is open all night.',4],['Everyone is lonely. You just get on with it.',5]],exit:'Anyway. Living the dream.'},
 {who:'The person cutting your hair',at:'In the mirror',l:[['Good for you! I could never be alone.',6],['You have to love yourself first.',7],['Have you thought about getting a dog?',8]],exit:'And we are all done! That is forty-two dollars.'},
 {who:'Somebody you went to school with',at:'In the comments',l:[['this but for real lol',3],['it is not that deep',5],['have u tried journaling',4]],exit:'SEEN 11:42'},
 {who:'Your aunt',at:'On the phone',l:[['There are people who have it so much worse.',5],['You were always so sensitive.',7],['When I was your age I had a mortgage.',3]],exit:'Listen I have got something in the oven!'},
 {who:'A person at a barbecue',at:'By the gate',l:[['Oh buddy.',0],['You are a catch! You will find somebody!',2],['Maybe you are giving off a vibe.',1]],exit:'I am just going to grab some ice.'}
];
const PUSH=['I tried that.','I tried that as well.','I am asking if you want to stay and talk for a minute.'];
const BINGO=['You have not met the right people yet','Put yourself out there','It happens when you stop looking','Must be nice to have the time','Go to the gym','Everybody is lonely','I could never be alone','Love yourself first','Get a dog'];
if(typeof module!=='undefined') module.exports={COLD,WARM,TELL,BINGO,PLACES};
