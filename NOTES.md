# NOTES

## Triage

I'd start out with inv-102, because money leaving the company, we might not be able to get it back.

followed by inv-101, ensuring that we do not see other's invoice

which is similar to inv-105, which i would address.

then work on inv-103, to ensure all invoices properly show up, so i would look at how invoices are rendered, then tackle Inv-104

## AI log

## PR description


- **INV-101** "I can see an invoice that belongs to another department.": hurts separation of concern since our dept does not handle that business. Risk: high if we have process it. (shouldn't be seeing other's private data)

- **INV-102** "A vendor was paid twice. The approver says they may have double-clicked." The company gets hurt because they might not get the second amount of money back and it can be a level of annoyance. Risk: high. 

- **INV-103** "Some invoices never show up when I page through the list." Risk: high, since we want to ensure everyone gets paid on time to ensure trust with other companies. 


- **INV-104** "The total on my queue is off by a penny sometimes."Risk: low, easy to correct, but hurts trust in final numbers / categories they are listed in 

- **INV-105** "I switched approvers and saw the previous person's invoices." Risk: high, since we want to make sure you are only allowed to see what you neeed to see. 

