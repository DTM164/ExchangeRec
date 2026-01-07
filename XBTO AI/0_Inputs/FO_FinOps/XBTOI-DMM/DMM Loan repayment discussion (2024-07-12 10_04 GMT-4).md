Summary

The discussion focuses on the loan repayment process, specifically addressing how to handle loan data in the systems, ensuring everyone understands the process, and calculating profitability when a loan is repaid. A key challenge is that the loan data in the systems is on a third party, and the data flow and cycle are not properly followed.

The participants discuss a scenario involving a loan with an option that has two different pricing legs (0.5 and 1).

**Loan Repayment Process (Scenario 1: Not In the Money)**

* When the loan is not "in the money" (e.g., price is 0.3), repayment of 100,000 Atlas is due to the provider/token issuer.  
* Allan Van Der Meer explains that if they are not in the money, they generally build up the inventory, collate the inventory, and send it across. The repayment is recorded on a page on the portal called "OTC loans".  
* Douglas Comin notes that Allan Van Der Meer automatically knows the expiry date, and Allan informs Douglas whether or not they are exercising the option.  
* If they are not exercising and are short on inventory, they enter into a T-WAP (time-weighted average price) a few days before expiry to buy the residual Atlas. Repayment is generally in the coin (Atlas) because that is what the ultimate issuer wants.

**Options and Loan Structure**

* Douglas Comin clarifies that the options give the right to buy a certain amount of coins at a certain price and that they choose whether to exercise.  
* The overall contract is a one-year market-making service agreement, where the loan is secondary. There are four 90-day options, and a premium is paid for each option.  
* New contracts structure the loan over a year, with the option to repay one-fourth of the loan every three months. Douglas Comin explains that exercising the option reduces the loan amount for the remainder of the loan term.  
* Allan Van Der Meer explains that upon initial loan receipt, the full value is input into the portal. On a quarterly basis, if they are out of the money, they record the loan repayment and update the DMM activity page for the new option. If they are in the money, they update the DMM inputs, which tracks the P\&L.  
* The premium is paid for the right to the option, and it is essentially a loss.

**Next Steps**

* Loic Bravetti states that the profitability should be calculated when the loan is paid. He suggests a session with Douglas Comin and an attorney to discuss the accounting treatment of the optionality.  
* A meeting with Allan Van Der Meer and the tech team (including Greg and Vassal) is needed so the tech team can understand how to get the information into their system.  
* Douglas Comin is asked to define the requirements and provide clear examples for a P\&L tracking tool to be implemented by the tech team.

---

Full Transcript

**Loic Bravetti:** Doug, we started to do this balance sheet, are you okay to look at all the profitabilities of all of the deals? One of the unknown in terms of Greg is regarding the loan data. The loan data in the systems is on a third party, but the flow of the data, the cycle, is not really respected. So the goal is basically to very much understand the issue. So with the tech, we do not understand the process completely. So the first step is just to make sure that everybody understands the process and when we repay the loan, what is happening, who is doing what? And then we can think about the recording of the data. And then what is recorded is the profit? It will be useful to basically show the possibility because the profitability should be calculated when we repay the loan. Is it clear? Okay, so scenario one. I just put something forward, so 100,000 Atlas, an option with two legs, two different pricing: the 0.5 on one. And then scenario one is basically on the repayment of the loan. The option is not in the money on the price that is 0.3, so you need to repay basically 100,000 Atlas to the provider. My understanding here on Allan is that the money basically comes from Atlas to the token issuer directly.

**Diana Sung:** Allan might be.

**Loic Bravetti:** Okay, the.

**Douglas Comin:** What do you mean?

**Loic Bravetti:** Do you know that? Okay, so the loan needs to be repaid. Okay, so there is no extension under the cycle. We pay 100,000 Atlas to the token issuer. What is the process on that? Is this just a loop basically repaying directly at the date of the loan is finished, seeing basically on the way out of the money the option is finishing today? It just goes on basically sending the amount of Atlas.

**John Liatos:** Types.

**Loic Bravetti:** How is it initiated? So what is the relationship between can you guys just tell us physically what?

**Douglas Comin:** Like, so you mean if you are not in the money?

**Loic Bravetti:** Yeah, so the.

**Douglas Comin:** Yeah, I can.

**Loic Bravetti:** Can you see the screen Allan? Are you?

**Douglas Comin:** I can see the screen perfectly. I was not too sure to understand the precise question that the.

**Loic Bravetti:** Yeah, that's why.

**Douglas Comin:** Basically like, yeah.

**Loic Bravetti:** No, it's just so, okay, so the loan is finishing today. You are not in the money. You need to repay 100,000 Atlas to the token issuer. Who is doing that and who is the swap? My guess is Allan is sending the money to the token issuer today.

**Allan Van Der Meer:** Right, let me give an overview of pretty much what happens.

**Loic Bravetti:** Okay, on anything physical.

**Allan Van Der Meer:** Yeah, so if we are not in the money, we have generally built up the inventory. So the inventory, we are going to collate and then we are going to send it across. And we have various spots that we actually input this data. And so when we have this, we have a page on the portal called OTC loans and we will record the repayment there.

**Loic Bravetti:** Don't go to the recording. I just want the action. I do not care about what is recorded. I understood.

**Allan Van Der Meer:** We would send the coins, would collate from the various exchanges and then send across the coins to the party.

**Loic Bravetti:** Okay, and who is telling you you need to repay this date?

**Allan Van Der Meer:** The option agreement.

**Loic Bravetti:** So, it is Doug, but because Doug, you also do that. So you said, "Hey guys, it's finished. You need to repay. You need to repay this date."

**Douglas Comin:** I mean everybody. Yeah, I mean the fact that we have expired an expiry is known by everybody. It is not me telling Allan. Allan knows by himself that we have an expiry. The only thing is that Allan tells me, "Are we exercising or not?" By telling if we are, we just want to have enough coins to send back basically, that is just my priority and then he sends some mix of dollars and of coins if we do exercise. Yeah, it is pretty straightforward, pretty simple.

**Loic Bravetti:** Okay, and let's imagine you do not exercise. We have to make some inventory of Atlas on USD. Who will transfer the USDT to Atlas on exchange? Is it Nico or do you?

**Allan Van Der Meer:** I think maybe Doug, what is also helpful is if we give them some background. So, a few days before if we are short on inventory and we are not going to exercise, you guys enter into a T-WAP essentially to buy the residual Atlas from what I have seen, so we will make sure that we have those coins. If we are not exercising, we have an obligation to repay in Atlas. Generally, I have not seen any case where we exercise and we repay a mix of currencies. Generally, it would just be in the coin because that is what the ultimate issuer wants. Doug, feel free to chime in if there is anything that I am saying that is incorrect or where you have seen something a little different.

**Douglas Comin:** No, no, I mean, we had some partial, I think not partial, but it is like when we have multiple strikes, like if we end up in between strike, like the scenario two that is on the screen that happened. It is possible as well and we send them some USD and some coin.

**Loic Bravetti:** Okay, when you exercise an option on this is for my understanding, Doug. You exercise an option because they give you the option. You receive dollar and then you need to send dollar or is it discounted from the price you owe them because they give you the option, right? Can you give me the?

**Douglas Comin:** I have the right to buy a certain amount of coins at a certain price. In this example here, I have the right to buy 50,000 at 0.5 and 50,000 at one. And I choose. I choose. It is simply I choose, and I have the right to be stupid. I have the right, like if the stuff is trading at 0.1, it is super out of the money. I have the right to be stupid and to buy the price that they are in the market, there is no problem about that. So I tell them this is the mix.

**John Liatos:** Doug, is there any kind of policy where, obviously you have the right to be silly or whatever, but is there any kind of policy that you have where you would ultimately, like for instance, this is in the money by a penny, is this even worth the exercise here in scenario two?

**Douglas Comin:** That would depend on our inventory and because all of the coins that we do are typically very liquid. So, let us imagine it is directly trading at 0.1, but there is no liquidity. I need to and I have a low inventory for reason X, Y, and Z, I will need to be buying all those coins and there is a big probability that by the time of the buying, I end up above 0.5 or above one. Then it is safer to say, "Okay, fair enough. We got it wrong this time. Let us move on with the call and I exercise my call and let me be done with it." This is why we would potentially be stupid. But otherwise because of the nature of options, it is a linear process in time. It is not on day minus one and we do not wake up and ask, "What is our inventory?" It is a linear process on day one up until the day of expiry and the delta is going to adjust itself. Yes, it will be. It is operational risk that we have and this is the nature of an option. But 99% of the time it is just going to be very simple. The question that is more difficult is if we are right there, right at the money. If it is trading at 0.5 on day minus one, typically that means that we have 50% of the inventory and we have the rest in delta. So the day of itself we might do a partial of the leg, and I have the right to buy up to 50,000 at 0.5. I am just going to say, "Okay, I have already 25,000 inventory. I am going to just buy another 25,000 from you at 0.5." So I do a partial exercise of that particular one. For us, it is very simple.

**Loic Bravetti:** Okay. That is it. So basically the loan can be repaid in dollar or in Atlas if you are in the money with the level that you want and you decide. And if you choose to not exercise or if you choose to exercise, but basically you have Atlas for repayment, there is this little process that needs to be put in place between Allan and yourself to basically create a T-WAP in order to buy in Atlas to fulfill the repayment.

**Douglas Comin:** Even that, it takes multiple days. It is a common process. It is not like we wake up one second before the expiry. It is something that you know. Basically what happens on the day of expiry and the day before, so day before I say to Allan, "Okay, it looks like good," just as a courtesy. And on the day of expiry I send an email saying, "Hey Allan, this is something you can send to the client." I mean, Miller sends it or Allan or whatnot and I say, "Dear client, I exercise this and our option was this, therefore I will give you buyback X amount of Atlas and Y amount of dollars." And then someone else takes it from there to send the USD on the correct address, the Atlas on the correct address, and that is it.

**John Liatos:** Yeah, so it sounds like it is very good. But just one quick question, in most scenarios with these contracts, the vesting date is essentially the end of the contract. You cannot obviously exercise anything beforehand. Is that sort of the case?

**Douglas Comin:** You could, I mean, there is zero upside for us to do so because you essentially lose days of optionality. So I do not see why we would do that basically.

**John Liatos:** Okay, yeah, I was just asking the question. So there is some flexibility, meaning that it is not just the end of the contract term where that sort of option vests, so to speak.

**Douglas Comin:** No, it is in the contract. It is strict, it is that particular day in the contract. However, you can communicate. The lines of communication are very open with the client. They are not professional option traders. I mean, if we go, it is cool and whatnot. But in the contract, it is the day of. I mean, I can ask anything. Anything is possible in the world, but there is going to be zero value. That makes no difference to me, but yeah, we have just one paper.

**John Liatos:** Yeah, Douglas, part of it is trying to explain this to the investor and just to have them explain it because when they look at it, if you read the agreements, at least most of the ones that I have read, the option is really just sort of a repayment tool. It is part of the loan repayment is the way it is sort of written. So yeah, that is the reason for all the dumb questions.

**Douglas Comin:** No, but it is even more than that. It is one contract, not just with the loan, it is one contract of service. First of all, the service is the market making that we provide the client with the key performance indicators (KPIs) and with the uptime. This is the service that we provide to the client. But the loan is secondary to that. So the object of the contract first and foremost is what is the service that XBT provided to the client? And this is the market making. So we have KPIs, we have uptime. For us to be able to market make, we have to have the coins. Otherwise, you cannot sell the coin if you have zero inventory, right? So there is a loan. They make you long in order for you to fulfill your obligation as a market maker, right? This could end here and we would have for that service a fee like a retainer. So you pay us $1,000 per month and we do that. But instead of that, we say no retainer, but we have the right at the end to buy your coins at price X, Y, and Z.

**Loic Bravetti:** As you give this optionality of repayment. I do not think, even if you discuss with a client with the current contract you have and they say, "Yes, no issue, you can list it on the market on secondary markets," I do not think you could because of the contract you have. We do a contract because the background of this is in terms of accounting, how we treat this object. To give you a bit more details, if we do something that is different from what we read on the contract, I think we should challenge the contract. What do you think, John? It is a fair point.

**Douglas Comin:** It is the case. We do pay for the option.

**Allan Van Der Meer:** Yeah.

**Douglas Comin:** Yeah, correct.

**John Liatos:** Because the agreement that I read, I think I have only read one or two, it is not necessarily written that way.

**Loic Bravetti:** It is not in.

**Allan Van Der Meer:** Which one of you guys have been reading that might give us insight because the contracts have also changed.

**Loic Bravetti:** Yeah, the last one normally.

**Allan Van Der Meer:** What is the last one just for the avoidance of doubt?

**Loic Bravetti:** Let me check.

**Douglas Comin:** The fees we paid zero, but the last Star Atlas we paid like 5,000 and 3,000, something like that for options and fees.

**Allan Van Der Meer:** Yeah, there is a key page on the contract right at the end which stipulates everything and it stipulates the price. What was it? It is at the money plus like 10 or 20%.

**Douglas Comin:** Yeah, that is all the ladders of the strikes and then there is a premium.

**John Liatos:** But you are saying Allan, that premium is somehow linked to that option?

**Allan Van Der Meer:** Exactly because the option contract is done for every 90-day period, right?

**Douglas Comin:** We have a one-year contract to make market that the service we provide, and then we have four 90-day options and we pay for each of those options.

**John Liatos:** So you have one of the later agreements?

**Loic Bravetti:** Can you guys see this? It is the last one. This was done for Lumiring.

**Douglas Comin:** Lumiring, I do not think we have made anything.

**John Liatos:** Yeah, so this is the one I think I saw.

**Loic Bravetti:** There is a payment actually. Let me check. You see first liquidity consulting and loan agreement.

**Douglas Comin:** So there are the two steps exactly, that is what I am.

**Loic Bravetti:** Yeah.

**Douglas Comin:** The service is.

**Loic Bravetti:** You have the loan and then.

**Douglas Comin:** You provision, yeah.

**Loic Bravetti:** Maybe this one you don't look. You have here in terms of an option.

**John Liatos:** Yes, so this is not the one then.

**Loic Bravetti:** You are right. Okay.

**John Liatos:** That I think was maybe. Yeah, so because this is clearly stating that there is consideration for the option.

**Allan Van Der Meer:** Loic, go to the back page right at the end because that is what I found super helpful when reading these agreements. All the pertinent terms are in a single one page essentially. All the important stuff is literally summed up on one page. So if you keep going right at the end, keep going, no, no, past the signatures. Next one down, okay, cool, so that is schedule A. Keep going, schedule B. Scroll down a little bit more. There we go, schedule D. Have a look at this. That pretty much sums up the bulk of it. I mean when I want to view the whole contract, I look at this as well because here we go. It gives you the strike price at each of the option dates. It gives you the loan repayment date. It gives you the premium for each option.

**John Liatos:** And we are obligated to the premium no matter what, right?

**Allan Van Der Meer:** Negotiated based on the past, given the current market conditions.

**Loic Bravetti:** Because you pay. Okay, so you pay your premium each time, not when you exercise.

**John Liatos:** Allan, this is this is kind of the way forward, this agreement?

**Allan Van Der Meer:** Essentially, yes.

**John Liatos:** This is kind of what we have. Okay, yeah, because I have looked at a few different others. So this is extremely helpful.

**Allan Van Der Meer:** This page for me, this is one of the main ones that I look at as well. The previous agreements are still being worked on, but these give you all the details. It is that one fact page summary pretty much of the contract. It is just great to look at because of.

**John Liatos:** Yeah, this is helpful.

**Loic Bravetti:** We dedicated a bit.

**Allan Van Der Meer:** What are you guys doing? Because I am super lost from the overall intro to where we have ended up now.

**Loic Bravetti:** We basically devoted quite a lot on what we wanted to do.

**John Liatos:** Yeah, that was my fault. I apologize.

**Loic Bravetti:** No, because it is another thing we have. To be completely transparent, because of this optionality, you have a defense if you consider the option as a repayment of the loan, or if you consider the option as a standalone object.

**Allan Van Der Meer:** A financial instrument with an embedded derivative, right?

**John Liatos:** In some of the agreements Allan, early on, there was no correlation between a premium, I cannot remember the deal, and the actual option. The option was written into the loan repayment, so it was looked at as sort of a tool to repay.

**Allan Van Der Meer:** It is still an option because we could have walked away as well. I am happy to look in and do a deep dive with you on that, John. Sounds great.

**John Liatos:** Yeah, here we are actually, no matter what, we have to pay for that option in this kind of current structure. Anyway, I do not want to hold it up any more time. I am just trying to green on this.

**Loic Bravetti:** It is very important. I think we should do a session on that with a lawyer also. I think it is a subject. Okay, guys, so the next part is the extension of the loan. In this instance, you have different scenarios. Correct me if I am wrong, at the end of this three months, scenario two, let us imagine you are in the money. So it makes sense to exercise your option. So Doug, you exercise the option, the 50,000 Atlas at 0.5. You send 25,000 USD and you will receive 50,000 Atlas, correct?

**Douglas Comin:** No, you just deduct that number from the loan.

**Loic Bravetti:** Yeah, but you extended because you continue for the next cycle.

**Douglas Comin:** You reduce the amount of the loan?

**Loic Bravetti:** So basically, at the end of the cycle, three months, the loan we know we will go with another cycle, but I have the option to basically exercise my option, which is what you do in this instance. And so you send 25,000 USD and you receive 50,000 Atlas, right?

**Douglas Comin:** You do not need to receive it. You just reduce the loan amount by 50,000 for the remainder of the time of the loan.

**Loic Bravetti:** So your next cycle loan will be automatically reduced, knowing that you are starting a new cycle when you receive a new option.

**Allan Van Der Meer:** Let us go to that one page summary of the contract and let us talk through an actual example, and then maybe we can show you in that example because I think there might be a little something missing.

**Douglas Comin:** Good idea.

**Allan Van Der Meer:** Okay, right, so when we look at this example, we received 12.5 million. Our first option cycle runs for 90 days and this covers an option for 3.125 million. That portion there is the option. If we exercise, our loan value of the 12.5 is reduced by that 3.125. We still have a loan outstanding. We essentially received that option at the start date of the contract. That is when we receive it.

**Loic Bravetti:** This is interesting because the other contract, yeah.

**Allan Van Der Meer:** That is how it is better to look at it. The option might be perceived as a repayment method, but it all depends on where we stand at the 90-day period, right? I see where you were going, Loic, in your example. You assumed we repaid the whole loan, but what we were doing is we were paying.

**Loic Bravetti:** I thought the loan was getting finished and then extended, finished, extended, finished, extended. This one is different. Okay, so basically here in this new contract, you have a loan for a year. Every three months you can only pay one-fourth of the loan.

**Allan Van Der Meer:** Exactly.

**Loic Bravetti:** So it means that it takes money out of the project. It is impossible because you still have liabilities. So we go back to the same issue.

**Douglas Comin:** It is always difficult. We are running long on USDT soon. It is something to do with the contracts.

**Loic Bravetti:** I thought we chose to do like three months, three months, three months, and every three months you can replace the loan.

**Douglas Comin:** You can because we make on our gamma every three months but not in between.

**Loic Bravetti:** Look here, it is a special repayment, right? You still have your loan, your loan is 12 months here. What I thought the new contract was basically that we have four cycles of three months. This is how it was presented to me, four cycles of three months, and at the end of each cycle you basically start a new loan with a new option. What is happening is actually at the end of the period you can basically just exercise your option of one-fourth of the loan so you can repay basically one-fourth of the loan. But you still have all of these parts, so basically you are stuck for your.

**Allan Van Der Meer:** We still have options to cancel with written notice for 30 days.

**Loic Bravetti:** I know, it is more about technologies because how do you take those out of this type of deals?

**Allan Van Der Meer:** It depends what has happened, right? If you are sitting and you have exercised the option, you are sitting with 3.125 Lumiring that you can sell.

**Loic Bravetti:** Okay, so you repay the portion of the loan, exercising the option, and basically you take the profits on this repayment of this portion?

**Allan Van Der Meer:** If we look at it, and Doug, please speak up if I am saying anything incorrect. We pretty much make sure from what I have seen that when we are close to the 90-day expiry that we have the full value of the loan within as physical, at least when we repay. If we are going to exercise, we generally sold a portion of it right before expiry. And then would be sitting with a delta. We would be still long a few thousand Lumiring, which is essentially our profit. We can realize on that first option contract. That is how you can realize, and then you need to look at what is our position of Lumiring today versus what is our residual loan balance? At the end of the 90 days, we probably got slightly above.

**Loic Bravetti:** If you are doing it on the whole lot, you expose yourself to a risk of losing money, meaning to inject money to your dealer, which is actually what could happen to the deal. We are above, but because we took USDT, you might need to inject USDT in the dealer again.

**Diana Sung:** You also have to support the premium, right? Because premium is a lost deal. Well, it is a small amount, but you are essentially losing the premium every option.

**Allan Van Der Meer:** Yeah, but the premium is for the right.

**Loic Bravetti:** Okay, so in the system now, it means that you have the 3.125 Lumiring dates and the 3.125 Lumiring, that option, etc.

**Allan Van Der Meer:** Yep, so we track all of this in the portal. On initial loan receipt, we input that full value. Then on a quarterly basis, we either repay and we track that. Depending if we are in or out of the money, it depends if we have another action. If we are out of the money, we just record the loan repayment and then the guys update for the new option on the DMM activity page. Then where it is in the money, we update on the DMM inputs, and that tracks the P\&L that we made on that as well. I have an Excel workbook where I can show you where everything is tracked on the different scenarios. Happy to send that across.

**Loic Bravetti:** What drove this discussion was me asking if we could see a balance sheet per deal, which is what you described a few minutes ago.

**John Liatos:** It sounds like Allan has that.

**Loic Bravetti:** Yes, but the tech guys do not. So my point is we need to meet them, Allan. You need to meet with them to understand how they can get the information on their own system.

**Allan Van Der Meer:** Just let me know if you want me to chat. Happy to chat because a lot of this data is captured. It is just communicating with everybody and making sure that everybody knows where it is because I know a few of these systems. Not everybody knows about them.

**Loic Bravetti:** Let us do a session with Greg and Vassal then. There was one that did not know.

**Allan Van Der Meer:** Sounds good.

**Loic Bravetti:** So cool, because if you have that, then we have the view that we want. And then there is a question of do we create a sub view, which is when the loan is partially repaid, we take the profit there instead of on the whole thing. Okay, guys.

**Diana Sung:** Allan, you mentioned, is it true that everything flows through Fireblocks and you could get a lot of the information from Fireblocks?

**Allan Van Der Meer:** Not everything flows through Fireblocks. It is all dependent on whether the coin is supported by Fireblocks. So, for example, some coins will not flow through there. That will be less than just on the exchange, and then they will impact whether we take the full value of the loan as well.

**Diana Sung:** Okay.

**Loic Bravetti:** Okay, guys, I think this session was good for us for understanding. Thank you very much for that.

**Allan Van Der Meer:** No, all questions are good.

**Loic Bravetti:** It is good, and I think I might update my spreadsheet to the case of the new contracts, to describe the different stages with an example on the different scenarios. I just want to make sure that we can reflect that in terms of system, in terms of P\&L. Doug, we mentioned with Nico that we need a P\&L tracking tool. And you mentioned it is one day, but we need to work on that. We need to put the requirement, and we need to do some work to get there, because we need to write to those guys what we want. I need to be very clear with examples. If you could start to do that for next week, I think we could.

**Douglas Comin:** No problem.

**Diana Sung:** Do we want to send the P\&L requirements to Greg?

**Loic Bravetti:** Yeah, let us do it.

**Diana Sung:** Thanks, everyone.

**Loic Bravetti:** Bye, guys.

**Allan Van Der Meer:** John, if you got any questions.

**Loic Bravetti:** Thank you very much, guys.

Sources:

* [DMM Loan repayment discussion (2024-07-12 10:04 GMT-4)](https://drive.google.com/open?id=1ke37nxzU1HpSg7bLpCZk7U9kaGawWOKL)