The video demonstrates the process for reconciling the Net Asset Value (NAV) package with the XBTO portal's balance sheet data for the XCOV fund, specifically for the month ending July 31\. This process involves extracting the 20:00 UTC file from the XBTO portal, importing the data into a reconciliation workbook, and cleaning it up. The speaker highlights discrepancies and necessary manual adjustments, particularly regarding asset conversion to local currency and the handling of liabilities like fees that need to be manually updated in the portal. The ultimate goal is to ensure the portal data aligns with the NAV package and to identify any material differences that need to be raised with the fund administrator or for portal improvements.

The participants also discuss several suggested improvements to the portal to reduce manual work, such as a button to omit zero balances from the report extract, fixing the inconsistency in time stamps for manual versus exchange transactions, and adding an automated conversion feature to the base currency of a fund.

The final steps of the reconciliation include checking the Asset Under Management (AUM) calculation against the detailed equity schedule for subscriptions and redemptions, and summarizing all required portal updates for management fees, performance fees, and other liabilities.

---

**Full Transcript:**

**Speaker 1:** Is that recording the screen too, Diana?

**Diana Sung:** Yeah.

**Speaker 1:** Awesome. Okay. So, this is what you can also see then.

**Diana Sung:** Same. It's a little bit different, but I can see all those packages. I think it might just be a view that I have selected.

**Speaker 1:** Oh yeah. So we already received four out of six funds. Maybe they'll be sending the other two later.

So the first step is I just download everything. Download package. Then I'll have to save it in the package that we have here in XCOV 25\. And I just have to rename each one. Next is USD. Then the last one. Okay. Okay. So, we can select any of those, right? Okay. So that's the NAV package. And then the next thing is I have to extract the 20:00 UTC file. I just have to go to the XBTO portal then audit extracts. I'm not sure if Diana can also see this.

**Diana Sung:** Yeah, I'm logging on right now to see if I have the stuff. Yeah. Audit extract.

**Speaker 1:** I try to copy this and paste it here and then select XCOV only. I have to select the month end July 31\. Then change the end of the date to 20:00 UTC and export. Okay, so I have this format extracted of the balance sheet. Then I have to pull this workbook of mine. This is just a row forward. So I cleaned it up already. So this is 2025/7. It looks like this in June. So before I start everything, I have to clean it up. So the portal, there's no more data here. Same in here, so it's all zero. But the others I just retain because it's formula just with a formula linked to other tabs. Then the AUM I have to delete the MTD, change the date here. Then the sub I have to delete everything. Then this date is just linked to the check. So once I update this date, it will be automatically updated here. Then the summary I'll have to update it later. And the part is all cleaned up; just the header that I just leave it there.

**Diana Sung:** And where did you get the blank version? Did you create, did you make this blank or is there like a blank template somewhere?

**Speaker 1:** I cleaned it up, but you can also see it here in the templates.

**Diana Sung:** Oh, awesome. Okay, the ones without the numbers. Great. Okay.

**Diana Sung:** And what's the difference between that one and the ones above it? Why do we have different?

**Speaker 1:** It's almost the same, but I just use this because sometimes there are new accounts added. I update it every month. It depends if there's any additional account numbers for each of the fund.

**Diana Sung:** Got it. Okay. Where would you see those if you did have new ones for like this month, for example?

**Speaker 1:** The one that I just copied here, for example, in June. Because I prepared it before I started the June month, the mapping here is still from May. I have to update it every time. So July mapping is from the existing mapping of June.

**Diana Sung:** Plus any new ones though, right? I'm just wondering where the new ones would come from.

**Speaker 1:** From the portal because sometimes there's a balance and then sometimes there's none. So if there's no balance I don't include it in my mapping, but if there is anything maybe we can try one here if there's any new one. Okay. And then this one I have to close this June. So I have to start with the XCOV portal. Then I just need to pull everything here. I have to check if all of these headers are still in the new. I just need to clean up. So it's almost same except for the font is here. Yeah, I just need to rearrange. Okay. The fund name here, I mean I have my own naming, but this one is original so I don't follow this. The others are in blanks, so I just remove everything here. I just remap this one for the fund name because I cannot use it. Some are in blanks. Just delete it. And I think this one I don't need it.

**Diana Sung:** And sorry, this is from the portal download?

**Speaker 1:** The one that we extracted from the 20:00 UTC.

**Diana Sung:** Yep. Got it. Okay. Perfect.

**Speaker 1:** And then so fund name I have to leave it blank because I cannot use their file here. It's a little bit messy. So fund name. I need to assign this. Same conversion rate. You notice the Local Currency (LCY) balance is also added column. I just do add new column here. I just need from this to this, and then time stamp. I think we need to rearrange it.

**Diana Sung:** If we need to give Greg some input on how to make the report so you don't have to do this, we can chat with him.

**Speaker 1:** Yeah. Last time the one that I used for the columns it's the 24:00 UTC. When you follow this extraction from early balance sheet then I do extract then that's the format that I can see, but I think he added some extra rows that I don't need, and some others are in blanks. Maybe they can also clean it. Local as of. I have to check if the as of stamp is 8:00 p.m.

**Diana Sung:** What's the logic here? Why is there because if we selected 20:00 UTC in the portal and then it shows as of time stamp 8:00 p.m. Yeah. So 8:00 p.m. is 20:00 UTC, right? But why does it show stuff outside of that then? Like the 12:00 p.m. that you saw? Why would that be manual?

**Speaker 1:** This one they have to fix it. I think the code that they are using, you can see here 8:00 p.m. These are all Fireblocks and exchanges. See, it's all 8:00 p.m. But when you do the manual update, they don't follow the 8:00 p.m. I think it's the same, but they didn't update this as of stamp. You see, they're updating here.

**Diana Sung:** Just a question on these manuals. Is 12:00 a.m. here actually, what's the nature of a manual transaction here? That's something that we entered into the portal, right?

**Speaker 1:** Yeah. Like the cash, the fees, subscription. It's not derived by exchanges.

**Diana Sung:** What I'm trying to get at is should these manuals be included as an entry? It depends on the nature of the entry, but is that a 20:00 UTC thing or should they be included?

**Speaker 1:** Yeah, I remember last time when I checked it's also 12 something here. I think what happened is if it's manual, they just use the 12:01 because it doesn't change every time. I mean, every minute or every hour, it doesn't change. So 8:00 p.m. balance is same with the 12:01 a.m. which is the first minute or second of the day.

**Diana Sung:** Okay. So, from pulling this in to your sheet that you're using, we should include these, and we can just disregard that it says 12:00 a.m. versus 8:00 p.m.?

**Speaker 1:** Yeah. As long as none in here is exchanges because I have to check if only manual because that's their logic as per Greg that if it's manual it doesn't usually follow the 8:00 p.m.

**Diana Sung:** Can you clear the filter and just, if it's Fireblocks or Exchange it should be 8:00 p.m. So if it's Exchange or Fireblocks and it's not 8:00 p.m. then that's the issue we can raise it to Greg. Okay. So can you just clear the whole filter altogether, and then I just want to see anything not 8:00 p.m. in column N, and then just a quick check. So just unselect 8:00 p.m. Okay, cool. So yeah, those are all just manual. I just wanted to make sure that there wasn't any non-8:00 p.m. stuff that wasn't manual.

**Speaker 1:** Yeah. So that's the only check that we need to do here for the as of. It should be only manual.

**Diana Sung:** Got it. Okay. Cool. And then when you extracted this from the portal, did you specify the individual fund or is this just everything in XCOV?

**Speaker 1:** Everything. I can only select the legal entity. It only allows me to select just the XCOV, but not per fund, like here XCOV only. It includes all funds here.

**Diana Sung:** But that's fine, right? Because we can just filter it.

**Speaker 1:** Yeah. So I'm just filtering it and assigning it here for each of the fund. Then I have to deselect or remove the ones without the balances because we don't need it.

**Diana Sung:** Do you have to remove those?

**Speaker 1:** I just remove it because that means if it's not there, that means it's zero out. So I don't have to check one by one of those. If there's a scenario that the NAV has it, then it's not in my reconciliation, that means it's zero. That means I have to raise it to Greg. But for efficiency, I just remove all for zero. Then I can save this. I can copy everything here.

**Diana Sung:** What we could do probably is just have a button that says omit zero balances. Yeah, basically remove any zero balance so that you only get this report for Greg.

**Speaker 1:** It's all captured. Okay. And then I have to just use my mapping in the other.

**Diana Sung:** Nice. Okay, that's what you're doing.

**Speaker 1:** So if it's N/A it means I didn't have it in the previous month. And that's how you... Yeah. But actually the balance is zero here. That's fine. Then this one it has, but it says Trend ETH and this one is Trend USD. So I can just put it here. I can remove this extra line. Then A to Z, so it's now in order. Then for all Original and USD, I can just follow whatever is in here. Balance in USD.

**Diana Sung:** I'm sorry, what was the LCY? What did that stand for again?

**Speaker 1:** Local Currency balance. For example, if it's original you're using USD, it's here for the checking. Then BTC, I need only to convert all of the accounts in BTC. Then ETH for ETH, and so as you can notice here XCOV Original it has different currencies. So I need to convert each of this just to their local currency.

**Diana Sung:** Which would be, sorry, balance in currency times the conversion rate.

**Speaker 1:** Yeah. Which is they all have it here. So I don't have to re-compute. I just follow this balance in USD. But for the others, for example, BTC, so I have to...

**Diana Sung:** Why are you doing it specific to the funds? Because couldn't you just say the balance in? Your number is always going to be in column K anyways, right?

**Speaker 1:** No because, for example, here BTC you only have balance in USD but you don't have balance in BTC. So you have to...

**Diana Sung:** Oh, I see.

**Speaker 1:** Each of this here. And where did you get the lock from? From this one because you see there's ETH here. It's easier if, for example, all of these are in BTC, then I can simply copy this numbers, but it's not consistent for each. So I have to get the rate then have it converted from USD to BTC. That's the formula.

**Diana Sung:** There's one BTC that's 115,380.

**Speaker 1:** You don't follow that one because that's manual. This rate is from the 12:00 a.m. So, you have to select the ones with 8:00 p.m.

**Diana Sung:** Hold on. So, DHBTC, see how there's a bunch of them in the fund and there's like USD, BTC, USD, ETH, USDT. In column L, is that denoted in BTC?

**Speaker 1:** Yeah. USD. Okay. BTC.

**Diana Sung:** Is it the same for ETH? Like the first ETH line that you see?

**Speaker 1:** Yeah. For example, for ETH, I just have to drag this all of the...

**Diana Sung:** So, column, row 13, sorry. So, in this case, the currency is ETH, but it's in DHBTC. The conversion rate from ETH to USD is 37, but you need to know how much BTC worth of ETH that is, right? So is it like a double conversion where you're going from the total amount of ETH times ETH price gives you USD value and then USD value times the Bitcoin rate gives you the amount in Bitcoin?

**Speaker 1:** Yeah, that's right.

**Diana Sung:** So how did you get that formula wise?

**Speaker 1:** This one is here because this is the conversion of USD, so I have to convert it to BTC. So I use this again.

**Diana Sung:** Got it. Okay. So this is basically just taking the value in the currency that you need like denoted in BTC. What's the total BTC for the fund?

**Speaker 1:** Yeah, that's right. Using the USD conversion rate and also the Bitcoin to USD rate, just to be consistent on the numbers here on the currencies.

**Diana Sung:** Got it. Does that make sense, Diana?

**Diana Sung:** Cool. Can't Greg do something like this?

**Speaker 1:** I'm not sure. Yeah, it's like maybe. But at this point it's like, yeah, we're doing some number conversions.

**Diana Sung:** He probably, I'm sure he could. Yeah, he's got the rate already. You know, it's like the automated stuff. He's already got the rate that he's supposed to use. I would agree. So maybe we have a conversation, or if we just add it to the process improvements call. One would be a button that omits zero balance from the report extract. Two would be the manual conversion of, sorry, the manual ads being 12:00 versus 8:00 p.m. And then this would be like number three where we have a converted to the base currency specific. Exactly. Like is there a way to set a base currency in the portal so that it knows what number it's supposed to spit out?

**Speaker 1:** Their balance sheet was calculated based on local currency. So yes, probably they can.

**Diana Sung:** Yeah, we can just chat with them on the process improvements call.

**Speaker 1:** Their AUM, like here, this one is in USD but this one is in BTC. It's all in currency. Okay. So we have it there and then because my formula here I need to change all the liabilities. For now their liability is absolute using the absolute value, so I need to change this to negative.

**Diana Sung:** That's probably one we could have him fix too. What would be an example of a liability that is on this list?

**Speaker 1:** Fees, the XCOV fees. For liabilities, for all management fees, performance fees.

**Diana Sung:** But don't we have to calculate that after we get all the final numbers for this month?

**Speaker 1:** Yeah.

**Diana Sung:** So, how do we have the fee number if we haven't calculated that yet?

**Speaker 1:** This is from last month.

**Diana Sung:** Okay. So, does that liability line go away if we actually pay it?

**Speaker 1:** Probably one of it is. Maybe they have due from/due to affiliates. These are just due to/due from trade payables due to/due from affiliates. So whatever we have last month it just follows unless we make any change.

**Diana Sung:** But so just talking about these for a second, if we had this amount due to affiliates and then let's say that we actually paid that amount, this would go away automatically in the, when we manually adjust that in the portal, right? And then it no longer shows up here.

**Speaker 1:** Yeah, once we pay it. But for the due to/due from usually we accumulate it and then it depends on when we can pay it, but it's not monthly. For example, when we borrow some gas, for example, Trend, we need some gas for one. So if we borrow it from XBTOI, then we have to record it here. Unless we pay it back, then we can make it zero.

**Diana Sung:** Got it. Okay. And who's entering these types of things into the portal? Is that you or Aloo or both?

**Speaker 1:** Any of us. Sometimes it's me, sometimes it's Aloo.

**Diana Sung:** And what time in the month would that typically, like trade payable, that first one?

**Speaker 1:** Trade payables, I think this one is probably related to the admin fees. I have to check. Usually there is some legal fees. Remember the legal fees, the Walkers, the other legal fees, and then the admin fees. Sometimes it's not paid timely, so they have to record it as trade payables. Because the DHBTC is above 10 AUM, so they have to recognize their own expense and payable. Usually this is the trade payables that they have. The others there's no trade payables because some are being shouldered by XBTOI. But for the due to/due from it is in a different scenario. Like here I can remember this one is just gas only that we borrowed from XBTOI. The others probably is the initial cash. I think this one is the initial cash, and this one I can't remember what this seven is.

**Diana Sung:** Okay, that's one that maybe we'll spend some more time with Aloo on this one too, and just make sure that we fully understand the initial incurring of the liability and then also the process when we pay those down, both from a portal perspective and then how that flows into this report. Okay.

**Speaker 1:** We have all the numbers here that I have to... I make some changes here sometimes. So the original numbers I just copy it here. Export from Mobile. So if I made any change here then I forgot what's the original number, then I just have to go here.

**Diana Sung:** Sorry. So for this new sheet for July, have you already taken the extract from Greg's file and added it here? This you have, right?

**Speaker 1:** Last time it's Greg who exported, but now we can export in the mobile. This is the one. This is the same with what Greg is manually exporting last time.

**Diana Sung:** Okay. Right. But my question, so we pulled this export here, we made sure it was going to be in a good format, and then we were going to add it to that sheet. But have you added it yet or is this all data from last month that you're looking at?

**Speaker 1:** No, this is July. This is already July.

**Diana Sung:** So you already copied that, pasted it in. Okay, cool.

**Speaker 1:** This one is July.

**Diana Sung:** Yep. No, I know what this is, but I'm just making sure this reflects in the other sheet.

**Speaker 1:** Yeah. I just copied it. This one.

**Diana Sung:** Okay, got it. Okay, so the columns QRS, those come in with Greg's sheet.

**Speaker 1:** R is from Greg's. Then S is mine. Local currency, it doesn't have it. This is from Greg, and the local currency I just follow here.

**Diana Sung:** Got it. I think it was just the two BTC funds that your local currency you had to manually calculate, right? For the local balance column, you only had to calculate Diamond Hands BTC and Trend BTC yourself, right? Everything else was imported over.

**Speaker 1:** Also ETH. The ones that are not in USD. Yeah, just changing it. I just change it to negative and then it will flow in here. So I have my initial calculation of AUM per fund. So once I finish that step, once I have all of this here, LCY and the fund assignment, then I can simply get here the AUM.

**Diana Sung:** Where is that sum? Is it summing the local currency?

**Speaker 1:** Yeah. For example, here DHBTC, this is in BTC 589\. So we have to go here. If you want to double check DHBTC...

**Diana Sung:** It's saying sum if column F name and column F matches what you have indicated in the first column A over on the other sheet and if so output column L. Got it. Okay. Sum of column L. Right. Okay.

**Speaker 1:** Then I have to go here, the financial reports that they have in Excel, and I have to go to the account statements. My expectation for SOL is 16,000. What do they have in here? 16 also. I copy-paste. I take a screenshot. You can paste it here below. SOL is 16\. You have here only you have to 16,888.98. Or maybe if you want to be accurate you just simply copy this, so you can copy up to the last decimal. So in here there's a difference of how much is it? 59 something. SOL.

**Diana Sung:** SOL. Okay. Yeah.

**Speaker 1:** Yeah. So now you need to go back here then filter again. SOL. So probably there's a missing fund fees here. So you need to go back and close this.

**Diana Sung:** So right now though we've got a difference between NAV and the portal. Do you typically investigate portal side first to say like...

**Speaker 1:** I have to check first if all in all of here, I mean all the mobile accounts, is in NAV or all the NAV accounts is in Mobile. So I have to compare. This is the step that I need to compare each account.

**Diana Sung:** Got it. Okay.

**Speaker 1:** If any of this is missing then I need to add it. If any of this is different in balance then I have to put the balance in NAV or make some notes there. So here first we can go to balance sheet. Here there's a management fees as expected and the performance fees. There's no. So what happened if there's no management fee in the portal? Was that because we didn't enter it? No, because we paid last month. So the balance last month is now zero. So the approval for this month we need to add it in the portal. That's why we usually do update in the portal monthly because we don't know the rates, right? The fees. So we need to follow there. So I have to add here two lines. Maybe I can open. It's easier if I can open the... This is the mobile update. Usually I have here the account ID so I don't need to spend time to search in the mobile portal the account ID because this will be the same. I just need to copy the account and then follow for now what they have, but later on I have to check if it's reasonable amounts. Then it should be negative. So is this 175? You went out of that one because it 8:00 p.m. versus 12:00 a.m. Here I put here to change or update the amount. That means meaning in portal, right?

**Diana Sung:** Yeah. In portal. I have to update this. I need to include it next month. Got it. That makes, that was my next question. If we just find it here but we don't track it up in the portal, then it's going to be wrong for next month too.

**Speaker 1:** Yeah. So here I put just the summary of all the accounts that we need to update in the portal.

**Diana Sung:** Got it. Okay.

**Speaker 1:** We have this one and then let's see what's the amount. So it now comes to 33\. Nice lesser. So it's now immaterial because it's like $57 decimal rounding up.

**Diana Sung:** Would you ever have a situation where the portal is right and NAV was not?

**Speaker 1:** I don't. Usually it's the portal who's incorrect. Usually it's us who forgot to update the portal or the portal is not getting the amount in the exchange because we missed to connect the API. What else? So in here these are the exchanges. We have cash here. The cash. So next thing I need to check is the cash. The cash in the XCOV. How much do they have? We can also check 28\. They don't have cash. So we need to go here in the crypto notebook. I just check if there's any cash here but there's none. If there's a cash then I have to go to BCB to check, but for here there's no cash so I have to go on with the crypto notebook. Crypto notebook has the exchanges balance.

**Diana Sung:** If there was cash in BCB that would, you're saying that would by default always show in the portal?

**Speaker 1:** Sometimes it has, but the portal is not directly connected to the BCB. So usually the NAV is correct because they usually know, because they have the access to the BCB, but the portal doesn't have direct connection to the BCB. But after that, for example, the mobile has 10,000, then the NAV, for example, has the 20,000. Then I have to double check in the BCB what's the correct amount. Then I have to update it here, same what I did here. I just add some lines or change the amount if there's any cash in SOL.

**Diana Sung:** How is NAV able to connect to BCB and we're not?

**Speaker 1:** They have the access. I think BCB doesn't have APIs. I don't know how, but I know they have the login credentials so they can easily check it every month.

**Diana Sung:** Okay. Got it. Maybe that could be something because it's supposed to be in the portal. If there's no API we can ask Greg or Pierre with the access and just give them the credentials. Exactly.

**Speaker 1:** For example, this one 507\. So same, right? I usually use the...

**Diana Sung:** Sorry, that wasn't the cash line though, right? You're looking at SOL balance now.

**Speaker 1:** Yeah, it's all in the exchange. Binance and Deribit Fireblocks. Those three we can find it here in the crypto notebook. You can find it here.

**Diana Sung:** Got it. And then so you were in cash, now you're on the crypto side. And then you're just confirming NAV to portal with what we have crypto-wise.

**Speaker 1:** Yeah. I just need to highlight this, for example. This one is a little bit offline. I just have to copy this number here. USDT, right? USDT Binance. We only have two accounts, SOL and USDT. SOL and USDT. But the amount here is just a little different. I can easily paste it here. And the difference in here is a small amount. Then 0.003. This one is BTC. I'm now in the Deribit. 0.03 is correct. 12.26. 12.26, 27 is a little bit too... SOL 153.84, same. 46, same. 104, same.

**Diana Sung:** Blue is just indicating a difference, right?

**Speaker 1:** Yeah. Only two have a difference.

**Diana Sung:** Okay. How much is it? It's really small for... Yeah, it's a small amount. I would say even immaterial, right? For row 58\.

**Speaker 1:** Yeah, it's immaterial. But this is the one that I usually get the difference, the USDT Binance, but I don't know how to check it after the mobile checking because we don't have. Remember Diana, I asked you the 20:00 UTC if we can extract it in the Binance, but it doesn't allow us. So, we don't have the time. We can extract July 31, but it's 24:00 UTC. So now we don't know which is the mobile number. This is the NAV number. So we're stuck on that.

**Diana Sung:** Yeah. But that's like $10, you know. If it was a bigger number...

**Speaker 1:** Small, but if it becomes big, then that's a little bit an issue.

**Diana Sung:** We should be able to do, if we really wanted to we could do a blockchain roll where we calculate the balance of the, well I mean so there's a couple things we could check. Binance, the exchange should publish balances per account per asset by the hour. We just need to make sure that that's accessible in the portal. This was a conversation that I had with Pierre, just basically asking, "Hey, can you provide balances by the hour as opposed to by every 24-hour interval?" For everything everywhere.

**Speaker 1:** I think they can have it now here, but you have to export one by one. And it's per hour. They don't have that consolidated report that we can show in just one Excel per minute.

**Diana Sung:** You only need 20:00, right? Right there. So, couldn't you just export this and then pull the balance of that?

**Speaker 1:** No, it's Binance that doesn't have the 20:00 UTC.

**Diana Sung:** Like when you pull a report, hourly balance sheet from the exchange though, they should at least provide it by the hour.

**Speaker 1:** They don't. I tried pulling it for Darlene before and it was only 24:00.

**Diana Sung:** That's from the UI though. I mean like if we were...

**Speaker 1:** I see.

**Diana Sung:** The API, right?

**Speaker 1:** Yeah.

**Diana Sung:** Isn't it? This one is the API. It should be. I'm wondering why this isn't sufficient. Like if you were to pull that right now, would that not give you the...

**Speaker 1:** This is the one that we use now.

**Diana Sung:** It's still off though, right?

**Speaker 1:** Yeah, it's off.

**Diana Sung:** To me, at that point it depends on what time NAV pulled that balance for because they have access to the same outputs from the exchange. You know

**Speaker 1:** They also use the 20:00 UTC because what is this? The others.

**Diana Sung:** It really shouldn't be different then. If it's the same source, same time, what's going on there, you know?

**Speaker 1:** I'm not sure who's correct in... Okay.

**Diana Sung:** Well, those are small, to the point that I don't think we necessarily need to investigate those in particular, but maybe we'll dive into this further if it becomes more material than like a hundred bucks worth of something, you know.

**Speaker 1:** The concern is, for example, the audit. We will give them the December 20:00 UTC. So how can we provide them the balance if the Binance cannot provide it for us?

**Diana Sung:** They can though. They can.

**Speaker 1:** Last time they asked it from Diana, right, the balances.

**Diana Sung:** Yeah. We point them at the self-served portal in Mobile and we say this is where it came from. Then we explain to them here's the API that pulls the balance for every exchange every hour, and then they would have to get...

**Speaker 1:** I think what they need is the PDF from the Binance.

**Diana Sung:** If they're going to be choosy over a PDF from the exchange versus an API, then I'll make the argument with them that the PDF doesn't work and they need to go API. If they're not comfortable with an API over the UI, then they need to become a more accredited auditor, because you should never use the UI over an API.

**Speaker 1:** Yeah. Okay. If you can explain it. Yeah, because I think it's one of their issues again.

**Diana Sung:** That's just them being stupid.

**Speaker 1:** Okay. What else is here? Due to affiliates. I have to check the due to affiliates. Due to affiliates, I think it's still the same 7.38. So, we can just have it as is. The remaining I just... the zero. Every bit 0.01. I don't think so.

**Diana Sung:** So you have to do this really for every, oh no. This is all the funds, right? But you have to do one fund at a time though.

**Speaker 1:** Yeah. One fund at a time.

**Diana Sung:** Okay. Are you doing this as soon as they come in so that it's not like...?

**Speaker 1:** It depends if I have other accounting stuff that's going on, but if it's due then I have to hurry up and make it. It depends. Usually when they finish it, if they provide it second day, then I can start as early as the second day if I don't have any other accounting stuff. If there is, then I can move it to the next day, and when it is complete for the funds.

**Diana Sung:** Okay.

**Speaker 1:** Now, check. It's only 33 that's missing.

**Diana Sung:** Nice. And that's $57 worth, right?

**Speaker 1:** Yeah. $57. So I can just put here material or something. Main difference caused by Binance, something like that. And then AUM. AUM SOL, I have to check. I can close this now. I have to go to the main report. I go to the detailed equity schedule and then check how much is the MTD. Net MTD is here. You can see there is a different MTD. But Savoy is Class A. So there's some exception. Same with Carl and Gabriel. We can only select those with Class B. Class B. From here, it's from here up to here. But the first one is LGO. So, usually you select the first one. How much is for LGO? I just copied this 4.56. This is also 4.56. But Sookime and ASIC, they just subscribe late in the year. So, I don't use that. This is the one that you place it here.

**Diana Sung:** How do you know that they subscribe late? Just from memory or?

**Speaker 1:** Sometimes I remember, but sometimes if I can't remember then I go here, capital history. See, LGO first subscription is in 2024\. But Sookime, they're late, just in February 2025\. I put here notes. These are the first one for the same. It's easier for me to remember it. This is the one. Once I complete all of the funds, then I just copy this. You remember the tracker that they have in? Once I complete those, these are the ones that I posted. It's also formula driven from each of this stuff here. The price that I use is the one that I also use in the local currency. Once I'm done, then the sub/red this portion I have to check it in their activity tracker. If there's any SOL in July, it is ongoing. We don't have July here. We only have DHBTC, ETH BTC July. It's not. Oxygen, is it July? Yeah, but it's not. Let me filter this trend. I cannot filter. But yeah, this is Trend USD, BTC, BTC. This one is transfer in July, but this one is June redemption because they follow the date here of the actual transfer. So July transfer July 1 is June so I don't use that. Only they have one, two, three, but it's all in, not in Trend. So I don't have to check. But if ever, for example, I'm reviewing the Trend BTC, then I have to check if this two subscription was recorded. You can check it in here in detailed equity schedule. There should be a beginning additions here. That's the one that I compare in my report in this section. I usually do some summary here because if there's any redemption here, for example, the Trend USD we have redemption. I have to add it here. Only those with redemptions and subscriptions that I need to double check also here. They should reflect in additions and redemptions the amounts that should be same with what we had in the activity tracker. That's the only thing that I need to do with the subscription redemption. And then portal update. So I just make a summary of all those in color. I can copy this and paste it here. Then as I review the other funds, then I can add on the list. Then MIF. This is just a summary of... I have to go to here. Wait for the detailed so I can finish detailed. For the detailed, I have to check if the ending balance for this, for example, because these are all post-hard posted. So beginning plus additions or subscriptions plus their net income and their deductions. My expectation is this. I usually add here check, then minus all of this. If it's zero that means the calculation is correct. Then all of this, the ending balance I have to check each one of this. For example, Savoy. Savoy, I need to check if the ending is 11\. Savoy has 11.004. So that's correct. I have to do it also one by one because it's the investor statements that they have to share to the investors. You can see here the big... This one is two two four, and then the other one is because they have two subscriptions or investments. I just have to highlight it in green. That means I'm done reviewing it. It's correct. Then I have again with Carl, same. So they have 398 here. So I'm expecting it's 398 also here. Same, right? 198.74. 4307\. 416.90. And ASIC, it's the last one as 431.04. So all are correct. If there's any sub additions and redemptions and then I also double check here, that's for all. They don't have for this month. We don't have redemptions or subscriptions. So that's fine.

**Diana Sung:** Do you have to check this with the fund activity?

**Speaker 1:** Fund activity. Just the addition and subscriptions because you don't have the ending balance here. I'm only checking if they have the ending balances correct. But if there's any additions, then I have to double check it here too. If I'm checking Oxygen and I'm reviewing the Trend USD, then I should be expecting 150 in the Oxygen PM if it falls in July. So done with the detailed equity. This one is done. Then for IF and MIF, I have money. We can just simply copy paste this.

**Speaker 4:** Hey guys, I got to hop. But we should schedule another follow-up call. Thanks.

**Speaker 1:** We're almost done. Do you want to continue this, Diana, or you're good now?

**Diana Sung:** No, no, let's continue it.

**Speaker 1:** Okay. So, here incentive fees. That's done, right? You have here zero because I just copy it because I have my formula already and just recalculate it 20% for this only for the Class B. But if it's Class A, it's zero. The rest in here, if there's any additional investor for the month then I have to add another line and then I have to check if it's Class A or Class B, then we do the calculation. I don't see any difference there.

**Diana Sung:** Once you add the new investor, you have to reach out to NAV right to let them know?

**Speaker 1:** If there's a new investor they already capture it because they already know about it when they do subscribe. When they do subscribe, if, for example, there's subscribe, we will add it here automatically. We don't have to. But if ever they missed it, then we have to let them know. Then this 50, I have this summary here. He has 50, but he's using the negative because it's an expense. But here, just use the absolute. But it's just the same. So zero. That's what I also do. Let's see it's zero difference. If ever there's any difference then I can raise it to them. If it's material then I just wave it. Same with the management fees. Management fees in here. Just follow my old form here.

**Diana Sung:** For something to be immaterial, what's the threshold?

**Speaker 1:** If it's too small, usually it's like $100. If it goes to thousands, $10,000, it's a little bit. There's no strict threshold for now, but I just assume, for example, it's only 1%, so it's just small because usually it's just rounding off numbers. If I copy it directly, it will copy the formula in the June. So I have to paste it here again. So it will follow the July. It's just linked here detailed equity, this coming from detailed equity management fee. For example here it get the Lago de Villa from B and F of this one. B is just a name and F is just the beginning balance because the formula for management fee is beginning balance plus the additions. Then that's your basis. That's the gross income. It's like the ending balance then times 2%. We have a difference, I think. I have 8.87. The other one is this one is the NAV. The difference is just $6, so I just wave it. Immaterial, something like that. This section MIF payments, this is being prepared once we do the payment. Once I finish everything here, once I finish the portal update, I can just simply copy this numbers and post it here. Then we have to remember the one that I prepared. I just take a screenshot of XCOV balance sheet. I just make a summary here once I'm done. XCOV Fireblocks is the one that I extract from the Fireblocks. Just double check if the ones that were posted in the payment is same with here because usually the NAV would ask for unrecognized, for example here, pending. Sometimes they change the name, pending. They send me like this. If they cannot recognize the accounts, it's the management fees and the subscriptions. I cannot open it. This one. They list all these instructions that they cannot identify. Then I added these notes, for example here. Then I shared with them this one. This includes all the transaction hash and the notes. It's easier for them to identify if they need it. But if they can identify, then there's no problem. But if they're going to ask about it, then I have it ready like this.

**Diana Sung:** I see. And that's why we did the notes in the transaction in the Fireblocks because I'm sending it to them once they cannot identify it.

**Speaker 1:** Yeah. The Fireblocks here is for XBTOI. Nothing else. That's it. I think only the last part here is updating here. We need to wait for this one and this one until we have it paid. For now, Diana.

**Diana Sung:** Yeah. Okay. Thanks.

**Speaker 1:** Okay. Bye.

**Diana Sung:** Thanks. Bye.

Sources:

* [Review of NAV\<\> Portal Discrepancies \- 2025/08/04 07:58 MDT \- Recording](https://drive.google.com/open?id=1USMtoGYwplXeXZyjOqXS6U7gHGWEw7Re)