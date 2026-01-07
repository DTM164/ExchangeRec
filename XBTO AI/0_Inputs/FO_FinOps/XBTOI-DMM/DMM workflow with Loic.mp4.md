The video discusses the workflow for the DMM (Digital Market Making) business, which involves a loan, warrants, and algorithms for market making and trading. The DMM workflow has three main components:  
Market Making Algo: This algorithm is for market making for the exchanges. The goal of DMM is to do market making.  
Trading Algo: This algorithm trades to generate money. The trading algorithm should compensate for any loss if the warrant goes to zero.  
Warrant: A warrant is issued after the T-wap is defined, with four different volatility levels: 100%, 120%, 140%, and 160% of the T-wap (Time-Weighted Average Price). If the warrant is "in the money," it provides free money that can be used to pay back the loan. If the warrant is not in the money, it equals zero. The trading algorithm runs to offset any potential loss from the warrant going to zero.  
The process begins with receiving a loan. The loan is in tokens and provides the liquidity for the three activities. The loan term is often three months.

XTS is the engine where the algorithms run. The portal serves as the front end or interface for reading everything from XTS, and it can also accommodate manual entries. The speaker mentions that they have four running strategies and more in the pipeline.

A major challenge is the lack of sub-accounts, which leads to commingling of funds if multiple strategies use the same exchange (like Binance). The speaker suggests using Fireblocks with different "vaults" for each strategy to keep funds separated.

The video outlines four potential scenarios for the outcome of a deal:  
Scenario 1: Warrant goes to zero, but money is made with trading.  
Scenario 2: Warrant makes a lot of money, but trading does not.  
Scenario 3 (Win-Win): Both trading and the warrant make a lot of money.  
Scenario 4 (Worst Case): Warrant is out of the money and money is lost in trading.  
At the end of the loan term, the goal is to take out the profit and bring it back to operational funds. To determine profit, the calculation is inventory minus the loan, plus any money from the warrant if it is in the money.

The speaker recommends that the other person speak with Doug, Greg, and others to understand their roles and the flow. Doug, who is knowledgeable in options, can provide a crash course on the flow from his point of view.

0:00  
Zoom. Okay. So, incline loan recept with X  
0:08  
months term. Yes. So, you have a loan that is received.  
0:14  
TW conversion USDT. Yes. Execut by 50,000 T. Yes. Sell 50% on position.  
0:21  
Yes. T web daily occurs T 15 token priceion price.  
0:28  
Correct. Okay. So what's happening here?  
0:36  
Um you know on the red box Mhm.  
0:40  
after the 15 so when the T-wap you know is uh is is kind of like defined  
0:47  
a warrant is issue um and not only one but actually four  
0:54  
warrants and with different volatility. So you  
0:58  
will have one at 120% 140  
1:03  
uh and 160 and 180\. So it's is to create basically um um  
1:11  
liquidity, right?  
1:13  
Mhm. Um  
1:16  
so you said uh one at 20%, 40 80 uh 140 and 180\. Uh I can show you the let  
1:25  
me check on the contract. contract here.  
1:36  
Okay, I think this is one. Okay,  
1:45  
this piece. Okay, piece is a bit particular, but I think we have the  
1:50  
percentage. Oh yeah, they use a view up. It's It's  
2:04  
same. Okay, it's not a good one. Uh, we could use this one.  
2:14  
And XTS does all of this, right? So, okay, same. I'm not an expert on the  
2:22  
on the infrastructure but XTS is basically what is uh kind of  
2:29  
created the the the algorithm on on where you enter basically the the  
2:36  
thing and then you have the portal and the portal is where we see the  
2:43  
the you know it's kind of the the interface where we read everything  
2:49  
from XTS, but it could be also manual entries.  
2:54  
Um, okay.  
2:57  
So, XTS is kind of the engine where the alos run.  
3:04  
Um, on the portal is basically where you have everything uh you can see it and  
3:09  
you can the front end. Um taking the stuff.  
3:19  
Okay. Actually, Greg should give you also  
3:29  
access to the portal, I think. Um yeah,  
3:34  
let's ask him. Uh yeah, if it's if it's read only  
3:37  
access, that's uh fantastic. I could uh it's only the access that I have. Um  
3:42  
yeah. Okay. Okay. So, it's here. So, you see 1  
3:45  
20% of the five days, 140, 160,  
3:51  
and this should be 180\. There's only three. Oh, 100%. Okay. So, you have 100%  
3:57  
of the TWAP, 120%, 140, and 160\. So, like that you have you  
4:03  
have basically four levels, you know, with different with four different  
4:06  
strike price. So, you have more chance to be in the  
4:10  
money at the end of the also at the end of the the term of the loan.  
4:17  
Okay. So in the algo I'm going to do leg two, leg three, leg four including  
4:24  
fee warrant in the money execut and let's get some more information from  
4:36  
from the guys but the algo actually so you have you have different algorithm  
4:41  
but the algorithm are doing trading. So it's two different part right you  
4:47  
have the round that that is um that is given to the options and then  
4:52  
and then the second part of it which is kind of parallel of it it's the alos the  
5:00  
is kind of acting as a as a edge if you want of your position  
5:06  
the alos are doing the trading so you have one algo that is doing the trading  
5:10  
because the goal of DMM of course is to do market making for the exchanges is so  
5:16  
we have a mandate if you want to do market making. So you have an algo that  
5:21  
will have basically a balance and basically that will that will satisfy  
5:24  
the KPI to do the market making with agreed exchanges.  
5:30  
So this is an important part because this part of the business you know could  
5:35  
make loss right because you you need to basically create market  
5:40  
and then you have other algos that actually  
5:43  
um play with your position with the loan you have received and with the warrant  
5:50  
and and they will trade basically to but in this time to basically generate  
5:55  
money. So they will sell the position buy sell by sell depending of basically  
5:59  
your your different positions. So it's important to to see the three  
6:06  
you know it's three components to to make it very simple. First one market  
6:11  
making algo market making second one trading to make money. Um on the on on  
6:19  
on the third one is a warrant. Mhm.  
6:23  
That is given to us. Okay.  
6:28  
Is it clear? Yes.  
6:32  
Um okay. So I would probably have to change my flow to break out into three  
6:41  
sections. Yeah. one for ALGO, one for warrant and loan, and one for trading.  
6:47  
For the warrant and loan, that is going to take 15 days, right? Because the ALGO  
6:53  
needs to work first for 15 days, and then you could um produce a strike  
6:58  
price. Correct.  
7:00  
For the warrant and loan. Yeah. So, it's uh the pro  
7:05  
Yeah. So, the process is very linear, right? It's like  
7:10  
Yeah. Uh yeah. Okay. when you so you receive  
7:13  
your loan. So you see and it's it's a kind of the beauty of the of this  
7:17  
business. It's it's you don't need to have prop capital prop fund.  
7:24  
So it's a proper trading because you of course you put a risk because you take a  
7:28  
loan. So you have liability in your business  
7:31  
but you don't put working capital into the strategy.  
7:36  
So the loan is basically giving you the liquidity and the loan is coming from  
7:40  
them in in token and with this loan you have the three activities we  
7:47  
mentioned we have the the first which the market  
7:52  
making. So you will use the liquidity that the loan is giving you to do the  
7:56  
market making activity. you will lose the liquidity of this loan to do the  
8:01  
trading and to make money between your position and the on on your liability  
8:07  
that you have. And then the third one is a warrant that if you in the money it  
8:14  
allow you basically to give you free money to pay the loan to pay back the  
8:18  
loan. It's like it's like if you have discount on the loan  
8:23  
if you're in the money. Yeah. So it's kind of like we're doing  
8:26  
well, you have the warrant. Um,  
8:30  
right. So if the warrant does is not in the money,  
8:36  
what happens? The risk it just equal zero because the warrant  
8:43  
is like so imagine. So let's take a the typical  
8:46  
deal is like three months loans. So if you're not in the money,  
8:52  
you know, it's an option. So an option uh uh temporarily  
8:56  
um the option will be equal zero right. So if if you if you don't have a change  
9:02  
of rates your option that was priced at 100  
9:08  
month two will be worth 50 month three will be worth zero.  
9:15  
You know the value of your option is basically decreasing with times.  
9:21  
Um but then if you're in the money you can strike. So it has value.  
9:26  
So so you have to you know you need to to understand the two components of the  
9:30  
of the option. If you're not in the money equal to zero if you're in the  
9:34  
money you have values and you can strike it.  
9:39  
Um if you don't have you know if I if the  
9:45  
if the warrant is going to zero normally if the algo has done the job the trading  
9:50  
algorithm that that make us money you should compensate the loss of the of the  
9:56  
round in trading gain. You see, so you have one that could  
10:03  
basically lose money and go to zero, but you don't really lose money because it's  
10:07  
given to you. But the other one, the percentage of of money loss should be  
10:12  
compensated by the algorithm that that turn on that make more money.  
10:20  
Is it clear or a bit? Yeah. So, it's technically a win-win  
10:25  
situation. It sounds like um if if you manage it well.  
10:31  
Yeah. Yeah. Yeah. If it works. Yeah. So if it's not in the money, it goes to  
10:35  
zero. But the trading, you should offset that zero by gaining profits on the  
10:41  
trading. Um if it's in the money, you know, your profits would probably be  
10:47  
bigger. Uh if if I'm not correct, if I'm correct. Correct. Um yeah,  
10:54  
you could be in two situations. You can be two different situation actually. You  
10:58  
can be in a situation where the warrant is going to zero. Fine. You make money  
11:04  
with with the trading. You could be in a second situation where your warrant is  
11:10  
making a lot of money. Your trading is not.  
11:14  
Um and you could be in a third situation.  
11:18  
Exactly. And you could be in third situation where um your trading is  
11:22  
making a lot of money and your warrant is making a lot of money. Win-win.  
11:29  
This is possible too. Okay.  
11:41  
Um Oh, interesting. So that's a third scenario where both is  
11:49  
win-win or makes money. Trading makes money.  
11:53  
Correct. Okay. So, gotcha. So, there's three  
11:57  
outcomes, right? Yeah. Yeah. Okay. But you could have an  
12:01  
outcome also, I guess, if it's it's badly managed, very badly managed where  
12:05  
we lose money. So, the warrant is out of the money and  
12:08  
you lose money in the in the trading. Um,  
12:12  
I see. I don't know, maybe you you input a a wrong value or you didn't. I don't  
12:17  
know. I don't know what scenario this happens, but I guess I guess this could  
12:23  
happen. Yeah. Yeah. Worst case scenario. Okay.  
12:28  
The thing is like you you're always um liable to give back money, right?  
12:34  
Because you have a loan at the end of the day.  
12:37  
So, yeah. So, you know, you could make a lot  
12:40  
of I don't know scenario just thinking out loudly. Um, imagine you you receive  
12:46  
1,000 uh is BTC. That's descript BTC and then you're  
12:53  
trading a lot and and you sell a lot of USDT and you make a lot of money. you're  
12:58  
very much up and then one day the the BTC is take is is going to to a million  
13:06  
you know $100,000. Yeah.  
13:11  
then your I don't know you so out that your position will be lost  
13:17  
on and potentially maybe your warrant will not uh cover you enough to  
13:22  
basically uh you know um uh coupon set the loss that you have  
13:31  
very extreme scenario. Yes. Um this is similar to uh  
13:40  
um I think what I did in the past um where uh we have nav files uh I don't  
13:49  
know if you're familiar with nav uh net asset value  
13:54  
um yeah yeah what  
13:56  
yeah so we receive nav files where portfolio managers they will submit you  
14:03  
know in fine. They will submit subscription redemption for those funds  
14:10  
and um a lot of these portfolio managers are um managing pension plans.  
14:17  
Okay, which is uh you know a lot of employees  
14:21  
they don't retire until you know whatever age. So you have a lot of their  
14:27  
money to play with. Um so these portfolio managers  
14:31  
gives the net asset value to um I used to work at \[ \_\_ \] Melon so uh we called  
14:36  
this uh yeah so uh they give us uh the nav files  
14:42  
um but before that we set parameters on um the range of the trade so let's say  
14:50  
you have a target of 100% if the trade goes out of the bounds 5% um you set a  
14:59  
parameter or a range of uh you know 95 and 105\. So if the nav value it changes  
15:07  
every day if that nav value uh exceeds 105 uh the system will know to execute a  
15:15  
trade. Yeah.  
15:16  
If it goes below 95 uh to 94% you execute a trade to bring it back in the  
15:23  
parameter. Um  
15:26  
yeah so um it's similar to I think what the DMM flow is just with the fund  
15:34  
exchange um y  
15:36  
and another thing is that there's some uh clients out there they also have  
15:42  
waitings so what we did was um let's say in this portfolio they want 20% to have  
15:50  
a certain range and then they want maybe 30% % to have another uh another portion  
15:57  
of the like the nav is split up into 20% here, 30% here, and uh in the end, of  
16:04  
course, you're supposed to make 100 uh with your percentage of the nav. Um and  
16:09  
you're able to execute it when you load this this file into the system. um it  
16:16  
helps you allocate all of that stuff and then it spits out a value whether um you  
16:22  
send it to the traders to cover or not at the end. Um so the traders trading on  
16:28  
behalf of the firm knows how much they need to do. Um but what we did was we  
16:33  
did it in every hour. Um so uh with FX uh you cannot make uh there's rules  
16:43  
where uh the bid and ask price you cannot go past a certain range because  
16:49  
then it's outrageous. Um so uh what we had was that every hour we  
16:55  
had um uh the WM Reuters um reference rate  
17:01  
that we are generating reports for. Um, so we take the Reuters reference rate to  
17:07  
put onto the report so the client knows that they are getting a fair price um on  
17:14  
um on the client reports. You're able to see um what your trades were priced at  
17:19  
at the end of the day. Um and uh operationally we submit those trades to  
17:25  
the trader 15 minutes before every hour because every hour you are able to track  
17:32  
and go back in time in history historical rates to  
17:36  
right to see that oh 1:00 this was the rate 2:00 this was the rate and then  
17:41  
when the clients check the report they know oh well you know these rates are  
17:46  
you know reasonable um and um my trades are being executed  
17:52  
um at you know at the proper time frame uh at the proper time frame and also the  
17:58  
value date is uh hedging to um you know every month. So every month they roll  
18:05  
over like a pension um you know it expires and then you roll over your new  
18:10  
position um for the next month uh for value you know end of the month or  
18:15  
something but it's I feel like there's some  
18:21  
similarities. Yeah, I understand the point. Yeah.  
18:24  
Yeah. Yeah. Yeah. Yeah. It's true. Yeah. Yeah. I I can see it. Yeah.  
18:29  
Yeah. So, but a lot of it is um done in the platform. Um and it seems that DMM  
18:38  
process does not have a platform yet. These calculations  
18:42  
um they're done by uh  
18:47  
you know um XTS.  
18:51  
No, so the algo are already already done. So you have the algo. The only  
18:57  
thing you need to do to launch the algo is to put the parameter of the price on  
19:02  
your limits and then it goes, you know, buy sell by sell different  
19:08  
position and you run automatically. So it's a  
19:13  
it's not someone trading manually. No, no, it's not. It's a lot of trades.  
19:19  
It's a lot of iteration. Right. Um,  
19:22  
right. Right. Some of some of this I'll go if you  
19:24  
want. they are used for the by the quan guy  
19:28  
um on on on the guy on December I think he did five billions  
19:35  
of of of trade you know of volume so it's quite um  
19:41  
you know they can support some flow let's let's put it this way  
19:45  
yeah yeah um  
19:46  
right uh I would assume if you're going to be a market maker  
19:50  
you have to have a lot of trades you need to but but The interesting  
19:55  
thing is of this business also um  
20:00  
is that when you launch your algo, you have nothing to do in a way. But you  
20:05  
of course you need to orientate it. You need to understand you you might need to  
20:08  
recalibrate you know one with the other but at the end of the day if you did  
20:12  
your work correctly you shouldn't touch it too much.  
20:17  
Um Mhm. the important point. So, you know,  
20:23  
we said that the loan is three months and it's something I'm working on  
20:26  
actually currently with with the other guy finance.  
20:31  
We need to take the money out of the strategy.  
20:35  
Um, oh why we'll have a discussion uh  
20:40  
actually uh Monday on that on Tuesday on potentially.  
20:44  
So my the goal is to take money that you're making at the end of the three  
20:49  
months. If we could do it before, good. But it's difficult. But at the end of  
20:54  
the three months, your loan is finished. We want to take money and bring it back  
20:59  
to operational fund, right? Take the profit.  
21:04  
Um and this movement uh imply um  
21:11  
you know um  
21:14  
okay because you you have you have also different different things. Let's go  
21:19  
back a step back. Sorry. So when your three months loan is finished you can  
21:24  
extend it and and reduce another one and you can do another one that is bigger.  
21:30  
So a bigger loan bigger liability. So the guy might send you more more token  
21:35  
and you will do more market making or they could also reduce the notional and  
21:40  
so you will need to send back some token.  
21:44  
So when you do this activity or the guy can say after the three months you know  
21:49  
what uh it was good but we don't want to continue with you or we want to think a  
21:54  
bit more and maybe relaunch in in 3 months. So your activity is stopped. So  
21:59  
this this case is very easy because your activity is stopped, you repay your  
22:02  
loan, you take the profit and so we transfer the coin into into another  
22:10  
wallet um a wallet that will be basically a  
22:13  
treasury wallet. All of that is not in place just for  
22:18  
information. I see. Um but in the other case when you  
22:24  
extend it you need to be able to track your position and to say okay you know  
22:28  
what I'm confident enough that I can take this surplus and I will reset my  
22:33  
alos I will reset my parameters and so you need to follow process to do  
22:39  
this and I will take the money out the profit I made during the first three  
22:44  
months. The problem is like you have some  
22:48  
consideration that need to be taken and we need to think about it but the flow  
22:52  
and it's important to know that basically currently  
22:56  
so we have only I think we have four uh we have four strategies that are running  
23:02  
but I think we have five in the pipeline or six in the pipeline that could become  
23:05  
live pretty soon. The problem is that we don't have sub  
23:10  
accounts. So our issue is that we will commingle  
23:15  
funds because it's always you know piss for example the native token with USDT.  
23:21  
The problem is if if you have two uh two strategy  
23:27  
that use the same Binance for example and then you have both USDT in in the  
23:32  
Binance account and it's coming gold you have an issue right because you don't  
23:36  
know what is what in a way but you know but  
23:41  
you need to to very much understand and there's a risk of of of coming being a  
23:45  
fund um so it's important  
23:51  
So it's uh so I'm going a bit everywhere here but uh it's important that every  
23:56  
strategies okay are separated  
24:01  
you know in term of of of uh accounts where they sit. So we need to have sub  
24:06  
accounts and we need to be able to and it's going back to the tri to the  
24:13  
booking point maybe for step two to be able to say this deposit for was for  
24:17  
this one this was for this one this was one extra xar xar  
24:23  
um because okay so so when you when you start a strategy  
24:29  
um you will send your token into binance or  
24:33  
to crypto.com or into the different exchange you will work with right  
24:38  
and you will trade with them. Um currently this transactions you know  
24:46  
we are all on different exchanges so you don't have coming uh currently and you  
24:51  
know it's quite small so we can track uh kind of what is in every every  
24:56  
transactions on the alos they have their set parameters so you don't have very  
25:00  
much issue because they already have their parameters that are in so they  
25:04  
don't look at the inventory and the money on the exchange alos it's  
25:08  
separated on purpose do not have the mistake of taking funds from a strategy  
25:13  
to another one. But when we grow, it's very important  
25:17  
that everything is like in each each in each in each uh its compartment. So if  
25:23  
you have two strategies that work into uh Binance, I want my USDT to have a sub  
25:31  
you I want my Binance account to have two sub accounts, you know, strategy  
25:36  
one, strategy two, Mhm.  
25:38  
etc., etc. So, so, so you will have um you have different pools at the end of  
25:44  
the day. Okay. And your alos will will basically work with these different  
25:50  
pools. Is it uh clear? I'm going a bit  
25:54  
everywhere here. I'm a bit consious on that.  
25:56  
Uh yes. Um  
25:58  
yeah. So if everything right now it's not a problem uh because every fund is  
26:05  
going to a different exchange but when you have uh multiple funds going to the  
26:12  
same exchange you have to figure out a way to separate  
26:17  
those two Binance exchange um correct accounts.  
26:23  
Correct. on on the can I open this uh  
26:38  
told you this uh this blue uh migration \[ \_\_ \] I can't even open the file  
26:59  
Is it possible to build a internal parameter for sub accounts? So if I at  
27:08  
Binance everything is comingled at least you know uh on your end which portion  
27:16  
of the sub accounts uh is belongs to who like it needs to you  
27:24  
need to build like some sort of yeah before you go to Binance before the  
27:28  
trade gets submitted to Binance maybe like a some something in the middle that  
27:33  
tells you um what how much is going where  
27:39  
like a audit screen. Exactly. Yeah. Exactly. Okay.  
27:43  
And even even more is basically you know if you have a ledger sorted right  
27:48  
because you will record everything. Um  
27:53  
so you know you could create pool and then I can tell you on my binance  
27:57  
account uh strategy one I know I have 1,000. So even if it's coming gold, you  
28:04  
you don't care because you know you know with your ledger what is in which each  
28:08  
which each pool but you know ledger are not as easy to  
28:13  
do. You will need to create the screens you need to create the entry. Um there's  
28:18  
quite a lot you know of of things that that need to happen before to have the  
28:22  
this type. So what I was thinking you know and it's not Fireblocks  
28:26  
workplace it's more vault um  
28:32  
so you know you have one workspace that is basically a DMM workspace with  
28:38  
different vault uh strategy one vault strategy 2 vault with a different coin  
28:43  
so you will have here for example if it's piss piss USDT and then strategy 2  
28:49  
will be you see my screen Mhm.  
28:53  
And then here and then two would be USDT, right?  
28:59  
And then what you could do very easy, you create sub accounts on  
29:04  
your different exchanges. So Binance you will have a sub account um uh P you have  
29:11  
a sub account, Crypto.com you have a sub account, etc., etc. So like that you  
29:17  
know in my example strategy two and strategy one is not coming gold it's two  
29:22  
different one and then if if if you have different  
29:26  
stuff the thing is like it's easy because with the address that you have  
29:29  
in fire blocks you can reconcile them I know exactly what is coming from because  
29:34  
I know that my strategy one will always go to the sub account of Binance and  
29:39  
will always go to the sub account of you know it's it's kind of the very yeah  
29:48  
the the issue I think we have and I don't know the list yet is that not  
29:53  
every exchanges can do sub accounts  
30:00  
and it's where your solution needs to happen  
30:10  
gotcha it's a very interesting Because you know  
30:16  
it's like the algorithm are very advanced, the business is very fought  
30:21  
but the processes have not been set up right. So from one day to another one  
30:29  
you decide to jump on an opportunity without having the infrastructure to  
30:33  
follow it. Um and because we want to scale um  
30:41  
so we can record already. Did Glad show you a bit what was in the portal? What  
30:46  
what is he capturing? Yeah, he he showed it pretty quickly. Um  
30:53  
so yeah, it looks like a Excel spreadsheet a little bit. Um  
30:57  
yeah, kind of. Yeah. Yeah, it's true. True. But yeah, so I was thinking that  
31:04  
your strat so the strategies is there a reason why the strategies have an  
31:10  
account as opposed to the uh the counterparty having an  
31:17  
account. What do you mean the counterparty?  
31:24  
Um so let's say for example um  
31:33  
let's say uh you are client uh counterparty one um you have account you  
31:39  
know 1 2 3 4 uh your sub account uh is is one  
31:49  
and the strategy you are applying is going to be  
31:53  
oh yes strategy one. No no no no yeah yeah. So the strategy  
31:58  
here sorry here strategy is a counter party.  
32:01  
Yeah. Okay. Like when when I call strategy you  
32:06  
know for example we have so DMM is DMM deal if you want DMM  
32:12  
DMM piece DMM atlas. So it's each each deal. So um so it's a counterparty  
32:25  
right so let's let's let's do the flow so you  
32:29  
you receive the loan right you so you sign your contract with u I will call  
32:35  
give a stupid name alpha so alpha so alpha company alpha token wants to  
32:42  
basically you to do market making uh of their token called alpha  
32:48  
You're like, "Okay, fine." They will set up some KPIs and tell you, "Okay,  
32:52  
um, you will need to do market making in Binance." Um, and uh, and that's it.  
33:00  
You're like, "Okay, no problem." So, what you do here in my little workspace,  
33:06  
strategy one will be alpha. Okay. So it will be alpha one holding  
33:11  
and in this box I will transfer some alpha and I will  
33:17  
exchange into USDT. So I will have a position here of alpha on USDT. Then  
33:23  
what I will do I will transfer some of my alpha  
33:28  
uh on USDT into Binance and some of alpha USDT into get.io you and I might  
33:34  
keep some here, you know.  
33:39  
And then from this you you have an algorithm that will run from Binance.  
33:46  
You have an algorithm that will run from the address of get.io and that will  
33:50  
trade trade trade trade trade trade trade trade. Okay.  
33:55  
Mhm. Mhm. And then the the excess money then at  
33:59  
the end of the cycle you can withdraw your money or you can during the cycle  
34:03  
say okay this algorithm doesn't working so well I will stop it I will send more  
34:07  
money in get.io redo an algorithm and then you relaunch  
34:11  
another algorithm that will run from this  
34:15  
and that will do the trading. Um and then the movement of money if you  
34:21  
have a accident you can transfer the the money from strategy from the Binance  
34:26  
account to your Fireblocks account. Mhm.  
34:34  
Is it clear? Okay. Yeah.  
34:38  
Um, not so much. Yeah, don't hesitate.  
34:43  
Yeah, let Mhm.  
34:48  
Um, okay. Cuz I think I think it's what you call  
34:51  
counterparty. Counter party will be the alpha company, right?  
34:54  
Is it what you call counterparty? Yeah.  
34:58  
Um, so how many counterparties do you have? Just one?  
35:04  
No. So currently I can't show you. So it's the revenue but I can show you  
35:08  
actually no problem with that. So currently we have three  
35:12  
and we have the fourth one and fifth one that should come in  
35:17  
and you see um PL but we have ERN and you see in ERN you will have a value  
35:25  
of you don't see it here but you have value of USDT and ERN  
35:30  
then Atlas and police actually two token but it's one strategy  
35:35  
you'll have atlas you'll have USDT you'll have police on USDT So you will  
35:40  
have actually three token in this strategy at last police USD  
35:45  
and then you have PI which is the last one and you will have here P and USDT.  
35:55  
Gotcha. Um, so as your counterparty grows,  
36:02  
uh, I think it's going to be difficult if you only have  
36:09  
accounts on strategy.  
36:15  
Um, what do you mean? You're  
36:18  
I guess uh, but then but then it would be so here.  
36:24  
Okay, let let me rename it. I would put ERN  
36:30  
holdings. Then I will have  
36:36  
P DM holdings on the ER.  
36:41  
Okay. Will be  
36:46  
um ERN on USDT.  
36:51  
Then P or dings will be P  
36:59  
and you will store USDT and then you will see here  
37:08  
on this one you will then have USDTN USDTN.  
37:20  
Sorry I I confused you with the name strategy.  
37:26  
Yeah. Okay. So this is this is this is sub account.  
37:33  
So sub account for  
37:38  
DMM in Binance.  
37:48  
This is sub account two  
37:56  
and then you have the same here. Okay, gotcha.  
38:04  
Can ERN ever do um maybe  
38:11  
20% of their holdings in strategy 2 or they have to do in strategy one?  
38:20  
No. Uh sorry, forget the the term strategy.  
38:27  
Strategy was used to to call and DMM. Okay.  
38:35  
a a call strategy basically a deal. Sorry, it's very confusing and it's a  
38:44  
okay. Um so ERN holdings uh is that let's say a h 100,000 euro comes in um  
38:54  
can they do 50,000 euro in strategy one and 50,000 euro in strategy 2?  
39:02  
What what what do you call strategy? Uh I guess uh algo um  
39:10  
oh yeah the so the alos so I think you have three types of algo you have one  
39:17  
that do the market making so they they shoot all of that  
39:21  
oh okay you have one that will do  
39:24  
you understand so when you do the deal okay let's let's okay this is very good  
39:30  
actually you receive your loan here right so here.  
39:40  
Okay. I can't draw on this thing. Uh  
39:47  
whatever. Um okay,  
39:54  
this is my loan in.  
40:03  
Okay. So my loan is on here, right?  
40:09  
Then what I will do is I will exchange some year into USDT.  
40:14  
Okay, it's to to to basically um al my portion  
40:20  
and basically edge myself also of movement and also allow give some  
40:24  
liquidity to my goals. So what happen is like let's assume I'm  
40:28  
doing I'm doing this exchange in Binance. So I will send all my  
40:32  
into this into the account of Binance. Okay.  
40:37  
And then what I will do I will resend back the excess here.  
40:43  
So let's assume I have add 100\. I send my 100  
40:49  
into Binance. Okay. I'm doing 50  
40:56  
for I don't know uh 100 100,000 USDT. Mhm.  
41:02  
Okay. Then what I will do is 50%  
41:06  
exactly. Then I will take maybe 50%. Mhm.  
41:10  
Yeah. Of the position. So you imagine your your global position in USD is  
41:15  
$200,000. What I'm doing is I'm selling I'm I'm  
41:20  
basically putting $100,000, $100,000 USDT.  
41:26  
Okay. Then I can send back the excess to this. Let's say I don't  
41:33  
know uh $50,000 and maybe uh I don't know what the rate  
41:38  
but $50,000 also of and I will send some also to the second to get the DO.  
41:45  
Okay. So here you will have let's say $50,000 of year end 50,000 USDT here  
41:50  
let's call it $20,000 of year end 20,000 of USDT and then from this from the year  
41:57  
end position here you will have the algo market making that will run same on this  
42:04  
one and then what will happen is like you  
42:08  
will have the algorithm for trading that will run with the USDT and the algorithm  
42:13  
of trading will play between USDT So it will buy it will sell USDT. Bam  
42:19  
bam bam bam bam. So same for the two and then you can  
42:24  
keep some holdings here you know um to basically you know because you have  
42:28  
liability here or because you don't want to deploy everything  
42:33  
or or or maybe you want to play long so you want to keep some  
42:37  
I don't know what the strategy is you know but uh there's going to have a lot  
42:40  
of different strategies that you can imagine.  
42:43  
Mhm. So this is kind of the flow you know and when on when the loan when the  
42:48  
thing is finished you need to repay loan. So what will happen is like you  
42:52  
will send back all your money here to here all the money here to here and you  
42:57  
will repay your loan on your accident you will send it to the treasury.  
43:07  
Okay. It's it's  
43:11  
a it took me a long time to be honest to understand that.  
43:16  
Yeah. Yeah. I think I need to watch this a couple times before before I can  
43:22  
understand it. But yeah,  
43:24  
and I was not very clear, so I apologize for that. Um  
43:28  
No, no, no. I went a bit everywhere in my uh in my  
43:31  
explanation. No, no. I think um the changes that you  
43:36  
made to the diagram was uh very helpful because with the strategies I'm thinking  
43:41  
strategies as algo strategies. Yes. Yes.  
43:44  
As opposed Yeah. or like as opposed to accounts but um but  
43:52  
ing okay that's an account um and this account. Yeah. So  
43:57  
it's kind of exactly what you're saying at the beginning when you're saying  
43:59  
counterparties. It's exactly that.  
44:02  
Yeah. on on your right with a strategy on on  
44:05  
your rightly so you said a counter party can have multiple  
44:10  
strategies and yes a strategies is win one exchanges and it will be an algo so  
44:16  
the the answer is yes you can have multiple alos um with different accounts  
44:26  
I see okay that to be confirmed with a with a trader but  
44:31  
I think Gotcha. Is there one person um doing this part  
44:37  
or uh in the in XBTO or is there multiple people doing this uh  
44:45  
yeah it function  
44:47  
so you have multiple people working kind of together and it's where the flow also  
44:53  
of the deal is very important to set up. Um  
44:59  
so you will have the guy that will negotiate the deal first, right?  
45:04  
Um that will work closely with uh with a trader that should be dug on and Nicola  
45:12  
and basically they will shape the deal to make it work.  
45:18  
Um and then when the deal is live, you need to set up all the alos  
45:25  
and this is done um with uh so it will be so the trailer so Doug  
45:33  
it will be a guy called Vans that will help too he's more on the tech side  
45:40  
um and then you will have the guy of XTS.  
45:44  
So they will set up all the alos to start the stuff.  
45:49  
Um and then 15 days after you have the T-wap uh the warrant sorry so the  
45:54  
warrant and the warrant is set up by uh this guy called Vas  
46:00  
that will basically calculate the price um and then the trader will work with  
46:05  
him also to see basically you know what are the level and like what is the  
46:09  
position etc etc. So you you you kind of like have three  
46:16  
parts I guess uh working all together to set up the alos to show the algo and  
46:23  
to show the information and you have Greg after to show the information.  
46:28  
Mhm. Um  
46:32  
but that's it. Yeah. Okay.  
46:37  
And and then for us the important part also is to make sure you know there's a  
46:42  
new deal in term of finance we receive the contract  
46:47  
we understand it um and we can maybe do a quick check you  
46:51  
know of what has been agreed and then um  
46:56  
the last part for us is uh recognizing the the reporting. So it's more my part  
47:04  
understanding the reporting and then be able to report the P\&L  
47:10  
on the last part. So the money you make and the last part with the different  
47:14  
components you know how it moves and the last part is the realization of  
47:20  
the revenue. So um  
47:24  
you know uh when the money hit here  
47:29  
m it's real money we can now it's out of  
47:33  
the year and deal um and we can basically do whatever we  
47:38  
want. Gotcha.  
47:41  
Without the trader playing with it. Yeah. Like free money.  
47:47  
Exactly. Don't play with the money anymore. Okay,  
47:51  
finish. Yeah. Yeah.  
47:55  
Okay. Um, okay. I feel like this is probably  
48:01  
stopping. Yeah,  
48:02  
it is a lot. Yeah, I think this is a good stopping point. I'm probably going  
48:07  
to watch this a couple times. Um, and then maybe I could write  
48:12  
something or add to your on boarding or draw out something that's uh  
48:18  
Yeah. visual like something visual. What what I recommend to you is like  
48:23  
speak to um speak to re speak to Greg, speak to  
48:28  
this guy, understand their role, you know what they are doing, you know  
48:33  
exactly and uh then you can ask Doo I think Doug  
48:39  
is a is a guy to give you a crash course because he's a guy that is very  
48:43  
knowledgeable in option. So he will be able to to explain to you everything. So  
48:47  
you book an hour with him and you tell him, okay, I need a 25m minute crash  
48:51  
course and I need to understand from your point of view what is the flow. I  
48:56  
think it's what I will do. So I gave you a bit of of colors but what I will do is  
49:02  
like I will uh I will speak also to the guy before doing anything get your  
49:07  
understanding you know speaking to the guys  
49:10  
and then you will understand more you know. Um  
49:13  
yeah. Um okay. Any wise words for me on like  
49:21  
trying to get things uh understand things faster? Like what was  
49:27  
uh anything that was uh hard for you to understand in the beginning? Um  
49:37  
um so  
49:47  
I I can go. So let me just uh clarify. Yeah.  
49:59  
Um yeah. So so a point that I struggled to understand at the beginning was  
50:04  
actually how how the thing was working on on the breakdown I explained to you.  
50:09  
you know the three different components which is market making.  
50:12  
Yeah. The algorithm to make money and the  
50:15  
warrant and and you you really need to  
50:19  
understand basically these three different objects.  
50:22  
Um but that's it. You know it's there's  
50:26  
nothing crazy in in in in this uh to be honest it's um it's quite simple but  
50:31  
people make it a bit more complicated than what it is in a way.  
50:37  
Mhm. Mhm. The complexity  
50:40  
um of this is is for me it's more to get  
50:46  
the money out. So this is more the issue you have and and and also the the second  
50:52  
thing is to understand different scenarios. Okay, that can happen  
50:56  
extending the loan, you know, what does that really mean? Um stopping the  
51:02  
strategy um and and uh or  
51:10  
um and that's it. you know the two cases that you have here because if you extend  
51:14  
the loan increase the notional reduce the notional of the loan what are the  
51:19  
consequences um  
51:24  
decre um stop the strategies okay how do you stop it what are the  
51:30  
different scenarios and it's kind of what I was telling you you know you for  
51:33  
the warrant you in the money out of the money and you have your position your  
51:37  
loan you repay your loan you know what money you make at the end of the day  
51:42  
it's basically you know when you see when you look at the end of your cycle  
51:48  
it's it's it's you have three things and uh I will repeat myself but it's not the  
51:54  
alos here it's your inventory that you have at the end on all your accounts you  
52:00  
know your thing I show you USDT so you will sum all of that amount  
52:07  
you you have a loan okay which is your liability and then you just Look,  
52:12  
inventory minus loan. Okay, this is the cash I've made.  
52:17  
And on top of that, if you're lucky, you have money out of the wand.  
52:26  
So, this is how you end the on this. So, did I make money on my inventory  
52:32  
compared to my loan? On the on the second bit is warrant.  
52:39  
Mhm. Gotcha.  
52:43  
Um I could I could probably  
52:48  
on your contract to read help. Um  
52:56  
maybe if you have a template. Yeah.  
52:59  
Uh let let me check with Steph. Okay. Let let me ask Steph if she has a blank  
53:03  
template. I think it's good to to read a contract to understand also.  
53:07  
Um yeah. So that you will see um  
53:11  
um you can read through it and sometimes you know it helps  
53:15  
um but your role your role will be very  
53:19  
important because you you know I think for me the point number one is  
53:24  
the flow you know of how the how the event happen on who is doing what  
53:32  
very clearly established and and the second thing is to be able  
53:38  
to capture the data. Yeah.  
53:44  
So, you know, between the two accounts, deposit, withdrawal,  
53:48  
um and uh it it's if you don't have millions of transaction actually, you  
53:55  
have a lot of trades happening, right? But at the end, it's a position. The  
53:58  
important bit is is basically when do you deposit the money? When do you  
54:02  
withdraw it? Because I don't want to know my position in my different  
54:05  
accounts. Gotcha. So yeah.  
54:10  
Okay. Okay.  
54:14  
Okay. Let me take this away and let me  
54:17  
Yeah. Sounds good. Have a good digest it. It's a lot for uh  
54:21  
Yeah. for session.  
54:23  
Yeah. Don't get overwhelmed with it. Don't get  
54:27  
like you know uh it takes time, right? Yeah. Yeah. Okay. I hope I didn't.  
54:35  
Thank you so much. Okay, no worries.  
54:38  
Thanks. Have a good evening.  
54:40  
Have a good evening. Bye. Bye.  
54:42  
Bye.