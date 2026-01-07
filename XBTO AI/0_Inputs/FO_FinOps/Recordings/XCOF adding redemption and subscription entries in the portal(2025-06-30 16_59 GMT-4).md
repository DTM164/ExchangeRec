The video shows the process of adding subscription and redemption entries into the **XBTO** portal for the end of June. The core purpose of adding these entries is to offset the movements of funds (transfers in/out of the main vault) so that the mobile app/portal does not incorrectly categorize them as Profit & Loss (**P\&L**). The entries are booked once the transfers via **Fireblocks** are completed.

The main steps covered are:

* Downloading the activity tracker and filtering for June redemptions and July subscriptions.  
* Accessing the **Middle Office** section of the portal to add **AUM** and **Redemption/Subscription** entries.  
* The speaker explains that redemption/subscription amounts are only booked once (**not two entries for a transfer**).  
* For new investors like **Danielle** (for a **Diamond Hands BTC** subscription) and **Oxygen Limited** (for **Trend BTC** and **Trend USDC** subscriptions), the legal entity must be created in the portal first, requiring access to supporting documents (which are difficult to find, often requiring digging through **Docusign**).  
* For cryptocurrency subscriptions (BTC), the speaker must manually input the USD conversion rate before entering the BTC amount for the system to auto-calculate the USD value.  
* The redemption entry for **Stephan Snider** is also added. The redemption amount is the total transferred out, regardless of any internal hold amounts.  
* The final and exact redemption/subscription amounts and the **AUM** will be updated once the final **NAV** numbers are received (typically the first week/sixth business day of the month), as the initial entry is only an estimate.  
* The need to update the "as of" timestamp from 12:00 AM (default for manual entries) to 5:00 PM UTC (which **NAV** uses) is noted as a recurring issue.  
* The speakers confirm that all current entries are booked, and the final item is to follow up with **Greg** to get read/write access to the portal for **Diana** and **Dan**.

**Transcript with Speaker Identification**

**Speaker 2:** Done. I didn't, but hold on. Let me just paste it. Message him. Let me. Yeah, let me tell him I'm recording it. Yeah, if he's going out then he can just see this record. Yeah, exactly. Okay. Yeah, so if you want to share your screen. Yeah, wait a sec. Sure. I think it joined. Do we? Do you? Oh, do we let him in? I don't know what he wants. I'm not sure. I can listen in in what? In the recordings? No, he just, he wants to join. Okay. Am I sharing my screen now? I changed this. Just move it here. Then I'll just share my screen. Here. Yeah. Show my screen anyway. Actually know, right? Yeah, I could see your Google. Yes. So what I do first is, for example, I have the copy of the activity tracker, and then I just need to download it so I won't be editing it. I just open it first. Then I just need to filter out those subscriptions in July and redemptions in June. Wait, redemptions in June and subscriptions in July. Yeah, but the tagging here of the BD team, it's all in July. Okay. For the accounting, accounting term, this will be for end of June. So we call it redemption in June.

**Speaker 1 (Diana Sung):** Oh, I see. Okay. But they tag it as July redemption. Gotcha. Yeah. So we only need to know what funds. **DHBTC** trend. So I can go first with the **DHBTC**.

**Speaker 2:** I'm not sure if **Greg** already gave you the access here on write-ups. See? Yeah. So I go first here in Middle Office. Then you have a list of the funds here. Then **Diamond Hands** Input. So we have two sections here: **AUM** and Redemption Subscriptions. I usually do the Redemption and Subscriptions once we do the transfers. Okay. I think in the code of **Greg**, it accounted for the movement that there's an out or in in the **Fireblocks**. But I don't know what is what is it. So we need to tag here the redemption and subscription once we transfer it. Then the second update has a date in here. We need to follow the date of the transfer. But when we do update it after the **AUM** is available, **Greg** has two formulas. The first one is based on the balance sheet here. The MTD, you remember the MTD percentage in the mobile Telegram? This one. Open it here. This. Because this is sensitive, based on the calculation of **Greg's** code here. Also. That shows the month-to-date, right?

**Speaker 1 (Diana Sung):** And so we basically just have to book offsetting entries showing that it's not **P\&L** and it's activity from transfers.

**Speaker 2:** Yeah. Just to identify that it is not really part of **P\&L**. If you didn't enter the redemption subscription amount, it will be considered as **P\&L** by the mobile.

**Speaker 1 (Diana Sung):** Okay. So could we look at an example of one of the subscriptions that we did, just like movement of five? My question is we obviously went out from one place and into another place. Do we need to book two entries for that, or do we just book one?

**Speaker 2:** No, we only book one, because the redemption and the subscription vaults, those are the vaults that are not being captured by mobile, by this one. So once it's out from the main, when I open here the **Fireblocks**, yeah, there's like two more that we need approval for the redemption. That's 95% hold, 5% hold and 95% to send to the customer. That needs to be approved and we're missing **Aloo**. I'm sorry, did he approve already? Not yet, because it needs, right there. Not yet. Yeah, I already signed once. Oh, okay. Yeah, I'll check after this call. If he's not available, then I just approve it. Okay, which one in here? Yeah. So the mobile will only capture all of this main, like the **Diamond BTC**, those without sub and red. This is not being captured or read by the mobile. So once it's out from here, from here, and we transfer it here, and redemption and subscription, it won't be read. So it's likely out. Here. That's why we always do the subscription sweep every first day of the month. Okay. Because from the sub, it was not being read by the mobile. Then once we transferred it to the main vault of each fund, then it will capture it as a transfer in.

**Speaker 1 (Diana Sung):** And it thinks it's a profit, right?

**Speaker 2:** Yeah. It will think as a profit if you didn't put something here in the redemption subscription.

**Speaker 1 (Diana Sung):** So if I'm understanding that correctly, it's only booking an offset for the wallet that received the funds. Okay. But what about if we're doing like redemptions?

**Speaker 2:** Or maybe just reverse. Yeah. It's an out, so it will just deduct from the main the total amount of redemption.

**Speaker 1 (Diana Sung):** Got it. Okay. So I'll start with the subscription first. Then I'll open **DHBTC**. For the **Diamond Hands**, this one is combined. It's both ETH and BTC. But for Trend, they have each per class. Oh, okay. Well, it doesn't matter anymore because ETH no longer is around. Okay. Then as of, as of date is June 30\. Then five. Wait, what time did I put this one? Because this one is UTC. So 5:00 PM UTC 17, right? Let's try 17\. Oh, because it's okay. Maybe 5:01. When did we transfer? 5:01, maybe 5:30. Time stamp here, 10:30. Yeah, and just follow it. Same. Subscription. Then if it's BTC, this without the **Mhm**. The plain **Diamond Hands**. Then we need to add the name, **Danielle**. If it's not here, if that's a new investor, then we need to add the legal name first. Oh, it's not capturing. It's not in the list. So I need to go back and add it. The legal entities. Legal entities is also in the Middle Office. Then Legal Entities here. Then Create New. Can just copy. I can leave that as blank. Great. I need to open the subscription of **Danielle**. Maybe this one. Where did you find this? This is from the **Docusign**. Remember the **Docusign** that the BD team sent?

**Speaker 1 (Diana Sung):** Yeah, I know you had to dig through everything, right?

**Speaker 2:** Yeah. Is there an easier way than digging through everything? No, because they don't want. It's easier if they have those folder of them and then you can just have access. But they don't maintain that copy.

**Speaker 1 (Diana Sung):** So they're going to leave you to dig through everything.

**Speaker 2:** Yeah, hopefully they have it, because it's easier for us if they can just share it through Google Drive, because it's only two of them. It's **Danielle D** and **Danielle**, who do this subscription and redemption docs. Then they will just combine their file, like what we do. Then just give us access. Then it's easier for us, because what I do is I go to their **Docusign**, then Shared Folder of each of them. Then I check who's in charge. If it's **Daniel B** who's in charge, then I go to his inbox. Then I check **Daniel Squarks**. Usually they have also the date there. It's too many. Could we possibly just request for them to download any relevant files from **Docusign** and have it in a shared drive location so we just can reference it quickly? Yeah, we actually asked them that before, but I think they're busy at that time. But maybe now since it's only just a few investors, maybe they can do it too. Because I already have downloaded all those previous documents. Maybe they can just start doing it moving forward.

**Speaker 1 (Diana Sung):** Got it. Okay. I'll reach out soon. Yeah.

**Speaker 2:** Then **Switzerland**. And then create. Okay. So that's already. Then I need to go back again to the **Diamond Hands** Input, the redemption subscription new entry. I need to redo it. **Diana**, has **Aloo** approved that yet? No. Subscription. Yeah. So **Danielle** is already here. Then the amount. I just need to copy from here. I think it's 5 BTC. Then before you input the amount here, you need to change the currency and amount in USD. So we need first to put the USD rate, the conversion of BTC to USD. Maybe I should use two. Oh, so the order matters. Yeah. If I'm going to put here like 40, then it will provide here, for example. The sequence is: I need to change the currency, put the USD rate, then have the amount in BTC, then it will automatically calculate for the amount of USD. But I forgot to get the rate from here. I need to go back to the early. I check the conversion rate first. This is like your fifth time trying to input. Yeah. If I keep on changing, BTC. Yeah. So that's the. I take a screenshot. Wait, how did you get this? Oh, you just type in whatever for the date and then. Here in the currency. BTC. Maybe I need also the ETH. Let me check. No, we don't have ETH, only BTC, right? And then **USDC**. **USDC** is fine, because it's only one to one. Only BTC. Okay. Have the rate. So I need to go back again. So the first thing is the legal entity to add it, then to check the currency rate, and then add. **Greg** is. I have to spend a bit more time on this. He's saying something. 30, then 5:00 PM. **Danielle**. Then here BTC. Then the rate is 107\. Anything from **Aloo's** approval, **Diana**? If not, I'm just going to respond on the **Nico** chat, just say pending. I think **Darlene** could approve it. She said if **Aloo** is not going to approve it, she will. Yeah, after this, it will expire after two hours, right? You just send it. Okay. I'll hold up on that then. We've got all the people we need here. See if it goes here. Yeah, okay. So that's one good thing. It's only few. Then **Oxygen**. **Oxygen** is the **Trend BTC**. I go in the office again. BTC. Make sure you have **Oxygen** in there. I think there's not. It's a newer **Oxygen**. Yeah, there's. Create again. I think they have "Limited" in their name. Open the subscription. Now you have to go digging for the subscription. Oh, you have it. How do you find it so quick? I have it, apparently in my desktop. Where is it? 150\. Oh, they have "Limited." So I just use "Limited," **Oxygen Limited**. And then, I think is it Bermuda? I think it's only Bermuda. This is Hamilton. So yeah, it's only Bermuda. **Oxygen**. An email address, right? I don't add it. Maybe we can just add it later on, but the very important is the main here, the short name, all of this, the one that I just filled out. The others here maybe we can update it later on. Okay. I just need to go back to **Trend BTC**. Two, right? Then the subscription is also two. This is the **USDC**, and then two BC. Okay. Subscription BTC. **Oxygen**. Okay. BTC 170\. 175,226 USD. And then when I add here two, then automatically it will calculate for the amount in USD and just save it.

**Speaker 1 (Diana Sung):** How many more do we have? **Aloo** is just asking if we've booked the offsets already.

**Speaker 2:** We're booking. Let me see if I approve it now. Let's see. Only two, right? You already have the. Yeah, we have 279\. This is coming from here, right?

**Speaker 1 (Diana Sung):** Yeah, it is. If you just, if you go into, yeah, go to the Movements tab, you'll be able to see all the ones that we moved.

**Speaker 2:** Yeah. Well, it's the same numbers, but Movements tab should show 4073\. I approved it. I'm approving it.

**Speaker 1 (Diana Sung):** Oh, you already approved the other one. Yeah. **Nico** ended up approving it. So that's fine, only the initial. Yeah. Okay. Okay. I think that should be okay. Okay. So I just go back here. What's the other, the third one? We're done it, right? You have the BTC. Then the other one is Trend **USDC**. So I think I also have it here, **Oxygen**. Yeah. Because only one time I need to add the legal entity. 10:30. 5:30 PM. Then 5:30 PM. Okay. 150,000 even. Yeah. I think the comma here also doesn't. Let me see. Yeah, see, if we put comma, it will just read as dot. So you have to remove that comma. The amount here changed, right? Okay. Yeah, it's sensitive also to the comments. Okay. So that's fine. 150 **USDC** is also one here. Okay. And then for the last one is the redemption. Redemption is **USDC** also. So I just copy this number first.

**Speaker 1 (Diana Sung):** You do it for the total?

**Speaker 2:** Yeah. Because all of those, right? Even though you put it in the hold or just in the redemption, it was out from the main. So the total amount transferred out. Okay.

**Speaker 1 (Diana Sung):** And so you don't need to break it out by, "Oh, this one's going to hold, this one's going to?" No, okay.

**Speaker 2:** No need. It's just an internal monitoring of how much was withheld. But here in the portal, they just need to update the total amount that was transferred out. Okay. 5:30. Who's that? **Stephen**. I didn't add **Stephen**. It's him because it's redemption, so he already has a record here. 29\. Oh no, I spelled his name wrong. **Stephan Snider's**.

**Speaker 1 (Diana Sung):** Yeah, I spelled his name as **Stephen** on the whitelisting for **Fireblocks**. Oh.

**Speaker 2:** Oh, we need. Oh wait, no. I, no, actually I did it right. Okay, never mind. Save. **Chen**. **Chen USD**. Yeah. Redemption. And **Aloo** said we don't have to send this to the client yet, right? This test. Yeah, not yet, because this is just an estimate. Okay. So we need the exact number before we send it to the client. Then we have to change this amount too, if it's. Okay.

**Speaker 1 (Diana Sung):** Do you book a new entry to adjust the amount, or you change it?

**Speaker 2:** I just change it. I see. Because I also need to update the **AUM** once the numbers are finalized by **NAV**. So the amount here of the **AUM** is net of redemption. If there's a difference in the redemption here and the calculation of the NP, then it's not the correct one. It will create some issue after.

**Speaker 1 (Diana Sung):** Okay. So when do you get the finalized numbers?

**Speaker 2:** I usually receive it the first week of the month. The entries are so, are all the entries in? I just need to confirm with **Nico** so he can rerun his report. Yeah, it's all in. Okay, thanks. Yeah, I think that's it for the entries, because we only have four for now, and the others are transfers. I wait for the transfers. Actually, we need to update those, but maybe later on, because remember we have here the estimate only for **Toshihon**, and then there's an update here in the number. I forgot updated. But yeah, I can check it later on. Okay. But the important one for now is this, the redemption and subscription that we transferred out for this day. Just for the sweep, we just need to update the subscription and redemption on the first day of the month, or for us, end of June 30, after 5:00 PM UTC. Is it 5:00 PM? Yeah, after 5:00 PM. And then I also make an update in the **AUM** and redemption once I have the final number of NAVs. I usually do that on the sixth business day.

**Speaker 1 (Diana Sung):** Okay. So you'll have the final numbers from **NAV** around the sixth business day of the month.

**Speaker 2:** I forgot the exact. Where is the? I usually send it in the, let me find it here, tracker. Remember I have the fund timeline, right? I use that, because the second day of the month, I receive the NAV numbers. But sometimes it's also the third day of the month, so it depends. But those first week of the month, that's the estimated timeline that they provide us the NAV numbers. Then I need to review it and after that I approve it. My deadline for the BD team is the fifth business day. So I usually send the approval, the approved numbers. Remember this tracker. I open it here. Remember this one, when I send it to one of our GC's group chats, that means I already approved the NAV portal numbers. Then those numbers are already final. After that, then that's the time I update the **AUM** in the portal, here. I update the portal number here, and then in the redemption subscription, I update the date of as of time stamp here.

**Speaker 1 (Diana Sung):** Okay. When you get the final, do you have to, you said you have to update the as of time stamp as well? Yeah. Because the **NAV** uses the 5:00 PM UTC, right? 5:00 PM after 5:00 PM, but this portal is using the 12\. Here. See this? It's still 12\. I see. So that's something that **Greg** needs to change, right? I think **Dan** has it on his list already to ask about the UTC time change. Let's double check to see if that's, if the time zone specifically is on there. It might be, but I don't think that was one that I added. If so, so I would just double check the list.

**Speaker 2:** Okay. Yeah. If it's already fixed in the code, then I think no need to make an update on the date of as of time stamp. Yeah, **Greg** is also aware of it. Yeah, but that's it. Later on, when I update the **AUM**, maybe I can also show you on how I update this.

**Speaker 1 (Diana Sung):** Okay. Okay. Yeah. Who asked it? Is it in the Telegram for the updates? Sorry, what was that? Here. Okay, I'll try to. Yeah. **Nico**. Okay.

**Speaker 2:** Great.

**Speaker 1 (Diana Sung):** And then that's pretty much it, right? I'll write this into the Notion, and I guess **Darlene**, if you're out, we'll cover you for the portal updates.

**Speaker 2:** But did **Greg** already give you the access to edit it? Because the last time you.

**Speaker 1 (Diana Sung):** Yeah. So I pulled it up while you were pulling it up, and I don't have access. So I reached out to him again to give us, **Dan** and I, read/write access. We only have read.

**Speaker 2:** Oh, okay. So I chase him again on it. Okay. Yeah. So yeah, we're done already with the June. Great. Awesome. Thanks for the help. Thank you. Bye now. See you.

Sources:

* [XCOF adding redemption and subscription entries in the portal(2025-06-30 16:59 GMT-4)](https://drive.google.com/open?id=1XTwzL5YvqG7nGctGwd9Enw59IVr7TCeJ)