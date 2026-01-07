# BackOffice - How to Initiate an Internal Transfer

Internal transfers are not very common but may be required when assisting clients in moving funds between their own accounts within the platform. For example, a client may request to transfer assets from a Vault account (custody only) to a Pro-Trading account, or vice versa.

These transfers must always remain within the same client profile and are executed in BackOffice to maintain a clear audit trail. Client authorization is required before actioning any transfer.

It is important to note that internal transfers are processed as on-chain transactions, meaning they are broadcasted to the network and subject to miner/network fees. Once the transaction is submitted, the system automatically generates a notification email from the backend informing the client that their funds have been moved. This is triggered by default and cannot be disabled, so it is best practice to notify the client in advance to avoid confusion.

---

## Steps

1. In **BackOffice**, navigate to **Crypto** section from the left-hand menu.  
2. Select **Customer Internal Transfer**.  
3. (Optional) Click **Transfer All Assets** if you intend to move the client’s full balance including all currencies available.  
4. Complete the required fields:  
   - **Account Number**: The source account (prefix TR/CU).  
   - **Destination Account**: Select the target account (only internal accounts for the same user will appear).  
   - **Customer Description**: Short note visible to the client (purpose of transfer).  
   - **Comment**: Internal note (for staff only).  
5. Click **Review & Submit** and confirm the transfer on the next screen.  

---

## Important Notes

- A **Quorum activity** will be created. Another team member must approve the transaction before it is finalized.  
- These transfers are **on-chain transactions** and will incur network (miner) fees.  
- Clients will receive an **automatic email notification** once the transaction is completed. Always notify the client beforehand to avoid confusion.  

---

## Screenshot Context

The screenshots show the **Customer Internal Transfer** interface in BackOffice:

1. **Navigation**: Left sidebar → Crypto → Customer Internal Transfer.  
2. **Form fields**: Source account number (TR/CU prefix), Destination Account, Asset, Amount, Waive Fees, Customer Description, Comment, Fee.  
3. **Buttons**:  
   - **Transfer all assets** (moves full balance).  
   - **Choose Account** (to confirm the selection).  
4. **Highlighted fields**:  
   - Account Number field highlighted in red.  
   - Action buttons (e.g., Choose Account) highlighted with arrows.  

![Customer Internal Transfer Screenshot 1](9da75683-8902-4c2f-bf31-336eb8a13f67.png)
![Customer Internal Transfer Screenshot 2](Screenshot 2025-10-04 at 01.22.45.png)
