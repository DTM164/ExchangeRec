  
Summary  
The purpose of the call is to discuss the daily reports being issued, with the goal of creating a document detailing the source of each category so the reports can be tested and relied upon.

A speaker named Alan had listed some categories and subcategories that he wanted to understand where they "exactly come from".

Discussion on Pith Deal as an Example

58:40  
/  
58:49  
Search transcript  
0:00  
who's the admin does it have to be oh  
0:09  
okay it looks like the purpose of this call is discussing the daily reports  
0:12  
currently being issued uh looks like with the aim of having a  
0:17  
document on the source of each category so we can test and rely on reports  
0:22  
and i think alan has listed uh a couple of  
0:27  
uh categories um and subcategories  
0:32  
so ellen did you want to  
0:37  
go through each one yeah so  
0:44  
ideally i just want to understand where all of these exactly come from  
0:49  
um so i i know this is the current loan value i believe  
0:59  
i just want to know what all the other figures are um exactly  
1:09  
all right so basically the loan  
1:15  
okay sorry i was checking i think it could be interesting if we  
1:19  
can invite greg panzer i don't know if i can add someone to  
1:24  
this call yes i think i admitted greg  
1:31  
he said you would have the info let me just ping him out  
1:34  
i've also done reconciliations for these numbers so i know exactly where they  
1:38  
came from too i mean it's largely um  
1:45  
it's probably database like the yeah yeah  
1:49  
even the loan we get it from the what is booked in the database through  
1:53  
the portal yeah the otc launch  
1:57  
page essentially that's correct and then there is a definition of the  
2:04  
there is a definition for each cycle  
2:09  
of uh the portfolio  
2:13  
anyway uh long story short yeah i get through all  
2:17  
the trades all the executions and i looked for  
2:21  
which portfolio that i refer to  
2:25  
and i try to uh aggregate and make the the position and from the position and  
2:33  
using the price the trading price i make a i build a piano  
2:41  
okay so essentially this is all the trades across all the exchanges and then  
2:45  
from there we compute a p l yep  
2:52  
um does that include gas fees  
2:57  
no we don't have the fees yet that's a good question  
2:59  
uh that that could be added as well because we have the information on the  
3:05  
on the execution uh the the fees diana's speaking about is  
3:11  
is the the fees of moving the crypto on and off exchanges but that's the  
3:15  
material for this that's going to be immaterial yeah and i would suspect that  
3:18  
that most of the the fees since most of the buzzing bees are are  
3:22  
passive a lot of it's going to be makers so to the extent that we get a maker  
3:27  
rebate i would say that the taking we do if we do do taking um for like  
3:33  
i guess b-wop would have been passive and your delta hedger would have been  
3:37  
primarily passive so mostly we'd be just doing earning maker fees so  
3:42  
i think that would be actually a small positive  
3:46  
um of say  
3:52  
100 per million or something maybe a little less  
3:56  
so that that covers how many of these lines  
3:59  
is trading because so  
4:04  
and and this is essentially the coins we traded until the point in time  
4:09  
um well there's four there's like four categories so we get an initial borrow  
4:14  
right so the initial loan 20 million in this case so we got to borrow a 20  
4:17  
million and then initially first thing we did  
4:20  
was we did a t-wap of 10 million  
4:24  
right so we took that 20 million loan uh and we created a synthetic short  
4:29  
of 10 million so if you look in the t-wap b's  
4:34  
or yeah i think you're talking about those numbers sound like you're talking  
4:38  
about the pith deal right yeah isn't this what this is what are we  
4:42  
looking at this is alamar oh well  
4:45  
i don't know anything about that one um  
4:48  
but yeah look just using the pity i think it's largely going to be the same  
4:52  
right you start off with a blown you get an initial t-wop  
4:56  
and then you have uh  
4:59  
the market-making activities which are going to be the buzzing bees  
5:03  
so in this case those would be the ones that are going to usd dmm  
5:07  
so that's going to be the sum of the  
5:11  
buzzing bees that you have the his the historical hornets  
5:15  
that were on okx the  
5:18  
new buzzing bees which are on oaky x and there's other small buzzing bees that  
5:22  
are on gate like a tiny one on gate and then there's some that are that have  
5:26  
been trading in the perp the uh the pith perp  
5:30  
all those things come together are going to be the dollar  
5:33  
um dmm  
5:36  
portfolio right so you get that  
5:40  
and then so some clarification is this coin like  
5:45  
i know i know we're talking about lmr and you're talking about pith so i i  
5:50  
just want one master library that i can just apply to  
5:54  
stuff just going forward that's essentially what i would like  
5:57  
the background is really appreciative because i know in pith  
6:00  
like it's way more detailed than this yeah i mean  
6:05  
and peace i think the values are okay because we did so much work on it  
6:09  
we could reconcile right well this one is like completely fuzzy i  
6:15  
i would suggest we uh we take pith as an example because it's gonna be more i  
6:19  
mean bill knows very well yeah  
6:22  
the person is the only one that works actually yes  
6:26  
the idea is not to talk about uh the issue i i'll find out what the issue is  
6:30  
but it's more like alan was asking about what does it mean what where does number  
6:35  
come from and am i correct  
6:40  
yeah i mean it's it's a combination of both factors right um  
6:45  
i would just like to know how that we can have a document that we can all read  
6:49  
later at a point in time and just understand where the values are coming  
6:52  
from well the  
6:56  
i think i think you are right in that pith you know  
6:59  
if we have a look at pith right it covers so much more activity so this is  
7:03  
probably if we do this one we can apply it to the others and then that way we  
7:06  
can see if there's items in the others that are not in pith and then we can  
7:10  
maybe regroup and discuss again well at any point in time you're going  
7:16  
to have coin positions which is your residual  
7:19  
uh you know your position in pith across all your different strategies and  
7:24  
in this case he's bucketed it by portfolio  
7:27  
which he has a portfolio for the t-wap he has a portfolio for the delta hedger  
7:33  
and then he has sort of the the dollar one which is the usd m dmm which kind of  
7:38  
contains the all of the market making in the buzzing  
7:41  
bees um  
7:43  
but each one of those is going to have the coin position it has plus the the  
7:47  
residual dollar position which includes the p l  
7:51  
right so your your dollar is going to be your residual  
7:55  
cumulative contrabalance for all of the pith that you've bought and sold  
8:00  
right now if you have a position  
8:03  
some of that dollar like it's not necessarily the dollar is  
8:07  
going to be your p l because some of that dollars is that  
8:09  
is um well there's some of the value is still  
8:12  
in the coin yeah yeah you're gonna have like so  
8:15  
you're gonna have to wash it wash the position value against the residual  
8:18  
dollar bucket to get your p l you sort of net them  
8:22  
together to get your p l um but like i went through this you know  
8:29  
line for line i pulled every single trade  
8:31  
and you know it's a great report i mean it  
8:34  
has everything um it is  
8:39  
okay so i just got the info and i don't understand which is why i'm trying to  
8:43  
have the call to try to figure out um can you put it can you put the format i  
8:46  
learned that i essentially i think it's better yeah sorted by sort of by  
8:50  
subcategory or so it's actually sort of my portfolio no he has a format  
8:55  
something okay  
9:03  
i'm gonna do it those way so we can just see it together like  
9:11  
and forget about the current the the realize and unrealize that's  
9:21  
sorted by it why did you say soda by subcategory or  
9:24  
key oh is that what you're calling it key  
9:29  
no i would say i would sub that's like the portfolio right i would sort it by  
9:33  
portfolio because that's how the query is done  
9:37  
i don't wh what is portfolio in this instant is it the key  
9:43  
yeah i guess you're calling it key i don't know where that the column came  
9:45  
from all right so  
9:48  
if you forget about the first part so the the coin there's a coin delta hedger  
9:53  
there's a doll you're going to see there's a dollar delta hedge or b  
9:58  
there's going to be a so put all the delta hydro b's together  
10:05  
and forget about i i think it's a mistake to include the realize and  
10:08  
unrealize just for a second okay  
10:12  
and you have one on the top too the uh assets  
10:16  
no one there yep okay  
10:23  
so what this is saying  
10:27  
is that we start off with 20 million pith  
10:31  
alone the t-wop let's push up yeah it's only 10 million  
10:38  
t-wap sold 10 million all right over the course of this  
10:43  
however many months we're getting towards we have maybe three months left  
10:46  
in this whole thing um  
10:48  
the delta of the warrants we're still out of the money  
10:52  
is going down  
10:54  
right so that means the warrant value has gone  
10:57  
down and the delta's gone down which means that the delta hedger is going to  
11:01  
be buying back some of that qiwa  
11:05  
right so we've bought back 7.7 million of that 9 million that's what that's  
11:10  
saying so the delta hedge b has offset largely  
11:15  
the the initial t-wap at this point and if we get to expiration  
11:19  
and those warrants expire worthless well this delta hedger b will have bought  
11:23  
back the entire 10 million pith so we'll be at expiration we'll be  
11:27  
sitting with 10 million our 10 million well the initial  
11:32  
we started with 20 we sold 10 and it will have bought back all of the  
11:36  
10 so we'll be sitting with a 20 million dollar coin position of pith  
11:41  
which we would use to retire the loan yep  
11:46  
and we'd be left with the dollar residual so all of these dollars that  
11:50  
these that the delta hedges thrown off um  
11:54  
is going to be the additional p l that you know  
11:57  
vincent's strategies developed has captured from the gamma scraping  
12:04  
and this is the usd that they are joby right  
12:09  
it's it's looking at what the what the calculated delta and i don't mean  
12:13  
vincent i mean correct me if i'm wrong but like it's  
12:17  
looking at at each point in time it's looking at  
12:20  
it's valuing the warrants based on historical based on inputs so like our  
12:25  
calculation for vol we know exactly when they expire we know  
12:29  
what the strike prices are so we take our you know vol estimate we  
12:32  
put it in we calculate what the delta the weighted delta of those warrants is  
12:37  
and that's we compare that to our actual position  
12:41  
and if we end up we basically if we're over we have too  
12:45  
much position we sell some down the target b will the delta hedge b will  
12:49  
sell some and if it doesn't have enough it'll buy  
12:52  
some and at that point it's tr it's basically  
12:55  
just trying to say delta neutral to the to the delta of the warrants  
12:59  
adjusted against this t-wap as these initial tiwa  
13:03  
and then separately these delta hedger b's  
13:06  
sorry the um buzzing bees  
13:10  
are short of market making independently and  
13:13  
they're they're kind of doing their own thing and it's almost immaterial because  
13:17  
they're not going to be building any large positions one way or another  
13:21  
um but if i look at the position sorry to  
13:24  
interrupt bill but i i want to be sure to understand  
13:28  
so the continue up i understand you said at the beginning  
13:31  
with you up and basically you send for 10 million  
13:34  
then during the strategy and doing a cycle of  
13:38  
your loan you have basically brought back with this 10 million  
13:43  
7.7 million piece yeah yep and then what you did is like also  
13:51  
with this arbitrage i don't know it's a good time to collect this way but  
13:55  
you have your asset usd delta h or b that makes minus 202 million minus 2  
14:01  
million so if you combine basically these three lines  
14:04  
this is basically you know the two up and then the  
14:09  
strategy delta h that will basically buy  
14:14  
by what's name um bypass on cell usd  
14:20  
um but those are minus 2 million does it mean that the minus 2 million  
14:27  
has been sold to buy 7 million piece or not  
14:31  
it's moving right all right so i look at 17 on eight  
14:38  
well no the p l the p l for the delta h it's not the piece that's okay  
14:45  
so row 17 you have asset usd delta h or b  
14:50  
i think it's minus two million and then you have a delta h or b in coin so which  
14:54  
i mean it's in peace plus seven million  
15:01  
wait where's that can you let's see 17 on eight  
15:06  
so one is in one is in uh oh six sorry  
15:11  
one is in a piece and the other one is in usd so my guess my gut feeling on  
15:16  
that is that you sold two million  
15:20  
usdt and you bought seven million  
15:24  
uh piece using this strategy but i could be very wrong  
15:28  
yeah so no over the course okay if we want to just focus on target  
15:33  
b okay  
15:35  
so that's you're asking about this net position this contra position of 272  
15:39  
thousand dollars correct 270 000 okay so what happened what happened  
15:44  
initially we start off with a loan of 20 million we did a t whop  
15:49  
of 10 million pith which generate proceeds of 4.2 million dollars usdt off  
15:55  
the initial t-walp which means that our average weighted average price  
15:59  
on that t-wap is 0.42 42 43  
16:03  
right so that generated 4.2 million dollars  
16:07  
of collateral uh over the course of the over the course of  
16:13  
the since november till now what is that eight eight foot nine ten eleven eleven  
16:18  
months or i guess ten months let's say 10 months because  
16:22  
we have we are in september we have october and  
16:25  
november we have another two months of this okay  
16:28  
over the course of that 10 10 months we have bought  
16:31  
net bought 7.6 million dollars of pith  
16:36  
in the target in the delta hedger b and that's gone all over the place right  
16:39  
it's been buying it's selling it's been buying is selling but the cumulative  
16:43  
contrabalance of all of that trading is 260 000 short  
16:48  
dollars because there's a p l of two million dollars  
16:53  
so like that strategy that strategy is thrown  
16:57  
off a million uh two million dollar p l so the yeah  
17:01  
but the seven point seven are in the piece it's not the law  
17:05  
the position is in seven point seven now yes so we have we have seven point seven  
17:09  
pith that we've bought okay yeah but the net cost the net cost the way to think  
17:13  
about it the net cost to us of buying that 7.7 million was only 263 000\.  
17:21  
because there's a two million dollar baked in p  
17:24  
l that's basically we bought pith for free because that that delta hedger has  
17:28  
has harvested two million dollars of p l right so our net net cost in of actually  
17:35  
paying so we bought two million dollars worth of pith or  
17:38  
seven point six million or seven point seven million dollar pith  
17:42  
for a cost of two point a net cost us of two point  
17:46  
or 267 thousand dollars because there's a two  
17:50  
million dollar p l baked in where we basically got that pith for free yes yes  
17:55  
okay yeah exactly that  
17:58  
it's exactly the uh if you take the the total uh  
18:03  
sale minus the total buy you have and you do the average buying  
18:07  
price and the average sale it's exactly so to achieve that the seven million  
18:12  
uh this position we actually paid like 272  
18:18  
uh thousand dollars yeah  
18:21  
i'm looking at so my numbers i you know i'm pulling this also and my numbers ran  
18:25  
just a little bit ago so i probably don't have the exact but it's ballpark  
18:28  
yeah i mean it cost us 200 something thousand dollars for that seven million  
18:32  
dollar pith position in the target b because  
18:35  
there's a big p l in it that that strategy has made like 1.8 million  
18:39  
dollars or probably a little more what's it say  
18:43  
here it says current p l is 1.7 million but it's actually i think it's a little  
18:48  
more actually but now it's getting back  
18:52  
okay yeah so that's the way to think of it so  
18:57  
you have the current coin position is seven  
19:00  
million for for the for the delta hedge or b  
19:05  
the current p l  
19:07  
is 1.7 million that's the total p l the strategist made  
19:11  
and the current what's it's called assets  
19:16  
dollar what is it just the usd asset is the cost  
19:21  
that you've basically the 270 thousand dollars that it cost you to buy  
19:27  
that seven million pith which has that baked in it has the piano  
19:32  
baked in yes yes and could have been in the other way so what  
19:37  
i mean is like it's unlikely unlucky okay  
19:44  
so essentially if i look at this and i i filter this the right way this would  
19:49  
give me the roll forward of my inventory on hand from loan inception  
19:54  
plus minus the various trades you know the t web the delta h would be all of  
19:58  
that and they'll give me my coin position at the end of day is that  
20:01  
correct essentially then in dollars and units  
20:04  
correct okay  
20:08  
i might look at that and work with you guys just to figure out which ones i  
20:11  
need to add together then that p l is essentially the roll forward of the  
20:15  
dollars will give me some of the portion that's realized uh  
20:19  
and the unrealized might be the portion that's sitting in assets at the end of  
20:23  
the time right i have an issue with that realized  
20:27  
unrealized thing um  
20:30  
because it's dollar it's dollar myopic yep  
20:33  
so think think about it right so we take this thing  
20:36  
that realize and unrealize is really telling you what percent has been sold  
20:40  
like basically has it been sold for dollars yet right there's some that's  
20:43  
been bought some that's been sold probably just looking at the sums and  
20:46  
buys or something right if you take this to expiry i think what this is actually  
20:51  
telling you is the delta of the warrants like so you  
20:55  
take this to expiry in two months the delta of this warrants is going to be  
20:58  
zero let's say the prices are here right which means we will have bought back all  
21:02  
of the tokens we'll have bought back 10 million which means we'll have sold  
21:06  
nothing right we'll have bought it all back  
21:08  
which so this number will showing everything will be showing as unrealized  
21:13  
so this metric of unrealized is really just a measure of how far the money you  
21:17  
are out of the out of the money you are so if you if you're out of the money and  
21:20  
you're basically not going to expire this thing you're going to have not sold  
21:24  
any of your token which means you're going to be showing all of this value is  
21:27  
going to be showing up as unrealized because it's not in dollars it's a pith  
21:31  
because you're gonna be sitting there with a 10 million dollar  
21:34  
well basically this target bee will have bought back 10 million pith  
21:38  
which just completely offsets your t-wop and you're gonna be sitting there with  
21:42  
20 million pith and you return pith it doesn't matter if you have dollars your  
21:46  
p l is going to be based on the fact that you you basically give back the  
21:50  
pith 20 million pith your loan is gone and you have this dollar residual yeah  
21:56  
at the end of the day i think the the the final profit  
22:01  
is just asset manufacturability and that's why i wanted this view actually  
22:04  
asset minus liability with the warrant on top it's because exactly what you're  
22:08  
describing because the pnl otherwise give you like  
22:12  
a another sentence but i think what we  
22:15  
need to look at is like the the the the products finished  
22:19  
boom what's the math set what's my availability how much money do i make  
22:24  
i think the way this is gonna play out is in two months the warrants are going  
22:28  
to be zero right we'll have bought back 10 the full  
22:33  
10 million of the initial t-wop that we sold we'll have bought that back with  
22:36  
the delta hedger b so be sitting there with 20 million pith  
22:40  
and let's say we don't renew  
22:43  
we'll return 20 million pith the expunge of the loan and you'll be sitting there  
22:47  
with a dollar residual of something like 3.3 million dollars  
22:52  
as a sum of basically what you made off of the initial t-wop because you sold it  
22:56  
at 42\. you basically sold you sold 10 million at 42 and bought it back for a  
23:01  
weighted price in the in this in the delta hedger b at you know your weighted  
23:05  
price is going to be way lower because it has a baked in  
23:09  
so basically you bought it back and you're going to have a dollar  
23:13  
residual of something like 3.3 million dollars  
23:16  
exactly those of you um  
23:19  
alan do you mind actually showing it the viewer asked you because i think it's  
23:23  
it's it's it's showing that and it's what i wanted you  
23:27  
thanks um okay so is there any way on here  
23:30  
that's got you know  
23:32  
the liability of what it will cost us to buy the assets at the end of day  
23:37  
because right at this position we sitting short some path  
23:40  
yeah we're only we only have three million i mean like we're sitting with  
23:43  
an inventory if you sum up all the assets the coin assets we got three  
23:47  
million we got seven million which offsets the 10 million right so there's  
23:50  
a three million short our net actual position right now  
23:55  
across everything i have something like we're short two only two bit like 2.2  
23:59  
million uh pith  
24:02  
right which means if we had to buy back if like all of a sudden they decided  
24:05  
they want to cancel early and we have to we'd have to go and we'd buy two point  
24:10  
something million pith at a prevailing rate of 27 cents  
24:14  
something like that you know in order to do we have that in  
24:19  
this report yeah i think if you sum up the  
24:26  
if you sum up the coin coin assets dude  
24:34  
show the view that that's on you because it's doing exactly that it's this report  
24:37  
but i just did some yeah if you're not including the loan  
24:51  
it's going to show a net short of 2 million i think 2 million pith  
24:55  
but well no actually it's going to say  
25:01  
you're long you have the 20 million loan and then you've got  
25:07  
a net short of 20 wait a second is that 22  
25:20  
yeah i think the next the net position is 2.2 million short right okay look  
25:25  
it's so it's the same report okay i just did  
25:33  
the sum on that so you have all the assets  
25:37  
okay here with the coin then you have all the  
25:40  
reliability okay with the pouring dollar  
25:44  
and so you have your total assetment liabilities which is the balance sheet  
25:47  
view and then you have your pnm view yeah so you're seeing 16 million versus  
25:52  
a loan of 20\. so there's a difference there of four or well three three point  
25:56  
change three and change oh four  
26:16  
so that's what we shot right that's feasible  
26:20  
okay that that  
26:27  
i don't think we showed that at azar report right  
26:35  
because that's what's that what's that  
26:39  
that's the cost of that's the cost of buying  
26:41  
yeah to buy whatever we short so obviously we need to mainta to make sure  
26:45  
that we've got sufficient capital on hand  
26:47  
at each time to make sure that we can buy everything  
26:51  
and so if it's not if we don't have that in it might be worthwhile building that  
26:54  
in if if we have all the other metrics there  
26:57  
so what would you do five million times you're trying to say the dollar so in  
27:03  
order to if we canceled early we'd have to have x number of dollars on hand to  
27:07  
buy up the remainder of the 20 million tokens to return them to pith foundation  
27:14  
uh see does that matter though um  
27:18  
number you you already account for it because you price uh  
27:21  
your coin with with the dollar value you know it's already doing that  
27:26  
are these not at the trading data uh like based on trades are not based on  
27:32  
the likelihood no no no no look i'll basically put the dollar value because  
27:35  
on the report you just have the quantity so this is doing it actually  
27:50  
you see because you you are stupidly you supposedly are supposed to have  
27:55  
basically four million equivalents at the time of the report  
27:59  
of if you scroll up  
28:04  
you supposedly have 4 million dollar worth at the time of the report of peace  
28:10  
in your inventory and you should have  
28:13  
4 million of usdt in your inventory which make basically 8  
28:18  
million dollars of usdt  
28:21  
and your liability is 5.7 million oh yeah you're going to have plenty so  
28:25  
we've our residual a dollar residual is way  
28:28  
bigger than what the amount of money we would need to buy  
28:31  
the remainder of the token if we had to run  
28:50  
yeah the cumulative proceeds oh \[ \_\_ \]  
29:05  
so that's just the sum of your piano and then  
29:08  
no basically the interesting thing in this case because you're out of the  
29:11  
money is basically your p l is matching  
29:15  
exactly your balance i don't think it should  
29:18  
though yeah it should because your balance  
29:21  
should be exactly the same than your than your pineal because it's out of the  
29:25  
money so it's just like because what he's taking is like the  
29:29  
average of your trade so at the end of the day  
29:45  
just and actually  
30:08  
actually if you if you were in the money it would match also you know  
30:12  
yeah you you will capture your pnl on the ground  
30:25  
okay then so this line here this usd liability from  
30:30  
in the money expiry so is this pulling off the data from the portal for the  
30:35  
option where does this value derive from  
30:43  
sorry which value so  
30:47  
underliabilities because yeah because  
30:50  
it's out of the money right so we would be returning tokens  
30:54  
not dollars right yep  
30:57  
so i'm talking about other reports i just want to confirm that that is the  
31:01  
logic that's being applied it looks yeah because it's out of the money we'd be  
31:05  
returning tokens and so that's why it's throwing 20 million to pith if it was in  
31:10  
the money then it would be showing you the strike price it would be showing the  
31:13  
the you know the the notional amount times the strike price in dollars  
31:18  
usdt that would be your liability it's like a contingent liability based  
31:24  
on whether it's in the money or not okay cool so you have like it's either  
31:29  
if if one or the other and then obviously  
31:32  
because the option is only like generally 25 so it would be the option  
31:36  
value plus the residual value on the loan i know pith is a little different  
31:39  
because we have two options there for the full value i'm trying to figure out  
31:42  
for the other coins as well well it would you could have one warrant  
31:48  
one of the warrants if it's a strip only one of them would be in the money  
31:52  
potentially is partially in the money right so the first one would have a  
31:56  
dollar residuals that would be the the notional amount times the strike price  
32:00  
that would be your usdt that would be the number that showed there as that's  
32:03  
your liability to basically retire that portion of the  
32:07  
loan and for the portion that's out of the money it would just be the tokens  
32:10  
because you're not gonna you're not gonna pay for it and tethers you're  
32:13  
gonna return the tokens because it's cheaper  
32:15  
to return the tokens than the dollars because it's you know it's it's below  
32:18  
the strike price okay this call has been super helpful  
32:25  
appreciate this guys i might review one of the coins that's  
32:32  
exactly that so we if you're in the money it's going to be usd liability  
32:36  
which is the the notional times the strike  
32:42  
you start the monies like what bill said it's  
32:45  
just the notional i have a question there on the usd dmm  
32:58  
because you you have two losses here uh on coin on understand you know  
33:04  
but why yeah  
33:06  
that's a combination of a bunch of different strategies so like there's the  
33:09  
historical hornets is the hornet habit oh okay sorry the  
33:13  
hornet has a separate portfolio sorry it's going to be the buzzing beast so  
33:16  
it's going to have it's the buzzing bees on ok x  
33:19  
the buzzing bees on gate there's also those are spot both spot  
33:24  
but then they also have on okay x they're trading the pith  
33:28  
perp um so that would be in there as well so  
33:33  
it's kind of a combination of all those those strategies  
33:36  
are not intended necessarily to make money i know that's crazy to say yes no  
33:41  
no they are there as a service like the  
33:44  
whole reason people pay us and they pay us a lot of money to do this and they're  
33:47  
paying us through that warrant they're giving us a free warrant or an  
33:50  
underpriced warrant they give us a lot of money to be there to put money in the  
33:54  
book to put liquidity into those books right  
33:59  
if we make money on that great but that's not  
34:02  
we we have to fulfill the kpi so that like you can't have a thing where every  
34:06  
number is positive like that's the wrong attitude we're going to lose money  
34:09  
sometimes on and the idea is  
34:12  
we provide a service we're going to take some losses sometimes because we're  
34:16  
going to be a seller in a rising market like we're going to have to because  
34:19  
that's what we're going to sell as this thing goes up  
34:21  
and well the target b is going to take care of that on the other side and  
34:24  
that's going to pick up some p l but like on those strategies themselves  
34:27  
they're going to be selling in a rising market and they're going to be buying in  
34:30  
a falling market so they're going to have losses  
34:34  
so no no i get that i get that it was  
34:36  
interesting that you know because you have two algorithms so  
34:41  
one could be basically losing your adc and the other one could  
34:45  
be very short on anything i think okay i got it  
34:52  
all right it's the same it's for market making  
34:55  
yeah the hornet was marking amazing as well i mean the fact that that is  
34:58  
showing let's see the coin see assets dollars what's it saying does it have a  
35:02  
piano the fact that that  
35:07  
let's see horn it okay i say yeah so i had like a  
35:10  
loss of six thousand dollars is that what it is something like that  
35:16  
hornet okay x yeah so that  
35:19  
before hornets were taken out and buzzing bees  
35:22  
were put in that was the strategy we had for  
35:26  
fulfilling kpis of you know uptime spread  
35:31  
so we should expect those strategies to have small losses  
35:36  
and the real money is in the fact that we initially shorted 10 million at 42  
35:42  
cents and over the course of 10 months  
35:46  
vincent's delta hedger b has bought that back  
35:48  
for a cost of so we we basically got 4.2 million dollars of proceeds off that  
35:54  
t-wap and over the course of the 10 months his t-wop his target b has bought  
35:59  
back 7.7 million of that for a cost of 260 thousand dollars so we made 4.2  
36:04  
million off that short and we've only cost to buy it back is 260 thousand  
36:08  
dollars means we've captured three something million dollars of value there  
36:13  
so the fact that we've lost a little buddy in this kpi like the kpi book is  
36:19  
the wrong thing to focus on no no  
36:22  
it's it's really uh it's really separated like the market  
36:26  
making is really separated from like the dynamic of the  
36:30  
the rest because you on the on the spot uh moving down  
36:35  
you're gonna make money on the two up because you you sold it at higher price  
36:39  
on the way up you're going to make money on the warrant  
36:43  
so the normally the delta hrb is supposed to  
36:46  
capture the the time decay so when the time passes and there is no spot move  
36:50  
your warrants will lose the value so the gamma is supposed  
36:53  
to capture that and it does much more than that  
36:57  
yeah so right now we're sitting here with two  
37:00  
months left the value of the warrants might be something like 150 000  
37:05  
maybe maybe 200 depending on the vol and so over the course of the next two  
37:10  
months this delta hedger will pick up some portion of that maybe another  
37:15  
hundred thousand so if we're sitting here with 3.2 million dollars in the  
37:18  
project we might pick up another 100 000 so we'd end up end the project at like  
37:23  
3.3 something like that uh  
37:28  
and you know maybe we were new  
37:31  
who knows but that's good  
37:38  
okay so yeah alan is it's good for you  
37:46  
yeah i will revert with some questions  
37:49  
because like some of the other deals oh sorry yeah mcqueen is under the tool  
37:54  
it is it is like if we just have a look at  
37:57  
long cap for example right we've got the loan call we understand  
38:02  
that we've got some coin dmm um where's the t-wab was there a t-wat  
38:09  
see that's the thing is it's a lot of these other coins i'm seeing that there  
38:12  
wasn't a tiwa which is from what i understand we should have  
38:15  
done a tiwa essentially at inception to at least capture some value  
38:19  
um can you sorry can you look at the portal it depends if if the warrants  
38:24  
were very far out of the money such that the weighted  
38:29  
well the warrant would have been zero right i think the only one we didn't  
38:33  
do a two-up is the juice  
38:35  
that was because you wanted to be net long you had a spec position  
38:39  
yeah you didn't want to be dealt a hedge on that you wanted to take a spec  
38:42  
position on juice or i i i'm not in charge of the two weapons  
38:56  
but you will see it on the portal is accurate  
39:00  
sorry activity  
39:10  
uh dmm okay hold on uh what coin are we looking  
39:15  
at long cat right it's a long cat yeah so that's not  
39:22  
okay because yeah so with this i was trying to  
39:25  
essentially understand from this example  
39:32  
all right so over here  
39:35  
we have loan cool we understand that the this usd coin m right this is  
39:41  
showing that essentially we're sitting with a position  
39:45  
of of 24 million coin right yeah  
39:50  
the problem is is this doesn't tie out to what we're actually sitting with  
39:54  
um so i know we had a manual trade  
39:59  
that i'm guessing that's not picking up in this report possibly  
40:04  
did they send us all the asset like did they give us the whole loan yep  
40:09  
so maybe some of it is still sitting on a fire blocks wallet and hasn't been  
40:12  
transferred to a target exchange yet uh so rideshare what i did is i've had a  
40:17  
look at the overall breakdown of where we've got the exchange this is the total  
40:20  
for the exchange and that is what we're setting with as a  
40:23  
loan we don't have any other assets anywhere else i checked on the portal i  
40:27  
know this we sold via i think we sold this on  
40:35  
uni swap so what what it doesn't look like this  
40:40  
page here trade input  
40:50  
so this trade over here i don't believe is pulling through to that report  
40:54  
and it's pulling through other long-term annual trades  
41:03  
because uh and the  
41:08  
on that position is saying 40 48 so i'm just trying to do it for the other ones  
41:12  
as well because we know path works really well so i'm just trying to see  
41:16  
how to understand it or where the issue could arise  
41:26  
wait which long lng chat yeah okay  
41:34  
i have in my notes uh august 8th it says we will be selling on decks to get rid  
41:38  
of our long balance i don't know if selling it on decks is  
41:43  
actually captured in this  
41:47  
activity so just looking at the delt like on the bottom the derivatives  
41:52  
okay so on cats saying a notional 5 million with  
41:58  
a delta of 0.32  
42:04  
yeah i think this thing's so far out of the manual 0.03 so yeah so it's way out  
42:08  
of the money so this the warrants have like no notional right so that means  
42:12  
that the correct position to do is to have  
42:15  
all the tokens like it wouldn't have been you wouldn't have sold any  
42:19  
because there is no delta um  
42:23  
that's probably why there is an initial t-wop  
42:29  
okay but the loan was for 20 million wait i  
42:35  
kind of lost track of your screen hold on i think  
42:37  
if you look at the contract talent actually  
42:40  
yeah i think you have the loan of 20 million  
42:43  
and then you have only a quarter now that is attributed for the beginning  
42:47  
remember no that's round table round table we got  
42:51  
50 percent of the tokens long cat is 20 million  
42:57  
um you know the desert table when you have the option option one option two  
43:01  
option three option four yeah it's only one fourth of uh yeah it's one fourth  
43:06  
that's why so if you have a look sorry i'll bring this excel back here  
43:10  
yeah so is obviously  
43:12  
the liability so it's coin liability so this  
43:16  
so what i was trying to do is i was trying to piecemeal what everything is  
43:20  
at this point in time so i understand this is straight otc loan  
43:24  
okay this i essentially see  
43:27  
from my understanding of how it all works is this would have been  
43:30  
essentially our position of our net position of the trades over the period  
43:36  
which was correct because we built we got to a point of 24 million coins and  
43:40  
we ended up selling four million uh of those coins  
43:45  
um so that's that's where i was trying to understand  
43:49  
this so maybe in this calculation here  
43:52  
we omit the manual trades if we can look at that calculation  
44:01  
possibly yeah of course um  
44:09  
i'd and then this  
44:12  
is this saying because yeah you're right right there's  
44:16  
short four million uh that this is not uh taken into account  
44:20  
yeah so so so that's so that if we understand  
44:24  
yeah so if we understand that is this in this calculation right here  
44:29  
um because our liability from expiry is no  
44:33  
because obviously we far out the money right  
44:37  
and then okay  
44:41  
and then we shouldn't have any other liability is this saying that is this  
44:46  
being a negative that we are long that much in assets essentially i don't think  
44:50  
that makes any amounts oh  
44:56  
well maybe we only borrowed 5 million and an otc loan was just for collateral  
45:02  
maybe that otc is that from the is that the foundation like maybe that's  
45:06  
separate from the warrant so what you did is you  
45:09  
you have you got a five million dollar  
45:12  
loan that's related to the warrant from that point you've sold down  
45:18  
hundred thousand just because the warrant is not zero maybe it's 0.03 so  
45:22  
there's a little bit of delta so maybe 0.0.03 so 0.03 of 5 million might be  
45:28  
something like a cup a couple hundred thousand token so maybe you created a  
45:32  
synthetic short uh but there's no t wap but maybe  
45:38  
yeah so i i don't know so i'm going to pull up  
45:41  
so i did another separate worksheet um i don't think the positions look wrong  
45:49  
to me but it's just like they're in a they're in a bucket that's not expected  
45:53  
okay well so again if we just looked at that  
45:57  
this is what we were showing is total coins at a point in time  
46:04  
okay we then traded that position  
46:08  
of uh four four six five three five seven  
46:14  
okay to give us  
46:18  
our exact value of our loan right so that's a manual trade  
46:25  
okay so i would expect a liability component to be nil  
46:30  
which is i believe is correct but is there not like any i don't know like in  
46:34  
pith right we had two we either had the nil line or we had  
46:38  
the coins i suppose that then is correct  
46:44  
well the otc trade maybe the manual trade was just to create  
46:48  
dollars so you could be two-sided okay so you get a loan so you would have this  
46:53  
long cat it's going gonna have long caught  
46:56  
inventory you place that on exchange i don't even know bitmart i guess well  
47:00  
okay hold on hold on let me let me explain what happened how we got into  
47:03  
that otc trade on uni swap so what happened was  
47:06  
we obviously started trading and ended up being the net buyer of the coin so we  
47:10  
have an athlon so we then sold those coins to avoid  
47:13  
having that inventory risk because we actually stopped the project  
47:16  
okay so that's how we got so we sold  
47:20  
everything excess above the loan down okay  
47:30  
so that essentially our balance sheet is just our asset and loan need to know  
47:34  
so is this this is is this still trading or is this  
47:38  
basically just when we're retired we're going to turn we're going to turn return  
47:41  
the yeah we're going to return everything  
47:43  
essentially okay  
47:46  
and then okay so that would that's correct  
47:50  
because that's now the coin liability from loan minus in  
47:54  
the money expired what would this be because shouldn't  
48:00  
that be i think b is right here it's the 5  
48:05  
million first round option  
48:09  
but maybe it should be 20 million right it's only based on the option here  
48:14  
we don't always get a warrant for the entire amount yeah no no it's only yeah  
48:19  
i know this is definitely a quarterly option  
48:22  
um okay so this is just going to be the  
48:26  
quantity of the next option that's always what it is right oh they did that  
48:30  
thing where they were doing quarterlys right they'd get the full the full loan  
48:33  
for the whole year and then they have the initial quarter which is a quarter  
48:38  
of the notional oh very striking  
48:42  
yes we strike every quarter yeah it was different with pith where we did  
48:45  
everything up front right well i don't think he i mean maybe  
48:50  
something is wrong but the liability in coin is because we are out  
48:54  
of the money and it's i don't think it shows as a  
48:58  
next cannot be 20 million yeah  
49:01  
no no because the national is five million  
49:04  
that's the only thing that was booked your first row is 20 so you still have  
49:09  
20 in inventory you know even if your liability is over five and  
49:14  
the option is a five you should have 15 basically in stock  
49:19  
is it wrong i would think there'd be 15 million  
49:24  
sitting on fire blocks yeah i think too  
49:28  
or on on a metamask maybe maybe nico has a meta mask that has 15 million  
49:35  
no all our inventory sits in these two  
49:38  
places yes i don't think if you have a so let's  
49:45  
just say if you do a you're expecting an annual loan right so you do you borrow  
49:49  
the 100 you buy the you borrow 20 million  
49:52  
and then you you have your first quarter with this but it's not really exactly it  
49:57  
would you be that's like five oh twenty yeah it's a fifth a fifth of the  
50:01  
amount so it doesn't really work out the quarters no no it's a it's a it's a  
50:05  
quarter it's a quarter of the 20 million loan  
50:08  
five and five well i guess yeah five and five and five yeah of course wow  
50:14  
i i do have a i have i have three kids one of which is  
50:17  
you know three months old so um  
50:22  
anyways yeah so okay so let's say you so you have now you have a warrant that's  
50:26  
covering a quarter of the notional you move  
50:29  
you meet you move 5 million of that to bitmark  
50:34  
and you sell some small amount through  
50:38  
manual trade to create some small synthetic  
50:43  
this is probably because generally we also repay a quarter of it monthly so  
50:48  
is this mean to be the repayment schedule  
50:53  
what so we we either what we do what they've  
50:57  
been doing is they've been taking an option right  
50:59  
for a quarter of it that they re-strike every every quarter then we either  
51:03  
exercise the option or repair a quarter of the loan  
51:06  
um so i don't know maybe we just need to look at what this is actually meant to  
51:10  
represent and maybe okay so each month we would or each quarter  
51:14  
those keys just say quarter they would either return the dollar equivalent of  
51:18  
the notional times the strike price or the 5 million exactly  
51:23  
long cat whatever the hell that is yeah  
51:28  
yeah yeah i think maybe  
51:31  
maybe we spend more time uh  
51:35  
i alan i think you need liability coin  
51:38  
and it should be 20 minus five yeah there should be there should be a  
51:42  
15 sitting somewhere as a liability not necessarily as an  
51:47  
inventory no as an asset no  
51:51  
you have your loan no we've got all our assets up here  
51:55  
okay oh right the loan is an asset that's  
51:58  
right because it's yeah okay because remember when we look at this we're  
52:01  
doing essentially the roll forward of where we where we where we started to  
52:05  
where we are um and then from there we  
52:08  
look at the p l walkers exactly in the same way and then  
52:12  
the the liability section i think is probably something we just need to  
52:15  
tailor because the liabilities from how it's dealt with  
52:18  
at pith is different to how it's dealt with at  
52:21  
the other dmm deals so maybe if we get the logic of  
52:30  
of what this should be or or how it's being designed and what  
52:33  
what the calculation metrics are we can we can figure out what we need to amend  
52:37  
for these details if it's a separate trigger because some of the deals are  
52:41  
different so if we look at asto asto is now an a  
52:45  
180 day contract with no option uh renewal  
52:49  
um it's just a strike one author um so i'll have a look at that deal as  
52:54  
well and see how that one is and then maybe send it to you guys and just we  
52:57  
can maybe discuss those these two again the logic of that uh  
53:04  
alan actually when we created the report with  
53:07  
doug was to have this line you know that  
53:11  
would be basically zero if you're in the money  
53:15  
on the one above that will basically take the value or in case of peace  
53:19  
if you have only one strike you will have 10 million dollar  
53:23  
or 17 on 16 you will have the dollar value  
53:27  
to exercise around for the neutral of them  
53:30  
yeah because i i saw it for another one i wanted to say lmr where that this was  
53:35  
done like uh like perfectly like so what it did is that right we either  
53:40  
we either gonna buy the coins um or we're gonna have it on hand so where it  
53:44  
was in the money it did the strike at the promotional  
53:48  
uh there but then maybe what we need to do is look at building in the full  
53:51  
liability line being this minus the fifth minus the 20 just  
53:55  
to make sure that we got it all in place i think that's it  
54:02  
but guys really appreciate everybody's time here thanks greg for joining if  
54:05  
you're still here what other action here uh  
54:11  
you and i you and i are gonna review uh long cat and alamar together um tomorrow  
54:16  
morning and then we just have a look and see what we're missing and then from  
54:20  
there we can just have a discussion with the guys to see what we need to tailor  
54:23  
for going forward yeah but we we know we have a mistake on jews  
54:27  
yeah it does mistake no position  
54:31  
there's also a mistake whatever the hell that is i mean  
54:35  
i don't think i mean you're showing a loss of at one  
54:38  
point it was showing a gain of or no loss of 63 trillion dollars yeah oh yes  
54:45  
oh juice also pulled up that same thing yeah  
54:49  
i mean it's right now it's showing a loss of 37 million which i'm sure is not  
54:53  
correct but i mean yeah because also i'm not sure how we  
54:56  
have a daily pnl if we don't hold anything or it's closed  
55:00  
i sorry that was a bit confused on that so like woo  
55:05  
it's probably a bad print like the the price comes in is zero or something like  
55:09  
that like maybe one of those exchanges is no  
55:12  
longer maybe was delisted i'm just guessing for a reason like  
55:16  
sometimes when you have a token you have a balance and then the the token is  
55:19  
delisted then you don't have a price and it'll show but  
55:24  
no we don't we we don't even have the token the whole deal stopped um  
55:29  
yeah one thing i know that's come up in a few  
55:33  
cases on that is um yeah for these tokens that just kind of  
55:38  
fall off the cliff um every now and then pollen will just have a really screwed  
55:42  
up price in the system for it yeah so when you see those like 64 million  
55:46  
dollar pnls that's often a pollen the other issue around whether or not  
55:52  
like the algo has a  
55:55  
balance or not like that's that's kind of  
55:58  
probably more algo specific um you know because if everything's closed out right  
56:04  
it's the algo only knows about its own trades  
56:08  
so if we had a balance and that balance was moved that algo doesn't know about  
56:12  
it it still thinks you know if it bought 100 or something  
56:16  
uh it still thinks it has a hundred of those things so there's some changes  
56:20  
we're making slowly but um to address some of those scenarios so we're not  
56:25  
using the algo published data anymore but  
56:29  
um yeah i mean that's that was something that was  
56:34  
that's in the works but moving a little slow  
56:39  
all right appreciate it well what i'm seeing it  
56:43  
might be i'm gonna have a look at another one or two is maybe we're still  
56:47  
pulling in the p l from the uni swap trades  
56:51  
because when i looked at that one it it looked that way that the p l was coming  
56:55  
from so maybe it's recomputing those trades  
56:58  
the whole time i'm not sure to be honest i'll need to spend time  
57:04  
yeah the unit swap that that's the manual stuff right alan  
57:10  
yes exactly yeah so that's that's that's like just a little ad hoc thing  
57:15  
that that i have but it's right it's basically taking that and calculating  
57:20  
the ongoing pnl so if there's a point at  
57:23  
which we should stop uh doing that then i just need somebody  
57:28  
to tell me there's nothing baked in for  
57:31  
that right now it's simply you know we bought this there's a  
57:34  
balance and it checks the current price against the price when it was bought  
57:38  
or sold oh okay okay okay got you appreciate it thanks greg thanks bill  
57:44  
thanks so yeah so do you agree also that i'm  
57:49  
missing the manual threads oh for long cat yes i want to have a  
57:54  
look at a few of the other other coins um  
57:57  
i'm pretty sure i don't think i love it i will have a look on that as well yeah  
58:02  
i think it's because i know for long cat i know it's  
58:05  
exactly that amount um but i might have a look at you know  
58:10  
if it's the uni swap trades as well as then if we have a look if it's like the  
58:14  
expiry cycles on the options see if that comes into play as well  
58:19  
okay so we do a follow-up next week or  
58:24  
yeah okay thank you but thanks guys i mean it was  
58:29  
great to understand because i looked at that report the first time and i was so  
58:33  
lost um i didn't have a look at pith so i  
58:36  
think pep obviously helps break it down a lot more um thank you guys for your  
58:40  
time and your patience appreciate it all right