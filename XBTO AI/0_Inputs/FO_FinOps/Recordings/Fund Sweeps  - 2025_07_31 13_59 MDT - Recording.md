**Summary**

The video is a discussion between two colleagues, **Greg** and **Dan**, (with a brief appearance by **Dick**) about processing fund subscriptions and redemptions, specifically focusing on a large $1 million subscription and several smaller transactions. The primary goal is to accurately enter these movements into the system, often called the portal, to reconcile them against the expected figures, especially those in the Assets Under Management (AUM) calculations.

**Key Discussion Points:**

* **The $1 Million Subscription:** The initial focus is on a $1 million subscription for an investor named Georgios Blatio. The team confirms the flow type is a "subscription investor entity" and the currency is **USDC** or **Trend USD**. A major concern for a person named **Nico** was that the subscription was not yet visible in the Fireblocks vault, which could make it look like the fund "just lost a million," even though it had been finalized.  
* **AUM and Performance:** They review the month-to-date AUM and discuss how a subscription can temporarily skew the performance calculation (noting a jump to 31% before it "came back down" to 4%).  
* **Fund Admin Reconciliation:** Greg explains that an extra step is required because the end-of-month AUM currently includes the subscription, while the official AUM numbers from the fund administrator will not. To correct this, they have to manually **shift the subscription date to the following month (8/1)** so it is not used in the current month's performance calculations. Greg notes this manual process should be avoidable by directly ingesting the fund admin report and tagging Fireblocks transfers.  
* **Entering Other Transactions:** The team works to enter other subscriptions, including two smaller **Trend BTC** subscriptions for a person named Sutarios and a larger redemption and subscription for a client named Michael.  
* **Data Entry Issues and Reconciliation:**  
  * They encounter difficulties with the data entry portal, where they must populate the currency and USD rate *before* the amount, or the system rounds the figures incorrectly.  
  * They identify a discrepancy in the Bitcoin (BTC) conversion rate used in an earlier entry, which they believe was incorrectly recorded as 170 instead of the actual price of **116,611.89** at the time of the transfer. This error potentially caused a **$131,000 difference** in the reported profit.  
  * They discuss that while the portal data is sometimes inaccurate, the Net Asset Value (**NAV**) is considered the "final say," and the portal data is only used for reconciliation. They plan to follow up with **Darlene** and potentially a person named **Balloon** about the significant discrepancy.  
* **Next Steps:** They conclude their data entry work and confirm that the next reconciliation steps, related to NAV and exchange balances, will occur around August 3rd or 4th.

---

**Full Transcript with Speakers**

**Speaker 1 (Greg):** Investor funds are received by us. Got it. And this was for Diana, Trend BTC, right? For the $1 million, or was that—

**Speaker 2 (Dan):** No, no, no, no. Hold on. Let me take a look. That one, USDC. It's Trend USD. Okay. That's why we do this. 31/8. Thanks for jumping on last minute, Dick.

**Speaker 3 (Dick):** No problem.

**Speaker 1 (Greg):** Flow type: subscription investor entity. Nico said that you were adding this.

**Speaker 2 (Dan):** Yeah. I already forgot the person's name. Give me a second. Is it Georgios or something? Yep. Let me message you.

**Speaker 1 (Greg):** Georgios Blatio. We got it. It's good. Amount: $1 million USDC. We put USDC, right? Is that— So if everything prior is USD, I would probably stick with that trend. I would leave it for now. Yeah, because I'm not sure if it's looking for USD or an equivalent stable coin, but I'm not sure.

**Speaker 2 (Dan):** Yeah, just because it says USD previously, I'll probably keep it as that. Hopefully, we can just double-check this. Are these critical?

**Speaker 1 (Greg):** No. No, you don't need those. Okay. I'm not even sure why that says that's an error. Custom timestamp. I think that's supposed to be something else. All right. So this technically now should be— this will get picked up, I think. If the subscription hasn't come in yet into the Fireblocks vault, then it'll look like we just lost a million. Which it should be there because we finalized it. Okay. I'm just trying to open Telegram right now. One thing, though, if it was— let me pull up the portal, because if it's not there, I could force a Fireblocks pull so we don't have to sit around.

**Speaker 2 (Dan):** Don't we have to do another subscription, Dan?

**Speaker 1 (Greg):** We have to do a bunch, but Nico's primarily concerned with the big one.

**Speaker 2 (Dan):** Okay. Well, I mean, it's just sort of the same thing for the others, just different currency, different amount. And just to check here, so we just did Trend USD, right? So if I put P into Asset Management Gateway, TUSD here shows month-to-date. We would— or it's the AUM that we care about, isn't it?

**Speaker 1 (Greg):** Yeah. I mean, you'll see the month-to-date will be off. Is there an— okay, so this one— I'm not sure the AUM won't be affected unless I'm not sure what Ali did on that one. Right. So, if the subscription hit Fireblocks, you would expect to see an increase there, right? But the subscription shouldn't offset that. It's just used on the performance calc. See? There we go. See that 31%? Yeah. Right. So that should come back down now, I imagine. Which it did. So, if we look here, at 2:00, at least my time, 2:30 it was 31 and then down here. Okay, back to four. Does that four number seem about right, though?

**Speaker 2 (Dan):** Yeah, I mean, we have a couple other subscriptions to add. Okay. Yeah, I think that's the biggest concern that Nico had. Okay. Cool.

**Speaker 1 (Greg):** Yeah. I mean, that's really all there is. The only thing that's a little bit extra is that when the fund AUM numbers come in, what's happening now is the end-of-month AUM includes the subscription. When we actually put in the AUM numbers from the fund admin, it won't include the subscription. So we shift the date on that subscription to when it should be, which is 8/1. Yeah, 8/1. And then it won't pick up and use the subscription in the performance calculations. One of the things that's just on the list, I think we just maybe need to keep it fresh with Pierre, is that the goal really is that we ingest the fund admin report and we get Fireblocks transfers directly, which we have. We just need to tag them. This whole thing of you guys having to put it in with this date, shift the date, really can go away. This has been fairly routine for a bit now. It's just we lack the data to trigger the entries, you know. So, totally. And yeah, list of things. Yeah. I mean, once a month, this isn't the worst thing in the world, but it's clearly avoidable, right? Totally. All right. Well, we'll get this processed and then we can always pin it for further conversation just around what we want to do to continue to kind of improve that.

**Speaker 2 (Dan):** Yeah, I'll reach out if we have anything else that comes up.

**Speaker 1 (Greg):** All right. Yeah, if the numbers don't look right when you check that slash P, just shoot me another message and I'll have a look.

**Speaker 2 (Dan):** Awesome. All right. Thanks, Greg.

**Speaker 1 (Greg):** All right, you got it. See you.

**Speaker 2 (Dan):** Okay, see you. Okay, so it's written in Notion. Just a heads-up. Because you want to know what your AUM is before, we didn't get it. So it is what it is. But we got to put these in first, so let's just figure that out after. No, it's written here is what I'm saying. You're like, "Oh, no, it's not right." I'm like, "Yeah, it started from way before. You were supposed to open the Notion as you're doing the subscriptions, but it's all written here what you just did." Got it. And it's all screenshotted here on how to enter it. Great. But anyway, we know now. Yep. All right. So we got one down. Let's get the other ones in so we can just let Nico know. I just want to turn these around quick, and then we can look at what else we need to do. Okay. Let me see. So, that was for the $1 million, right? Yep. And then, mark that green. Should we just do both, or for all these, should we just kind of do them one at a time together? Yeah. I think for the 25167, if I'm not mistaken, we'll do a redemption and a subscription for that one because it's out of one and into the other. Yeah, for Michael's. Yep. So maybe we'll do that one last, but let's just knock out these tiny ones. Yeah. And we'll want to work off of this non-condensed list. So like for example, Sutarios. Yeah. Oh, so you want two entries for Sutarios for this one here? That's what I was kind of asking about with Darlene. Yeah. Like, why don't we just add them together? It sounds like because they're being treated as separate subscriptions, we'll just keep with the trend here. Even though they were added on the same day, which is annoying. Yeah. Okay, fine. Oh, yeah. Sorry. I got to go to the right place. So, Trend BTC. We'll do those two. Here. How about you do one, I do one?

**Speaker 1 (Greg):** Sure. As long as it gets entered right. That's why I'm just a little shaky on the entries.

**Speaker 2 (Dan):** Yeah. So Trend BTC. We'll just, yeah, if you know what to do, feel free. Investor timestamp 8:00 p.m. Subscription for both of these. This is nice. He's already in there. To be honest, though, seeing this compared to how it was explained could have been explained so much easier. Originally, we were on a call with Darlene for 45 minutes to just enter this in. Yeah, she was all over the place. She talks a mile a minute, too. I know. Yeah. Amount in USD. Okay, that rounds. Wait, can you share your screen? Oh, yeah. Sorry, I thought I was. So, I'm just doing the top one right now. Can you scroll up for a sec? The investor timestamp, did you have to populate that or no?

**Speaker 1 (Greg):** Yeah. And Greg answered that on the call, but it's not really relevant. Just match whatever you put here: 8:00 p.m. UTC, 5:00 p.m. Bermuda, 2:00 p.m. I 10\. But for the purpose of this, we're putting in the UTC time.

**Speaker 2 (Dan):** Okay. This part's kind of weird to me because I'm entering in that, but then it rounds it to just 23\. Yep. I kind of noted all this on Notion because there's a specific order you're supposed to do it in. Darlene has mentioned what order it is. So I need to go back to my Notion and see what she's talking about. Okay. So, prior to populating the amount, you have to populate the currency and the USD rate. So, you can't populate the amount first. Okay. One second. So, let me just clear them all out just to be sure. The rate was pre-populated. So, yeah, this is BTC. Do we just get the price of Bitcoin today or what do we want to do here?

**Speaker 1 (Greg):** So, populate the currency. So, that's BTC, right?

**Speaker 2 (Dan):** Yep. Okay, BTC. And then what did it say? Hold on. Prior to populating the amount, populate currency and USD rate. The rate assume is just the price. Yeah. At the time of. And then it says, "subsequently amount." These three will auto-calculate and populate another field, the amount in US dollars. Okay. So, currency, USD rate.

**Speaker 1 (Greg):** Whoever put USD rate at 170, you see this line? That doesn't make sense. It's never been 170\. Yeah. Okay. Well, what is the BTC rate, then? My thought would be it's whatever the price was at the time of transfer.

**Speaker 2 (Dan):** I think it's the conversion rate. That's the same thing, right? It's just whatever. That's the price of Bitcoin. That's the conversion rate. Oh. Oh, I see. I see. Okay. So, what's the con— so what is it? Today's price. What time specifically did we send the 2318? Let me look. 318\. Oh, we sent it as a 483\. So, we sent both of them together. Got it. It looks like we sent it at 5:30 p.m. This shows— I know that's because it's your time. It's 4:30 my time, but Bermuda is 5:30. That doesn't make sense. This is 2:15, not 4:30. Oh, 2:30. Initiator. Okay. I have 4:15, then. Cool. I have last update at 4:30. Yeah, you have 2:30 last updated. Okay, so 2:15 is when it was initiated. That was the list. 2:15. 116,611.89. You said 116\. 116,611.89. 89\. Okay. And then I am going to do— you're doing the top one, right? I'm doing the bottom one.

**Speaker 1 (Greg):** Yeah. That would work. So, once you enter in the rate, it'll populate the USD amount.

**Speaker 2 (Dan):** Yeah. And that looks right, right? So you would have put in 0.2516 in the amount, and the rate would be the same that you entered in first, which is 116,611.89. Yeah. Is that right? Yep. Okay. Adding. And you got these times in and everything? Subscription. Hold on. Yeah. Trend BTC. Correct. Scroll all the way down. You didn't populate the rest, right?

**Speaker 1 (Greg):** Yeah. I left this, this, and this open. Great. Save.

**Speaker 2 (Dan):** Nice. Okay. So, we'll mark those ones green. Maybe we can just knock out the redemption one really quick. Damn it. I should have wrote BTC in caps. That could bother me. I'm going to circle this and ask Darlene if she meant to do 170\. That's true. I wish BTC was 170\. Okay, that's a pretty big amount, honestly. It's basically like 50 or 60 grand. And that's for July. Meaning that if that was wrong, it reduced our profit by whatever amount it was up. Is that right? Yeah. So, realistically, if it was the same time, it should be the same number over here. It should be 104\. See that? Yeah. Wait. So, should I do the next redemption as 11611.89?

**Speaker 1 (Greg):** It should be off of the timestamp of whatever the activity was. So, it'll be close, but not exact.

**Speaker 2 (Dan):** Oh gosh. Okay. So, let me see. That was— it wouldn't be terribly off, but technically, if somebody was checking it, it could be a slightly different number. Yeah. Okay. So, it is when it's initiated, right? So, it was 4:15. Same time. Okay. Times 4711\. Oh, boy. What happened? That could be bad. It's a difference of 131,000. Meaning that we just— that basically says our profit for that month. If that got finalized in NAV and ran through, then our profit was 131,000 higher than what we stated. Does that make sense? The subscription number that we put in there, when you originally put the subscription in, not in the portal, but when you add to the fund, it increases your AUM, right? By whatever you added to it.

**Speaker 1 (Greg):** Yeah.

**Speaker 2 (Dan):** And then we book the amount in the portal and that reduces the Telegram bot. But I guess my question is, does NAV— NAV doesn't go off the portal anyways, right?

**Speaker 1 (Greg):** No, has nothing to do with the portal.

**Speaker 2 (Dan):** So if anything, Darlene should have caught this in a reconciliation when she's comparing the portal to NAV. But the actual finalized figure would be NAV's, not the portal's. So I think we're probably, it's not as serious as— Yeah. Is that the right way of thinking of it?

**Speaker 1 (Greg):** Yeah, I think so. Like NAV is the final say, and we're just trying to reconcile after the fact, right? Because they don't get anything from us really, right? Yeah. They're not depending on us. They're just coming up their own, you know.

**Speaker 2 (Dan):** Unless it was a switch, meaning you're switching from one fund to another fund. Then we reach back out and say, "Hey, these are the rates we use, these are the blah, blah, blah". And you could see by this transaction, right? But this was just a subscription. I don't know. You can't really say that because these are all subscription redemptions. You can't really tell which one's which, right? Okay. Well, we put that there. So, we'll see what they come back with. Okay. So, we got to handle the redemption. I'm sorry. What was your question? I said NAV doesn't really depend on us unless it was a switch in or a switch out, because we'll send an email telling them the rate we use, etc., etc. So, I think in that sense, maybe NAV will depend on us. Yeah, we would just have to see. Basically, because my thought would be Darlene would catch that in the reconciliation between the portal and NAV. If she corrected NAV and gave them some adjusted figure based on this, then it would be off. But first step is her just coming back and saying, "Oh yeah, that's wrong". Yeah. So, it's been raised. Okay. All right. So, I'm doing the Michael, the MC stuff now. It is a redemption in Trend USD, and the rate is going to be US dollars one, right? Essentially.

**Speaker 1 (Greg):** So yeah, on the outgoing side from Trend USD, do the rest of them say USD? So if I go here and then it's Trend USD, right?

**Speaker 2 (Dan):** Yeah, they did say USD. Yep. Okay. Yep. So the outgoing redemption would be for that amount of USD. Okay. And the rate is just one to one.

**Speaker 1 (Greg):** Yeah. Because it's a— yeah. Which technically, I always highlight this, it's not always one to one for stables. If you look historically at USDC or Tether, they've gone as far as 6% or even further off peg. That's scary extreme environments and doesn't happen all the time. But, I'm just saying it's not impossible. Okay. All right.

**Speaker 2 (Dan):** Okay. So, are you adding that one? Yes. Okay. Then I will do the other side. Oh, I did it already. I'm doing the other side now. Can you just look for the rate? Yeah. Can you give me the time? Yeah. The time that we did this on. Keep in mind this will be the time that it was. Let's think through this. From the perspective of the deposit, it would be the value of Bitcoin when we sent it from main to the sub account. Oh, well, that's not being logged. I think you have a Fireblocks. Wait, main to the sub account. Okay, fine. I do have one. Let me see. That's the one that didn't have a regular transaction, but it had. Okay. That's when I moved it from main to the— okay, that's fine. 4:36 p.m. Yep. So, 2:36 my time. Yes. I'm going to give you a 2:35 because it's in intervals of five. Okay. So, 116,536.93. 93\. Okay. Okay. And this was, let me see how many BTC that yielded. Oh God, great. It's over. It's in the notes. Column O. Right. Oh, okay. Great. Copy. Then nice. So that yielded 25,113.55. Oh, there's a difference. Sorry, one sec. Why is this out of order? This is terrible. Oh, it's 2020\. I don't see your— before we move to the incoming BTC.

**Speaker 1 (Greg):** Yeah. Trend USD right on my screen.

**Speaker 2 (Dan):** You submitted this, didn't you? I did. So, it should show up here, but I'm not. Wait. Insertion timestamp. Wait, what was that? July 30\. Hold on. Let me look. Trend USD redemption. I see it. 120\. I heard 120\. Sorry, I was looking at the AUM. Okay. 120\. Yep. July 31st. July 31st. Oh, interesting. So, see how these dates are different. Oh, yeah. Okay. Weird. Okay. So, anyways, MC 25167\. Okay, cool. Sorry, I just wanted to make sure I saw that side. You have the other one open still? No, I clicked out of it. It wasn't yielding the same amount as what we transferred. That's, yeah, that's because— do you mind if I open it on my side? Because the price when we traded it is going to be slightly different than the price when we sent it. And also, there was a fee component, whether that's gas fee, transaction fee. So if I went on Trend BTC, right?

**Speaker 1 (Greg):** Yeah.

**Speaker 2 (Dan):** Sorry, it's helpful for me to kind of visualize, too. 31/8 p.m. I just do 8:01. Subscription. Michael. Yeah. Don't do the amount first. Yeah. Currency first. BTC. Amount in. So the rate, right? That's what we're talking about.

**Speaker 1 (Greg):** Yeah.

**Speaker 2 (Dan):** See, in this case, I'm like, we have the amount. Yeah. You can't do it. You have to do the rate first. It's going to give you some weird number. So, want to see some Excel wizardry really quick? Okay. What was the amount received? It's 2154\. Okay. And then that was swapped. Get this amount. Right. Yeah. Well, I don't even have to do wizardry. I just do a division. Yeah. But there is one where if we didn't know what this number was, we could adjust these to find it based on the percent. Yeah. Do you have to multiply instead? Wait, why is that looking weird? No, it's got to be in the V6 divide V4. Yes, there we go. All right, that will be the amount, right? That would be the rate. Yeah, but let's just give it some decimals. There you go. Okay. You want me to put it in? I got it. Sorry. Okay. Rate. Populate the rate. Yeah, that just cleared out. Do you see that?

**Speaker 1 (Greg):** Yeah.

**Speaker 2 (Dan):** What's going on? Are things changing? No, that's. Currency, rate, and then amount. Currency rate. We have over here. It's really buggy. Yeah, this is not— what the hell. Okay, so let's do currency, amount, and then rate. Amount up top. It's not 116\. Yeah. So, let's zero out the rate. Amount. Yep. I'll read it to you. Rate. That should populate, right?

**Speaker 1 (Greg):** Yeah. Oh, whoa. The rate changed. What the—

**Speaker 2 (Dan):** That's what I'm saying. What did— let me see what I wrote in my notes. Okay. "Prior to populating the amount, populate the currency and the USD rate". "Subsequently, amount. And then these three fields will auto-calculate and populate another field". That's what we did, right? We did currency, rate, and then amount. Oh my God, what just happened? I didn't even click anything, and it just submitted. Did that just go through? No. Yeah, it did. What? Oh, but the amount is zero. This is insane. Delete. How do I delete that? I mean, the good thing is it's not impacting anything because it's zero. How do we delete that? Oh, yeah. There we go. Should we just type it in? Yeah, type it in. Oh, see how it's popping this. Yeah. Okay. So, type in the USD amount. Okay. Is that right? No. Slight difference. Wait, is that right? Yeah. Okay. All right. So now if you're populating BTC, you need to do currency amount, USD rate, and amount in US dollars in order to. Oh my God. Okay, let me write this down. It's fine. Honestly, I just usually would logic through that till it looks right. Instead of being— to me, it would take me longer to try to comprehend what's being said than to just get it. Let's see. Okay. So, we have a redemption. No, we should only have a subscription for that day, right? Yeah. Okay. Yeah, that makes sense. So, today we had four, we have MC's. So, this one I'm going to just update the BTC to say uppercase because it was lowercase. Okay. And then that should be good for that one. Yeah. Oh, nice. Did you already do the redemption? Yeah. Awesome. Okay. So, I think that should be it. Awesome. Cool. That was traumatic. This is fun. Yeah, this is fun. All right. So, should we just double check the Notion to make sure there's not anything else we need to do today?

**Speaker 1 (Greg):** Sure.

**Speaker 2 (Dan):** Let me see. I'm going to look at the fund timeline. So, technically it's BD1. It's a sweep subscription, the redemptions, and that's it. Yeah. But there should be a SOP tied to that that has everything, right? Let me look that goes into that. Yeah, we should see post sweep processing subscription and redemption inputs. Okay. After month end. Yep. When are we supposed to do step six through— okay. Yeah, that works. The next thing we're going to do is on August 3rd/4th. Nice. That is reconcile of exchange balances. That's a NAV crypto notebook versus mobile portal and review NAV package. So, I'm guessing that's when NAV is going to send their new package. Well, we're good for today. Yeah, that's what I'm reading. Yep. Yeah. I just updated the XCOF Ops channel. Woohoo. And then, yeah, feels good. I also asked Darlene because she said that should be a different number. A couple questions that that created, and she responded. Yeah. One is, okay, fine. That should be 107, but should it be 107 or 104 if it's at the exact same time as the line above? And the line above shows 104\. That's question number one. Question number two is, where did this break things? Yeah, because we could update it now, but it's about what it trickled into, you know. Yeah. Is it feeding other pages? What impact? I don't know, because technically she should have caught like, let's say that she truly thought this was the right number. If she's confirming that the NAV package is right once they send it, it would have either been resolved because she caught it then, or maybe she updated NAV with the wrong figure. To me, that's the bigger concern is, did you update NAV with the wrong figure? But most likely what happened is it's one of those discrepancies that popped up somewhere, but just wasn't actioned, you know. But either way, we'll figure that out. We need to have a fail-safe. This is scary. Any human intervention is no bueno. I know. Yeah. All right. We'll see what she says. Even if she doesn't say anything of value here, we'll probably still want to clear it with Balloon. Yeah, that's a pretty significant number. Anyway, he's on a cruise to some amazing island from an island to an island. That sounds fun. Yeah. All right, cool. I think that's enough excitement for today. Totally. All right. Thanks. I agree. Thanks. Okay, cool. Thanks, Dan. Bye.

Sources:

* [Fund Sweeps \- 2025/07/31 13:59 MDT \- Recording](https://drive.google.com/open?id=1mhMTy-6CnfTsl3m_mRp2K_A0zEQvwd0a)