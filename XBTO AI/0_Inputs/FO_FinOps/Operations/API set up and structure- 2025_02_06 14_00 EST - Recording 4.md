  
Summary  
The video discusses testing two parts of an API setup and planning for a future migration to a new workspace.

API Testing:  
The first API test confirmed that the balance shows up in the portal for tracking.  
The second test involved the Fireblocks API to withdraw to OKX.  
The withdrawal process is described as a book entry on the exchange, moving funds from one sub-account to another, which is faster and carries less risk than a blockchain transaction.  
An error was received from the exchange during the second test. The speaker concluded the error was due to the name given to the OTC vault not matching the name on the exchange, and this would be the same issue for every API key.  
Troubleshooting and Future Plans:  
To fix the error, the speaker initially suggested that all connections needed to be redone, but later clarified that they only needed to amend the connections. However, ultimately, the speaker said they would not redo the connections immediately.  
The plan for the following week is to replicate the current setup on a brand new, blank workspace.  
The migration involves a one-time cleanup to limit risk by separating everything in the same workspace.  
The replication process will not require setting up Minotaur and Trading again, as these are internal systems. The speaker confirms that the internal Trading and Minotaur keys do not interact with Fireblocks or NAV, so they won't need to be redone.  
The replication will involve recreating every Fireblocks API key because the endpoint of where that API needs to go to is changing.  
Steps for New Workspace Setup:  
Create a vault for each fund, including a subscription vault and a redemption vault for each fund. The speaker notes that they previously had the subscription and redemption vaults mixed, but now they think it's better to have them separate.  
Name the vaults exactly as they are currently, such as "OKX Diamond Hands Subscription" or "OKX Diamond Hands Redemption".  
Create a Bitcoin wallet for funds like "Diamond Hands BTC".  
Update the new wallet address so NAV knows which address to look at for transaction reporting.  
Update the business development team because they will need the new addresses to whitelist in their contracts.  
Provide the new addresses to George and Paul on the stabilization team for their whitelist service for stablecoins for high-net-worth individuals.  
Reconnect all exchanges (Binance and OKX to start, then others later).  
Before starting the vault process, the speaker plans to contact Fireblocks to find out the correct process regarding disconnecting linked exchanges or if an exchange can be linked to two workspaces. The speaker anticipates that Fireblocks will say an exchange cannot be linked to two workspaces.  
API Key Types:

The speaker explains there are three sets of API keys for the fund:  
NAV Keys: Used by NAV to pull all transactions and history to compute the NAV. NAV only needs read keys to ingest data and should not have the ability to withdraw funds.  
Fireblocks Keys: These keys govern withdrawals and allow Fireblocks to perform withdrawals because Fireblocks is trusted with security.  
Internal Keys (Trading and Minotaur): These keys allow for trading via APIs and for pulling all data into internal systems to trade, maintain balance, and reconcile. These are not linked to Fireblocks.

29:25  
/  
29:26  
Search transcript  
0:00  
on the exchange and when it's verified on the exchange  
0:05  
that means you can actually move it otherwise we'll  
0:08  
say pending confirmation means it doesn't reach enough blockchain  
0:11  
confirmations so this test that we're going to do now  
0:15  
is two parts so the apis that we put in the portal have  
0:20  
been done so the api that we test is i think it's  
0:26  
i don't know it's one of them brings the balance either minutes or the trading  
0:30  
key so we're going to check that number one  
0:32  
that balance is showing up to the portal so we can track it  
0:51  
it might be your portal link  
0:55  
has expired i don't know there was something along  
0:58  
those lines that lewis was telling me so i've sent you a link  
1:02  
so here i'll just do my normal i've got a middle office  
1:12  
don't like change and see let's go fix off  
1:21  
okay x perfect you can see our balance shows up  
1:27  
there so  
1:32  
that's the first test api now we have the next test which is  
1:37  
the five locks api so we're gonna go okay x  
1:44  
there we go and we're going to withdraw it to okay x  
1:58  
let's just go exchange okay so i know cough 3 is part of um  
2:05  
og so we took components from ing this dog withdrawal  
2:18  
i'm just gonna show up on my phone so this is not a blockchain transaction so  
2:23  
there's generally a lot less risk associated with this transfer  
2:27  
because this transfer is just the book entry on the exchange  
2:31  
it's moving oh it's faster  
2:33  
moving it from one sub account to another yep  
2:43  
error received from exchange this is what i thought  
2:50  
so you know how uh  
2:54  
with that otc vault you gave it a name that wasn't the name on the exchange  
3:00  
so that is going to be the same for every one of these api keys  
3:06  
okay so now we have to troubleshoot  
3:13  
now we have to redo all the connections we just have to amend the connections  
3:20  
right no you have to redo everyone  
3:24  
yeah um but we're not going to redo that now  
3:28  
we'll leave it for now because the aim of next week is to replicate  
3:35  
what we have here on another workspace  
3:38  
oh are you serious okay  
3:45  
wow yeah so what we're going to do next week  
3:49  
is we're getting a brand new workspace set up  
3:52  
so it will be blank so we are going to need to  
3:56  
we might want to take some notes down now  
4:01  
okay um  
4:13  
you would only need to replicate fire blocks and the exchange right  
4:20  
yeah so we'd need to create sound default we're gonna have to create  
4:25  
a vault for each fund  
4:28  
a subscription vault for each fund a redemption vault from each fund  
4:38  
okay so that's we're going to create so we know how to create a vault we're  
4:41  
going to create a walls like that right we're going to name it exactly what  
4:45  
we've got a chair like x of diamond hands  
4:48  
subscription or xbox dominance redemption  
4:52  
we previously had it mixed so sub generated together we thought about this  
4:57  
and actually thought it's a lot better to actually have it separate  
5:01  
so we're going to need to do that then once we've done that we're going to need  
5:04  
to link all the exchanges uh by a firebox connection so that's  
5:13  
what i'm saying let's not redo the ok x one  
5:26  
uh we're gonna need to redo that anyway when we move to a new workspace right  
5:32  
um and this uh this cleanup is just a  
5:36  
one-time thing right yeah so once you've done that so essentially we're gonna  
5:41  
limit the risk right because now by having everything in the same workspace  
5:47  
we can have issues where one of the traders might move funds  
5:51  
um i don't need to res i don't need to set  
6:07  
up minotaur and trading again though right it's  
6:11  
literally just the vault  
6:14  
fire blocks in exchange so it's like  
6:18  
okay yeah so it's it's not yeah  
6:21  
but it's recreating every firebox api so it's recreating every one of  
6:26  
these all the funds so  
6:29  
yeah so maybe take some time  
6:33  
um what i would do is i would say set up all the fun say we okay we're going to  
6:36  
need to do diamond hands so say diamond handsome okay so we need to create three  
6:40  
volts and then for diamond hands btc we're  
6:43  
gonna need to create um  
6:49  
or bitcoin you're gonna need to create the bitcoin wallet after we've done that  
6:51  
right once we have done that  
7:00  
um once you've created the wallet so we've  
7:05  
created a new wallet we're gonna have to update now right for  
7:09  
the new  
7:13  
um for the new address so when we move everything over nav knows which address  
7:18  
to look at to report transactions um once we've done that then we kind of  
7:23  
sort it on the vault side of things right we've created an address we've  
7:26  
done all that after that we've got to update uh  
7:31  
the business dev team because they need to have new addresses  
7:36  
to whitelist in the contracts okay  
7:42  
and once we've done that there's a white club service that we do  
7:46  
for stables for high net worth individuals and save us so we're gonna  
7:50  
have to give this to stabilize team uh george and paul they're gonna need to  
7:53  
white listed on their site so when we do the white club service transaction shows  
7:57  
that it flows to a white listed address then we'll move on to the exchanges  
8:03  
and then once we and then we need to reconnect all those exchanges so we'll  
8:07  
do binance we'll do ok x to start  
8:12  
then we'll do finance um  
8:15  
and then we can do there a bit after that  
8:18  
and then we'll be good to go and then essentially when you look at it we'll  
8:21  
just have all the funds in one single workspace  
8:28  
but i'll be around to help out on this process  
8:33  
most time doing this okay  
8:38  
but if we break it down into small simple tasks it's super easy right  
8:45  
it's just going to be creating volts right we click create vault cool once  
8:48  
you've done that we click create address so what we can do to make our lives  
8:52  
easier is you can also do this little this little button here  
8:58  
export address and balances right so if we do that this is going to give us  
9:03  
a checklist of all the  
9:07  
uh vaults that we have  
9:10  
so that'll be our checklist and this will be like okay you need to create a  
9:13  
wallet in each one of these vaults playing the bank so then we're done  
9:16  
there right okay  
9:18  
so that gives us our first checklist right  
9:22  
now the only difference is that in this instance we're going to need to create  
9:26  
we're going to need to split out the redemptions and the subscription bolt so  
9:30  
it's just going to mean creating one more volt  
9:34  
and then essentially our vaults will be done then the exchanges is the api links  
9:39  
we've done that right we'll just need to go and recreate new  
9:43  
apis in all of these and then link it up here  
9:47  
but when once we're doing when we're starting on the vault i'm going to reach  
9:50  
out to five blocks and find out what the correct process is do we need to  
9:53  
disconnect all the linked exchanges first  
9:57  
or can we just or can we  
10:03  
have it linked to two workspaces i'm pretty sure they're going to say it  
10:05  
can't be linked to two workspaces so  
10:13  
so for all the funds that i've already set up i have existing apis for which i  
10:18  
haven't deleted yet um only because i'm holding on to it for a  
10:23  
little bit until like all checks out and the flows look fine  
10:27  
um however  
10:30  
do i need to can i reuse those apis or i need to create brand new ones which  
10:35  
means minotaur and trading will all change as well  
10:41  
okay let's let's discuss why we have the api  
10:45  
keys right now so the first api i keep trading a minute  
10:50  
all right that's an internal thing so that's nothing to do with fire blocks so  
10:53  
we won't need to redo those yeah  
10:57  
so there's no link to fire blocks here right so we don't need anything in that  
11:01  
regard it's only the fire box keys that we need to recreate  
11:07  
okay so at least it's not all four keys it's  
11:10  
just one key okay  
11:13  
so that's at least yeah all right the trading in the minotaur is  
11:18  
internal keys that we connect to our systems to trade  
11:22  
and small balance is the portal yeah the fire blocks  
11:27  
keys those govern withdrawals so those are think of it in all separate  
11:33  
systems so we we have three sets of api keys for the fund  
11:37  
we have one for nav and the purpose of nav is that they can  
11:41  
pull all the transactions and have a look at our history  
11:44  
to compute the nav okay so that's  
11:48  
that's that that's that's it right now what do they need nav only needs  
11:52  
read keys because they're not doing any trading  
11:56  
okay we definitely don't want them to have the ability to withdraw and steal  
11:59  
funds so you can have now just have read they  
12:03  
now all they do is they read they ingest data  
12:06  
okay fire blocks  
12:08  
withdrawal that's what we want fireblocks to do  
12:11  
because we trust firebox with our security  
12:14  
so firebox has a withdrawal feature to be able to withdraw  
12:17  
then the other set of keys is our internal keys so that we can trade via  
12:22  
the apis and we can pull all the data into our  
12:25  
systems to trade maintain balance to reconcile all that now those trading and  
12:31  
minotaur keys they don't interact with fire blocks  
12:34  
they don't interact with nav so we won't so those keys are good once our internal  
12:38  
stuff is done we're all happy we don't need to redo anything  
12:41  
those live in the portal fire block skis if we're changing  
12:47  
like the end point of where that api needs to go to  
12:51  
those are the ones we're going to recreate  
12:54  
does that give you a little bit more clarity on the types of keys and why we  
12:58  
have those keys yes  
13:01  
perfect do you have questions  
13:09  
if our fire blocks keys are changing it doesn't impact the  
13:19  
exchange like when you log into exchange and you're  
13:23  
okay never mind i gotcha  
13:27  
because it's usually the exchange that generates the api keys which then you  
13:31  
take the secret and key you plug it into fire blocks so it's  
13:37  
only the fire blocks keys that you need to amend  
13:41  
gotcha okay okay that's right right  
13:46  
yep yep okay okay  
13:53  
great i think conceptually it makes sense  
13:58  
um but i guess we'll walk through this next  
14:02  
week exactly exactly okay  
14:07  
cool okay  
14:12  
um let me see anything else for this chat  
14:18  
um okay great  
14:24  
so we pretty much conducted the test for um  
14:27  
a hundred dollars right um  
14:31  
do i need to do that for all of them or just like hold off until we move to the  
14:36  
new workspace well we can't do any what else do you  
14:41  
want to test um  
14:49  
because i can tell you now most likely this is not going to work to  
14:54  
any of that it's based on  
14:58  
what we did for the last one yeah the error  
15:05  
yeah i remember the error message  
15:08  
um so what is that let's go okay but i think it's i think it's that  
15:19  
naming thing yeah  
15:24  
that last field right on fire blocks where it's a sub account  
15:35  
yeah okay that's fine okay yep we can do it  
15:42  
trust me i've recreated hundreds of hundreds of keys so don't worry it will  
15:48  
come okay  
15:51  
thanks um  
15:54  
okay i think this is it so see you in the office on monday  
15:59  
are you off tomorrow i am off tomorrow  
16:03  
okay okay  
16:07  
okay all right have a good time  
16:09  
thank you thanks dana bye  
16:16  
um um  
17:19  
foreign foreign  
18:08  
okay um  
19:07  
okay foreign  
20:02  
um okay  
20:30  
okay um  
21:06  
is is  
22:18  
okay um  
22:58  
um bad  
23:50  
um here  
24:45  
what's on holy crap  
25:02  
what all right  
26:04  
right yeah mean like  
26:40  
fire events said that it was sent today  
26:54  
um um  
27:26  
um do you know where  
28:40  
okay thank you  
29:25  
you