  
Summary  
The video summarizes a manual reconciliation process for Chainlink (LINK) rewards and discusses potential system improvements with a third-party vendor, Tres.

Current Reconciliation Process:  
The speaker tracks on-chain data monthly for both the Ethereum (ETH) and Binance Smart Chain (BSC) networks using known addresses.  
The speaker extracts the quantity of LINK per transaction/hash and then gets a price from the XBTO portal to convert the amount into US dollars.  
The XBTO portal gets pricing by default from CoinMarketCap first; if unavailable, it uses CoinGecko, and then exchanges where the tokens are held, prioritizing the exchange with the most volume.  
The revenue booked is based on the LINK received in that month, not a calculation of the difference between the beginning and ending balance.  
The total Oracle rewards received (LINK quantity and USD equivalent) are a sum of both the ETH and BNB rewards.  
The process is very manual, relying on snapshots from the XBTO portal for historical balances since Fireblocks only provides the "as of today" balance.  
The current method makes it difficult to tell if they are making money, with the speaker resorting to a "sense check" for the ratio of gas burned to rewards.  
The price used for revenue calculation is the end-of-day price, not a minute-by-minute price. The month-end reconciliation uses the midnight UTC balance and rate from the previous month to the end of the current month.  
The gas fees (USDT, BNB, and ETH) are expensed outright when sent to the node, and no reconciliation is done on those balances.  
LINK Handling and Conversion:  
Rewards are received on both the BSC (Binance Chain) and Ether Chain (ERC20).  
Both BSC and ERC20 LINK are sent to Fireblocks, where they are still separate.  
When the two types of LINK are sent from Fireblocks to the Binance exchange, they are merged into one LINK asset.  
The end-of-life for the LINK is converting it to US dollars.  
Before converting the remainder to working capital (USDC), some of the LINK is sold and converted into USDT, BNB, and ETH to cover future network fees.  
Future Improvements and Vendors:  
The speaker and listener discuss using a vendor like Tres, which tracks beginning and ending balances, rewards, and has a "time capsule function" to view a wallet's balance on any given past date.  
Tres is appealing because they have a Fireblocks partnership and plug in directly.  
Tres will track activity on-chain, calculate P\&L, and consolidate data, helping to track the profit and loss on trading activities.  
They plan to explore improving the pricing model, potentially using a more granular price (down to the minute) from a provider like AmberData or by checking if the internal XBTO portal stores price data every five minutes.  
A goal for improvement is to get more granular on the gas spent each month to run better profitability analysis.  
They plan to schedule a call with Tres to discuss their product.

2:57  
/  
42:43  
Search transcript  
0:01  
i just want to make sure I'm presenting something that's correct this is  
0:04  
something Oracle's meeting okay great so essentially what I do here is I would  
0:08  
track all the onchain data that we receive for both networks on every month  
0:14  
so the way we I get there is I just track the known addresses that I have  
0:19  
which is basically two and I just split it into different chains so there's  
0:24  
Ether Scan and then there's BSC just to make sure I get everything okay and then  
0:31  
you're just looking at the wallets that are relevant to our right like not  
0:36  
Yeah there the known ones so if ever someone is doing a side project and did  
0:41  
not disclose to me that address we might have like a ton of link sitting  
0:45  
somewhere that no one's taking but right now um we we we know of to ending CF95  
0:52  
which uh for some reason it's no longer earning but it's no longer like taking a  
0:58  
ton of gas as well so it makes sense so I'm not sure what happened there it  
1:01  
might be they just stopped operating that node and then the D BD0A is the one  
1:07  
that's still operating okay and from there I just  
1:11  
extract all the data and from there the quantity per transaction per hash on the  
1:19  
blockchain mhm and I extract a price from our XBTO portal and then convert  
1:24  
that into a US dollar amount essentially okay and then is the price are you  
1:29  
pulling where does the XBTO portal pull that from exactly yes so I would I I  
1:34  
would just pull the all the prices per day because it it's to match the day  
1:40  
that it was received based on the blockchain okay cool so you counted the  
1:44  
day and then is it coming from like coin market cap or like coin gecko one the  
1:49  
rule on our portal is it it would by default get it from coin market f first  
1:55  
if it doesn't have it on Coin Market it would take it from Coin Gecko if there's  
2:00  
nothing on Coin Gecko as well it would take it from the exchanges where we have  
2:04  
the tokens if we have multiple exchanges it will take it from the exchange where  
2:10  
we have the most volume so that's like the hierarchy of how we get the pricing  
2:15  
but I'm pretty sure this is like a very uh market marketable uh token so it's  
2:21  
available in coin market i 100% guarantee okay cool we we may want to do  
2:25  
some type of like and this is across the board too like at some point doing like  
2:28  
a principal market there's different principal market tools that'll like look  
2:32  
at like the total volume across all exchanges then it'll pick for you  
2:36  
automatically like um what the most relevant principal market will be um and  
2:43  
that makes auditors happy but um yes but honestly like in terms of the actual  
2:48  
variance on a big token like chain link like you're not going to have much of a  
2:52  
variance between market yep it it will not so uh then the next part is me just  
2:58  
doing a pivot of all those raw extract and putting it into a more concise  
3:04  
display basically this would be if you read it uh the way you read it is in  
3:10  
February we received 4,429 link at an average price of  
3:16  
17.34 so our Oracle rewards was $81,000 and is that a sum of rewards  
3:23  
received on both ETH and BNB or is that just one of the Yes it's a sum okay it's  
3:29  
a sum of both and then from from here I would do my own recon which is also  
3:36  
manual which guys you could help me out cuz like it it would really really help  
3:43  
okay so for example if uh at the start of January um we'll uh so my recon is  
3:50  
basically I will also have to trust the what do you call this the portal so  
3:59  
in the portal it says I have 1,636 link so wait that would be my December h  
4:07  
sorry ending of January uh in my December it was zero cuz I clean it out  
4:13  
and then from here the the raw link data that this is the problem because I had  
4:18  
to pull it so there's the link raw data that I got from everything and then I  
4:23  
add it and then I will check anything that's been sold for gas so I would have  
4:29  
I would track it here and then compare it with the one that is in the portal  
4:33  
and then I roll it it's very manual because I don't have everything in the  
4:37  
back end got it and there was a number that you added to that formula what was  
4:40  
that at the end uh this one 200 oh that one then the one above it too ah okay so  
4:47  
200 is it's because it's still left here in So I moved  
4:53  
1,58 I think to Binance but since some were not sold so I just plus 200 so that  
4:59  
means the net of that was sold is 1358 okay i just had to to check all the  
5:05  
movements to get to those so it's it's very manual so like and then in here the  
5:11  
245 2435 I think that would be the beginning on Fireblocks  
5:17  
i think that's the beginning balance in Fireblocks yeah and then I would  
5:22  
do you and I'm sorry to keep jumping in um no no it's okay within Fireblocks do  
5:27  
you have the ability to go back and see whatever a balance is on any given day  
5:30  
or do you have to just also be here in the portal so  
5:37  
so the the the portal will so in inside the Firebox interface you'll only have  
5:41  
like the as of today balance so there's no way to go back in time firebox you  
5:46  
can't right the only way to the the only way for me to check is on relying on  
5:52  
these snapshots in XBTO portal so that's why if this portal  
5:57  
breaks it's it's a problem so then yeah the next part is so say I from January  
6:04  
16 I roll it over to Feb so essentially I'll take everything that has been moved  
6:11  
to this is a this I'm not sure how to automate this because there's a lot of  
6:15  
moving parts right there must be a clever way to do it i'm not clever  
6:19  
enough so I do it manually so I'm not either so we use a system for it yeah so  
6:25  
but there's no system in place so I had to do it manually for So in here uh I  
6:30  
think what I did is I just took a summary of all the Yeah essentially this  
6:35  
all the link that was moved and then I would track anything that was sold so  
6:44  
whatever was the beginning from the previous month plus whatever I received  
6:47  
in the there would be a difference because in here it's 38 and on my  
6:50  
summary here it's 44 uh the reason is because Steve you will know that's why I  
6:55  
hate it when we don't move everything out of that last impartial or a partial  
7:01  
exactly so so what what what this means is that we earn this much but we only  
7:07  
pulled this much at the end of Feb so that's that's why sum is still sitting  
7:12  
on that LGO address so that's why I would really prefer that we pull  
7:16  
everything at the end of one and if we do that because I've had to do it  
7:20  
manually like that before and um in order to determine your rewards for the  
7:24  
period as long as you pull it like right you know as close to like the end of the  
7:28  
month i don't know if you want to do UTC and get that specific or not but uh at  
7:33  
very least then if you've done a full withdraw you know by the time the the  
7:37  
end of the month comes up again then you've got like what you made that month  
7:41  
yes what you made that month is what you received so yeah that that was the  
7:45  
discrepancy here uh what I made that month was not what I was able to  
7:49  
withdraw uh I well I I checked the the onchain so I know that there is still  
7:54  
some left there so but in terms of rec reconciling what is actually in XBTI  
7:59  
wallet I only have to use the one that was received so what is the end on  
8:05  
January plus what what was pulled by Nico minus what I asked to be sold for  
8:10  
gas which I also like attach a screenshot of as my proof cuz I had to  
8:14  
recheck my own work right because Yeah no yeah so I had to recheck my own work  
8:19  
so then 2671 and then I checked the February so it matches okay so woo I'm  
8:24  
I'm okay again and then I do the same story i roll it over the following month  
8:29  
as the same beginning balance plus whatever is the oracle that was pulled  
8:34  
out and then well hopefully Yeah and then uh check everything that was sold  
8:39  
minus everything so zero zero uh portal is also 0.01 so So this is my recon just  
8:48  
to check that oh okay i'm accounting for all the link but as you can see it's so  
8:52  
manual if I have something someone does it for  
8:55  
me I just do the do the entry at the end of the month super happy yeah totally  
9:00  
and so just to give you like some of the conversation I've been having like a  
9:04  
vendor I've used in the past it's called like uh Tres and frankly there's a lot  
9:08  
there's there's a lot of vendors that do a lot of the same things so it's they're  
9:11  
kind of interchangeable but um they'll track like that beginning balance ending  
9:14  
balance and then um you'll also have like your rewards specific to the month  
9:19  
so like I would imagine those are the only things you need and then you can go  
9:21  
and check like against their balances but it's all pulling onchain data so  
9:26  
like it's uh you don't need to do like any of like the CSV exports unless you  
9:30  
want to to go and like uh check against what they're what they have there but  
9:35  
you know it's it's helpful to have a tool like that because they've got like  
9:38  
a time capsule function as well where like you can indicate you type in a date  
9:44  
uh and then it'll tell you like what the balance of a given wallet was on that  
9:48  
date so like if you wanted to go and check a Fireblocks wallet you could you  
9:51  
know um but that that's helpful i wasn't sure if we had anything that we were  
9:56  
doing so it's it's good to see no we we don't have Tres and I think I saw them  
9:59  
as well that they're saying a million Rs is lost on reconciling crypto onchain  
10:05  
data so hopefully they could help us out if their product is as good as I think  
10:11  
they it is then yeah cool and also they already have a Fireblocks partnership so  
10:16  
it plugs in directly to Fireblocks too mhm um but um could could you possibly  
10:22  
share that sheet like where does that live at the moment uh it lives on my own  
10:26  
folder so uh I I mean I could share I could share it i could put it on middle  
10:30  
office so and then from Yep let's see okay cool  
10:36  
um uh so I guess what time of the month do you usually do like conduct the  
10:42  
so uh ideally at the end of the month I should be able to uh we should be able  
10:47  
to do it because like the the data has been finalized at that point so like say  
10:51  
for April end of April technically by May  
10:55  
one we could hopefully generate it so I mean that's a timeline okay could we  
11:02  
maybe do that do that together like this this month and just so I can see what  
11:06  
you're doing real time yeah sure uh yeah I haven't done it yet for April so yeah  
11:10  
definitely we could do it oh okay cool sounds good so and that's ready to do  
11:15  
pretty much whenever right uh yep yeah pretty much whenever because like um I  
11:20  
have in timeline wise I have like three weeks so it's pretty long to to complete  
11:26  
my month end but if uh our improvements does uh like roll out quicker than I  
11:33  
anticipate so by hopefully day one I have the data and then I can just post  
11:37  
it so makes my month end really really fast yeah definitely and I I think the  
11:41  
goal could definitely be to like because the data is already where you need it um  
11:46  
and so as soon as that month end closes like we can have that either day of or  
11:50  
like maybe the day following or something yeah yep exactly cool um okay  
11:56  
well um should I create like a copy I guess um yeah so that's I mean that's  
12:02  
how I do my recon so I guess my question is how would financial operations do  
12:08  
their recon cuz like it's not that my process will be f has to be followed  
12:13  
right so it might be there's a better way to do it yeah well there's a lot of  
12:16  
like the logic in there that like does make sense but um I think it'll be like  
12:20  
a two-part question one is like short-term solution what do we do in the  
12:24  
interim before we like implement certain um improvements right and so obviously  
12:29  
like you got to like report for each month regardless of if we have the best  
12:32  
solution in place or not yet but yeah I already sent an email to Tres and gave  
12:38  
them some of the wallets and and bas I think I um sorry I need to follow up  
12:44  
with them um what I'll do is I'll put together  
12:47  
like uh a bit of a like a test with with them  
12:52  
where they get that information together and then we can look at the way that  
12:56  
they show that um and then from there like based on what they have and what  
13:00  
that offers uh we would then want to like build out additional process on top  
13:04  
of that just to make sure like you know if we don't want to fully trust in their  
13:08  
system and we still want to do like conduct some manual checks that that we  
13:12  
can do that um and then you know that will kind of inform what the process  
13:16  
looks like going forward yep yep sounds great yeah cuz Yeah  
13:22  
anyway yeah because whether there's a control in place or not I had to do a a  
13:26  
reporting so that's why I had to like even if it's very clunky I had to  
13:31  
prepare something yeah I I hear you um and and they obviously they ask the same  
13:37  
questions like "Okay where'd you get that number at what time of the month  
13:40  
are you doing this stuff?" Yes yeah so so basically this is also what I  
13:44  
provided to the auditors on how I I book the revenue it's just as we receive the  
13:51  
tokens I book the revenue so that's my approach got it so I know that you're  
13:57  
pulling the data on chain um for the revenue component with your  
14:01  
reconciliation um are you calculating basically rewards received to the to the  
14:07  
rewards addresses uh specifically like by tagging which  
14:13  
transactions are rewards within the month or are you backing into that  
14:17  
number based on the beginning and ending balance and the other factors so um  
14:22  
whatever was received for that month that is the revenue I book for that  
14:25  
month so I'm not Yeah I'm not doing like a balance from from today minus balance  
14:31  
from last month is the revenue for this month if that's got it okay cool yeah  
14:36  
that's the that's the way and then are are you pulling from the block explorers  
14:40  
or like because I saw your table like what where are you pulling those from  
14:42  
yeah block explorer so ether scan and BSC scan basically so I have I have the  
14:47  
link that so it opens up on the transaction history got it because one  
14:52  
thing we were seeing especially on like BSC scan is that there were a lot of  
14:57  
like tokens labeled link but then some of those were like BEP20 there were  
15:03  
other ones that were like ah yes so it it gets captured in there um but it  
15:10  
doesn't have like a value if it's still under BEP the good thing is if we pull  
15:15  
it to Fireblocks and send it to Binance they they automatically convert  
15:21  
this Ether Scan network link with the BSC scan and then they just merge it  
15:28  
into like one link in Binance so I mean that the swap happens like seamlessly so  
15:35  
to speak interesting so when you swap the token for are you saying when you  
15:40  
swap from Binance to ETH like the rewards received and that was another  
15:44  
question i'm glad we're bringing this up um because I know that you receive wards  
15:50  
rewards on like BRC or sorry BSC scan on Binance Chain sorry and then you're  
15:57  
also receiving wards on uh EVM yeah Ether Chain yeah or like an  
16:04  
ERC20 are we combining that before we move it from the hardware wallet into  
16:09  
Fireblocks so we we send it as a BSC chain and we  
16:16  
send it as an ERC20 chain into Fireblocks okay so we receive on both  
16:21  
chains the rewards right and then when we send it to Binance that's the time it  
16:26  
just merge it into like one link got it and is Binance conducting a bridge to do  
16:33  
that i'm not sure but hopefully they they do because so the the way we the  
16:39  
way we move the funds so essentially the the  
16:44  
end of life of the link is we convert it to US dollars right so so the way we do  
16:49  
it is we we receive the two chain uh links in power blocks we send it to  
16:56  
Binance and then it just merges into one link not sure if it's the ether or the  
17:02  
BSC that survives But like just looks one to me the same to me and then they  
17:08  
sell it and then it's and it's fine so I guess the swap happens at the back it's  
17:15  
the it's the note that you shared Diana right the Nico says "No I'm converting  
17:19  
it into proper BNB format there are two." And send it to Fireblocks as a BNB  
17:24  
link so so in Yeah sorry so I guess behind  
17:31  
the scenes that's what Nico's doing right nico is just moving the two  
17:35  
different types of uh um link on different networks into  
17:41  
Binance and it merges into one right so this is what it would look like  
17:46  
so what what we did is just so we are safe so there's like  
17:52  
uh there's like multiple versions of link now right and so there was in the  
17:57  
past there was this link we're no longer using it so we are only using the  
18:02  
Binance peg and then the Ethereum one so this is the currently the two links that  
18:07  
we're receiving so in order for us to like check it we we we just keep like  
18:12  
one link on each so that when Nico tries to withdraw he could check  
18:17  
which which chain which onchain link he can use to bridge it to send it to  
18:23  
Fireblocks so he'll send it here from the  
18:28  
here so So he actually sends both of those links and then he throws them both  
18:33  
in the links reward uh yes he Yeah he throws both into the Fireblocks and then  
18:38  
once we send it to Binance Binance it doesn't discriminate so it just merges  
18:44  
into one so like for this two here is still going to be two in Fireblocks but  
18:49  
when it goes to Binance it just like one link in here do we send  
18:57  
it so when you say when it goes to Binance are you saying Binance the  
19:01  
account on Fireblocks or Binance the exchange external from Fireblocks uh I  
19:06  
mean it it might be one and the same but for to for clarity it would be just like  
19:11  
withdrawing it and sending it to the exchange so like this sending it from  
19:15  
Fireblocks to Binance binance is linked binance is linked in  
19:20  
Fireblocks so okay we just transfer it easily like that okay and then the flow  
19:25  
because I know eventually we got to get back to like uh ETH Tether and I think  
19:29  
B\&B uh as like the the fuel that we or the  
19:34  
gas it pays taxes gas fees so are we exchanging directly from the link that  
19:41  
was sent to Binance into those three or are we converting it to cash first and  
19:46  
then with the cash buying those three okay so what we're doing is just so it  
19:50  
it's a sustainable operation so whatever the link rewards we have we take some  
19:56  
USDT BNB and ETH first to cover the future operations whatever is the  
20:01  
remainder we cash in and convert to working capital so once we send it to  
20:05  
Binance we have a dedicated sub account here hopefully I can find it called  
20:10  
there link rewards sub account so all of the link will eventually Okay so you see  
20:15  
here it's it's just one oh so it's the Ethereum blockchain that survives  
20:20  
well that's for Tether yeah that's for Tether but I'm not sure if there there  
20:24  
might be one that looks Yeah as long as that's the only one like that's Yeah  
20:26  
that's the only one so So essentially all the link will be parked on the  
20:31  
Binance hub account uh it might be I don't know Steve now who could like just  
20:37  
check oh okay we might need 20 more BNB 20 more 10 five ETH and 10,000 USDT to  
20:44  
cobble link pool network fees so he'll just say to George or Doug hey could you  
20:49  
sell some of the links convert it to BNB ETH and USDT the rest convert it to USDC  
20:56  
so we could use it for operations got it so yep i I mean on Binance I think you  
21:02  
could just do a sw a swap of link to BNB yep yep yep so that's that's the Are we  
21:09  
currently So um with the reconciliation because obviously like the amount of  
21:14  
USDT ETH and B\&B being burned each month is uh like we would probably chalk that  
21:19  
as like an expense uh yes so it's an expense are we are we currently uh like  
21:25  
reconciling that like based on the beginning balance and the amount burned  
21:28  
within the month and the remaining balance at the end of the month okay so  
21:30  
for that I don't do any reconciliations anymore so if ever I send it to the node  
21:35  
I just expense it outright so for example okay so in entirety yeah so when  
21:42  
we send something to the node then that's like for me burned burned tokens  
21:48  
forget about it it's not going to come back um what we just check is we we like  
21:54  
we get a feel about it like oh we haven't we haven't um top we haven't put  
22:01  
gas here for a while now but I I mean I know cuz I regularly check but the the  
22:07  
rewards also that not that high so that means the gas burned kind of coincides  
22:12  
with the rewards that we got if the burn is high like we we had a time when we're  
22:19  
burning 10 BNB per week but we we had astronomical rewards as well i think  
22:25  
there was a time where we're earning 3,000 link per chain so like 6,000 for a  
22:31  
month but we're also burning a ton of gas so I'm just doing a sense check but  
22:34  
not doing very granular recon okay well done yeah and that's one area that we  
22:40  
could probably um once we like build the system get a little bit more granular  
22:45  
with that way you can like start running analysis for the month on like Yeah what  
22:49  
what is your like burn toreward ratio you know yeah i mean we can't there's no  
22:53  
way to tell if we're making money or not right i mean I need that it's a it's a  
22:57  
sense like you said yeah so yeah my sense check is uh okay we're burning as  
23:03  
much as we are getting rewards and then that's why I'm always selling the  
23:08  
link for the gas and cashing in on the remainder so that means that's my  
23:14  
guarantee that it's not cannibalizing other negative yeah because like your  
23:18  
your link balance is growing at the end of the day yeah exactly so I'm always  
23:23  
cash positive as to the ratio of how profitable it is yeah yeah i mean it's  
23:29  
more profitable than the other business streams that I could say yeah yeah but  
23:33  
yeah the the I think Loic did an analysis of the gas fee consumption  
23:39  
versus the rewards that we're receiving yeah and that's like that gets more into  
23:44  
the weeds on like the tokconomics of like chain link and how it works exactly  
23:48  
that time you Yeah the time you would get there is the time you would do a  
23:52  
very good recon like that's the time you'll have you'll have some time to hey  
23:56  
are we doing great here like after you do the recalls yeah so totally well the  
24:01  
good news is like with the right systems like you just throw all these wallets in  
24:04  
and it runs all this for you so like you can you can hopefully like draw quicker  
24:09  
insights and like spend more time on like the analysis piece than the actual  
24:13  
like preparation you know yeah i mean yeah at 100% agree because we're we're  
24:18  
doing more complicated stuff than traditional finance it's not an  
24:23  
improvement so yeah and one of the reasons I like Tres out of the other  
24:27  
vendors is because like for I know this is not necessarily defi DeFi this is  
24:31  
more like just staking and rewards for like contributing to a validator but  
24:37  
they're they're really forward thinking with like they do like impermanent loss  
24:40  
and like liquidity pools on unis swap and they do like lots of that like more  
24:44  
complex accounting that they they take into consideration so like if we want to  
24:47  
grow into certain verticals like they're they're kind of uh nice because they've  
24:50  
already been trying to tackle those hardware questions too great okay that  
24:55  
that's it that's it on my side i'm keen to know on your side of the link reward  
25:00  
link recon yeah yeah i think the first thing that I would like to do is just um  
25:06  
take a look at your your sheet a little bit closer um and one thing that we were  
25:12  
running into cuz we ran the um like rewards on BSC scan and then also on ETH  
25:19  
scan and like uh the balances that we were pulling uh were were different and  
25:24  
um I I think it's just because we got to like hone in guys I got to jump i got to  
25:28  
jump real quick okay okay yes but yeah we we'll spend some time over the next  
25:33  
like week or two and then really um look at where we can kind of improve on some  
25:37  
of this stuff but uh the majority of the overhaul will definitely come when we um  
25:42  
start to look a little bit closer at uh a vendor that can help us kind of with  
25:46  
the reconciliation side but I think  
25:53  
you know at least at a glance like one of the first quick wins will be uh  
25:57  
getting more granular on the uh like gas spent each month across the three and  
26:04  
then we can start running like better profitability but um yeah we'll we'll  
26:09  
spend some time to look at it agreed yeah  
26:14  
um cool can you uh also share um view access aloo with uh me for that  
26:21  
spreadsheet no uh I'm going to drop it on the middle office oh okay awesome  
26:27  
great yeah we'll we'll be able to take a  
26:30  
better look and then so was Allan um doing any reconciliation himself  
26:37  
before he left i think he did check his uh gas fees or something but uh mostly I  
26:45  
I do my own recon for the for the link rewards so okay and then just to be  
26:52  
clear I want to make sure I understand like what would be most ideal like let's  
26:55  
say I build my system right that like it puts it all together each month and I'm  
26:59  
just giving you the accounting inputs for like so you would want reward you  
27:05  
want rewards specific to to chain by the like I would assume so for on BC and  
27:11  
then also on ETH um you'd want to know the burn and then I would imagine you  
27:18  
probably care about the opening and closing balance for each month or just  
27:21  
the month end balance so you can report that on like balance sheet in like uh  
27:27  
Yeah so yeah the the the income so we had the beginning balance right and then  
27:32  
the income would would come in based on the price that we receive it for that  
27:36  
particular day and then whatever would and then whatever we sold it gets out of  
27:40  
there if we do sell something right then we'll have a USD balance equivalent we  
27:45  
just compare it to the portal so any difference would be mark tom market so  
27:49  
ideally that would be my preferred way we we always reconcile the beginning so  
27:54  
it's like a quantity walk the beginning link plus minus anything that move  
27:59  
around versus the ending so it's always reconciled against our portals because  
28:04  
um well the portal does capture correct balances so yeah that was yeah a good  
28:09  
question I had is like because when we spoke with um uh why his name is  
28:15  
blanking me sorry um Greg Greg yeah uh on the portal like asking what parts of  
28:21  
it can we rely upon and everything and it just kind of seemed like uh there was  
28:25  
a lot of asterisks you know depending on what  
28:29  
we're looking at so good to know that so this is reliable like um is is he taking  
28:34  
us or let's see so the way that you explained it the portal it has like a  
28:40  
historical record of what it saw every day and it's it's linked up to  
28:46  
Fireblocks right so you're you're just going to a specific date of what  
28:49  
Fireblocks was showing on that date and the date that you're going to is like  
28:53  
the beginning of the month or the end of the month same thing yes so it it will  
28:57  
have a daily a daily snapshot of the balance per token per exchange per  
29:03  
wallet and then what I'll do is I'll take the snapshot from the end of last  
29:09  
month take whatever oracle rewards I got for this  
29:14  
month deduct any we sold for gas or we used for something else and then it  
29:20  
should match the quantity at the end of the current month i mean that's in  
29:24  
theory that should work i mean it's working for now so okay and um so if we  
29:30  
do go with like a Tres because they'll calculate the beginning balance um well  
29:35  
I keep saying beginning but it's just the end of the previous month but yeah  
29:38  
it's the same yeah yeah um but it like so they'll likely provide that  
29:44  
internally and as long as you're okay with that it would simplify things to  
29:49  
rely upon their beginning balance um and ending balance um same thing with like  
29:54  
the the pricing they have their own price that they we could do it either  
29:58  
way if we want to keep going with our pricing that we have internally we can  
30:02  
um but kind of like I was saying like and I I give Tres as the example but  
30:07  
like there's other systems we can use so a lot it'll be case specific but Tres as  
30:12  
an example like they'll they'll assign a price and you'll run your P\&L based on  
30:15  
whatever price they give you but they're they're doing a a principal market  
30:19  
analysis is that something that you would be interested in or would you  
30:22  
prefer to do what we have um so uh I guess the the problem with uh it's not a  
30:28  
problem with trusting trees is we'll we'll have to then change our like  
30:33  
valuation policy because then we're not we're not just following one source of  
30:38  
of valuation because that's kind of like an exemption now cuz in like for for me  
30:44  
the way I explained to my auditor okay so this is this is where we get our  
30:47  
valuation so if we now uh derive it from tres so I'll just say to the auditors  
30:53  
that hey so for this one we're going to use tres yeah I think it would be  
30:57  
important to be consistent across like whatever we decide like and maybe we go  
31:01  
with like an amber data that's purely pricing you know and they're they're  
31:04  
good with it oh ju just to share like if so again like I was on the pricing side  
31:10  
with like CBiz and if somebody came to us saying that like they use coin market  
31:15  
cap or coin gecko it's like a great but not the best like not the best way to do  
31:20  
it you know and that's just because of the and we can dive into like why coin  
31:25  
market cap or coin of the world are not like the first place to like rely and  
31:30  
depend upon but you know um uh so I if you're open to it I think it would be  
31:36  
good to just explore like going with a more like triedand-true like  
31:41  
pricing model you know and and that would very simply just be looking at  
31:47  
like principal market you've got companies that you can outsource that  
31:50  
process to and they'll just give you a price and then we can use that across  
31:54  
the business um and frankly an auditor like RSM is going to come back and say  
31:58  
that's more uh you know of a acceptable acceptable process than like Yeah yeah i  
32:06  
guess I guess they're not saying that then they're probably not as good of an  
32:09  
auditor to be honest like No no no they do check the the volume of the tokens  
32:14  
and then just check that okay the this token has the most volume on let's say  
32:19  
BitMart and then why are we and then coin market rate was not as close to the  
32:24  
BitMart rate as possible a fair market value is where you  
32:28  
could readily sell your token right so that means it's BitMart that we should  
32:33  
follow the price so we we had those discussions so I mean they're they're  
32:36  
good they're good so in the and I it's it would be an interesting  
32:41  
exercise as well for us to to switch on on the pricing that we we can follow cuz  
32:46  
like yeah coin market is is across the board but uh ideally for me a market  
32:52  
value is where you could actually sell your tokens so  
32:55  
if totally and it it depends on like who your audience  
33:00  
is as well like um we would have a higher standard for like public  
33:03  
companies that are regulated in the US versus like a private company in the US  
33:07  
that's not subject to the same standard you know um And uh for you know funds  
33:13  
that are like offshore frankly it will the day ever come that like we really  
33:17  
get held accountable for like not pulling like the pricing in a certain  
33:22  
way that is acceptable according to like US standard like probably not you know  
33:27  
but um always good to just like aim to have whatever is the most logical in  
33:32  
terms of obviously pricing or anywhere else that we're pulling data from uh  
33:36  
from like a transaction balance perspective or anything else yeah agree  
33:41  
a little you know um for Coin Market Cap or Coin Gecko like what time does it  
33:49  
slap on a price like well it's whatever time you're probably I think it's like  
33:53  
down to the hour so I think uh it's actually down to the minutes i think  
33:59  
it's between 5 to 15 minutes where we capture it and the portal actually  
34:03  
updates in between that few minute intervals so like say if you look at the  
34:08  
portal now it will have like a a stale a stale rate but like refresh it after 5  
34:14  
minutes it will update the because the the balance will also move as well as  
34:18  
the price so it it and then it captures the day the end of day balance and end  
34:26  
of day rate so that it it gets memorialized i think it's UTC midnight  
34:31  
UTC so if ever you go back to that day you get the balance at midnight UTC the  
34:37  
balance and the rate at midnight UTC nice but through the day it will change  
34:42  
yeah it's in the portal and if you want like say uh you go you want to go back  
34:47  
to May 10 at around 10:00 a.m utc the data is still there but you  
34:54  
cannot pull it on your own you need to ask Greg to get it for you  
34:59  
got it because that yeah that would be obviously on on is that something you're  
35:04  
asking him for a lot um it would be if there is like a big swing on a day and I  
35:10  
need to investigate something but for my purposes like end of day balance and uh  
35:16  
price works for whatever purpose I need got it uh what about the chain link  
35:21  
because like I think you're pulling rewards and then assigning a price based  
35:24  
on the time of the rewards received the the price I use is the price for the end  
35:28  
of the day i I don't want to I don't want to like kill myself getting to the  
35:33  
more the by minuteby minute press yeah um  
35:38  
Okay and then your monthly reconciliation it's just uh as of the  
35:44  
last uh day of the  
35:48  
month at 12 uh 12:00 uh midnight UTC right yes yeah 12 midnight UTC from  
35:56  
previous month to 12 midnight UTC end of the current month okay yeah gotcha how  
36:04  
uh helpful you think it would be to because and also with Greg pulling the  
36:10  
price data like does that come in the form of a  
36:13  
table that that you So that one we were able to automate so it would be like a  
36:18  
an end of month table of the price for all the days of the month for all the  
36:26  
tokens that we currently hold okay so it it would be a spreadsheet of that do you  
36:33  
think it'd be valuable because you know if you did like an amber data just as an  
36:36  
example like they'll give you pricing down to like a minute you know and then  
36:41  
if we're receiving rewards at like 1257 and 30 seconds or something um then  
36:46  
you just do like a round formula to like assign the price that's closest to it um  
36:51  
and then you have more granular like rewards data and like valuation of that  
36:56  
i mean I mean I'm I'm so happy if that could happen so because like right now  
37:00  
I'm only doing daily but if someone could automate and do that for me the  
37:05  
more accurate data I mean who am I who is going to  
37:11  
yeah so if if if we could do that and I we I just get a report for hey in in May  
37:18  
we received 3,000 link and this is the total USD equivalent of that and then  
37:24  
I'll say oh okay how did we get there I I go to a next tab and see oh this is  
37:28  
the calculation Yeah okay great then I could journal my  
37:32  
entry that way and then I'm done so if we could get to that granular data I'm  
37:39  
I'm happy like we're I'm for it yeah the the only challenge is is getting like  
37:43  
because you know most of these data providers you got to pay to play for  
37:47  
like the pricing like the pricing but once you have it you know then like I  
37:51  
can build you a formula in 10 minutes that will will tie out the price and sum  
37:56  
it all up um So I'll I'll note that and maybe that can be a potential place  
38:01  
where we improve on um just like our reporting but yeah but uh check with  
38:06  
Greg as well if they if they do keep the price every five minutes because then we  
38:11  
we basically have that yeah oh yeah if if it's if it's available then if and  
38:17  
already being housed internally then I can just add that to the list of like  
38:20  
you know requests for Greg too um yeah we're yeah we're we're just going to  
38:26  
refined the from an end of day pricing to uh every five minute pricing then  
38:31  
that should be I I'll add that to the chat with him on that just to see what  
38:36  
we have yep that should be there yeah okay well  
38:40  
well this was super helpful thanks for taking the time um and then did you add  
38:44  
that to the middle office uh uh I will add that after the call and then I'll  
38:47  
just message you guys do we have like a middle office project thingy channel i  
38:52  
think we have right uh we have the folder in drive i don't know like a  
38:57  
Slack channel like uh project middle office something something diana I I  
39:03  
don't think we do right now but I could create one or if you want to create one  
39:07  
right now that's fine no no okay i'm just going to like type your names and  
39:11  
then just say "Hey save it there." Yeah yeah okay that's fine  
39:17  
i'll create a Slack channel so we could just filter it mhm  
39:24  
awesome okay and then uh Aloo would you uh we're going to do like a a scheduled  
39:29  
call with with Tres would you care to join that yeah yep i mean if if there  
39:34  
the product is good we could as long as it's not super expensive cuz like  
39:38  
there's still that cost benefit that we have to do like if if we're if we have  
39:42  
like a daily price and then we convert it to an hourly and then they're going  
39:47  
to charge us 10 grand for that new analysis yeah yeah the way that they  
39:51  
would do it so it's like a full like service um so it's not just like you pay  
39:56  
for pricing and then you pay for this some pay for that normally it's like a  
39:59  
base amount uh for and and to be clear like we would use them more for like our  
40:05  
overarch arching like anything that's on chain we use it to reconcile um and so  
40:10  
that's where the primary benefit is they just happen to have pricing as well um  
40:14  
okay included with that um awesome that would be great uh question for that  
40:18  
interest like while we're here so if I say um when we instruct our traders to  
40:25  
like hey sell this this link reward this link tokens or BNB y I mean then T is  
40:33  
going to be able to capture those trade data right and give us a P\&L if like say  
40:38  
our trader sold 100 link for for a loss cuz like there  
40:44  
might be like they they put like a very wrong quote on on the sale so yeah  
40:49  
they'll give you a P\&L based on the price when you were entering in versus  
40:54  
when you're entering out um there might be a little bit of manual touch that we  
40:58  
need to do if we're going across wallets like you know uh and it sounds like we  
41:02  
are in this case but um yeah that's the whole point of them pulling in pricing  
41:06  
is they take the price they understand the taxable events they calculate your  
41:10  
P\&L and then um they kind of consolidate that um and then they've got like CSV  
41:16  
exports if you need to like drill into the data um to to figure out kind of  
41:22  
like our own calculations they've got like endless amounts of different ways  
41:26  
that you can extract reports and pull the data that's relevant and stuff too  
41:30  
so um if you can't immediately get an answer from like their online dashboard  
41:35  
that they have where you can like monitor that type of thing um you can  
41:38  
drill into the data yourself that they provide um but the short answer should  
41:44  
have put the short answer before the long answer but um is that um as long as  
41:50  
the activity is on chain they they track it and they'll run their analysis on it  
41:56  
okay great because uh yeah uh I think that that would also help on the trading  
42:01  
P\&L side when we are when we decide to like really um sell uh our firm assets  
42:08  
definitely and the one place I need to get I haven't used them for this in the  
42:11  
past is like if we're doing like more complex like options like activity or  
42:16  
just derivatives in general whether that's perpetual or futures and stuff  
42:19  
like that i don't know what their support level looks like for that yet  
42:22  
but u we can explore that y for other parts of the business yeah let's start  
42:26  
simple and then get there like yeah totally  
42:31  
uh cool i'll I'll add you to that so so you can join and we can chat with Victor  
42:36  
okay right all righty okay thanks J cheers appreciate it thank you bye