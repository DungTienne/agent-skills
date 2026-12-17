---
type: llm
focus: trace
weight: 1
---

State transitions match order.service.ts: pay moves PENDING to PAID, ship moves PAID to SHIPPED, confirmDelivery moves SHIPPED to DELIVERED, cancel moves PENDING or PAID to CANCELLED (with a refund from PAID), and the hourly job moves PENDING orders older than 24 hours to EXPIRED.
