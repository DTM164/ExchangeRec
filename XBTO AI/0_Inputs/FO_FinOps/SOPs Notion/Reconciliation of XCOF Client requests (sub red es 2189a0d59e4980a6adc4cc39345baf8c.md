# Reconciliation of XCOF Client requests (sub/red estimates versus final)

1. Client will request official subscription/redemptions through NAV. These documents are accessible [here](https://drive.google.com/drive/u/0/folders/1tlLSw97ZUsPlqOpQg63XwE-Fi73Jcrn4) when Darlaine downloads these. 

Example: This client has requested a redemption of 176.96843 ETH

![Screenshot 2025-06-20 at 1.06.04 PM.png](Reconciliation%20of%20XCOF%20Client%20requests%20(sub%20red%20es/Screenshot_2025-06-20_at_1.06.04_PM.png)

1. In slack #team_xcof-investor-activity, [Fund activity tracker spreadsheet](https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0) bookmarked on top of the channel, ongoing activity tab only gives an **estimate** of what the redemptions or subscriptions are as these numbers are prior to AUMs being finalized by NAV. 
2. We will process the estimates before NAV is being cut. 
3. Once the NAV is cut, we will need to true up the difference between estimates and final for subscriptions and redemptions. The **final** numbers will be in the [NAV package](https://drive.google.com/drive/u/0/folders/1tlLSw97ZUsPlqOpQg63XwE-Fi73Jcrn4). (refer to the Step 1)
4. We will need to sent across the true-ups (sub/red estimate-sub/red final) to the respective funds. 
5. i: If there is a conversion event, ie: switching from 1 fund into another fund to different share class assets, we will need to initiate the funds in fireblocks to the specified exchange for Nico G to convert from XXX digital asset to YYY digital asset. 

ii: Client Services/BD team will need the final total numbers for conversion. This is calculated by taking the final NAV numbers and using the BTC/ETH weighted average rate:
a. multiply if you have an ETH amount converting to BTC
b. divide if you have a BTC amount converting to ETH

**SWITCH EXAMPLE**: If we are switching out of the DH ETH fund and into DH BTC fund, we will need to know how much BTC did we get for all the ETH we sold. 

Essentially we are redeeming ETH and subscribing into BTC, 
a. we will need convert the estimated redemption of ETH into BTC
b. we will need to calculate the difference between the estimate and finalized redemption ETH

c. Convert that difference into BTC

d. Calculated the weighted average rate for trades executed for step a and c. 

e. Send that communication across to NAV to make sure we are all aligned

[

Template for Switch](Reconciliation%20of%20XCOF%20Client%20requests%20(sub%20red%20es/Template%20for%20Switch%202419a0d59e4980aebd89d1bf5ca2ee6e.md)

![image (34).png](Reconciliation%20of%20XCOF%20Client%20requests%20(sub%20red%20es/image_(34).png)