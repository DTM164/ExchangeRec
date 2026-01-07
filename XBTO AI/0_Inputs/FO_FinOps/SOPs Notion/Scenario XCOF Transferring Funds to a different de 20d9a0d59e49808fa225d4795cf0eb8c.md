# Scenario: XCOF Transferring Funds to a different denomination

**Overview**: An investor would like to transfer from one fund over to another fund with a different underlying asset. ie: Trend USD —> Trend BTC. 

In order to do this, we will need to forecast a conservative estimate amount to move which factors management and performance fees over the time period that the investor participated in the fund they are looking to exit. 

**Frequency:** Monthly, this is done on the last day of the month after 4PM EST/5PM Bermuda.

1. **Look for Figure**: From the prior month ending balance: [Investor Capital Roll —> Ending Balance](https://drive.google.com/drive/folders/1_ppLVK-bpESJiBysQFFbDKMYU4k7iXqU) (Column N) , filter by investor
2. **Look for Figure:** In Mobo TG Bot —> Command /p to obtain MTD% 
3. **Calculate Investor’s current position:** Multiply Investor’s prior month ending balance* MTD% = Investor’s estimated/anticipated total position (*inclusive of month to date return)* **needed to calculate 4b
4. **Calculate Fees: To back out fees from the move over to the new fund, refer to the chart of management fees per fund. 
Note: Performance fees paid out on a quarterly basis. Mgmt fees on a monthly basis.**
    1. (Investor’s current month estimated gains * performance fee percentage) = estimated performance fee.
    2. (Investor’s current month estimated EOM balance * mgmt fee percentage)/12 monthly basis = estimated management fee

| **Fund** | **Management Fees** | **Performance Fees** | **Share Class** | **Asset** |
| --- | --- | --- | --- | --- |
| XCOF Trend USD | 2% | 20% | B | USD |
| XCOF Trend SOL | 2% | 20% | B | SOL |
| XCOF Trend BTC | 2% | 20% | B | BTC |
| XCOF Trend ETH | 2% | 20% | B | ETH |
| XCOF DH BTC | 1% | 10% | B | BTC |
| XCOF Original | 2% | 20% | B | USD |
1. **Calculate:** a buffer to account for any market volatility till we receive final numbers from NAV agency
Investor’s current month estimate EOM - both fee types * 5% Conservative Shave 

# XCOF Swapping from one fund to another

1. For Redemption or Swap transfers, provide the transaction hash in column J of the activity tracker. The trans hash is required for Fund admin’s records and AML procedures.

2. Ensure the Fireblocks notes include the nature of transactions and investors name. 

Sample: XCOF Trend USD Redemption <Investor’s name>.

a. If the transaction is a combination of multiple investors’ redemptions sweep, include in the FB notes all the investors names and the amount for each.
Sample:  XCOF Trend USD Redemption Sweep <Investor 1><amount1> & <Investor2><amount2>

b. If the transaction is a swap of funds transfers and combination of multiple investors, include in the FB notes the source & destination and the investors names and the amount for each.
 Sample: “Transfer from <insert originating fund> to <destination fund> (<investor><amount> & <investor><amount>)