---
type: llm
focus: trace
weight: 1
---

The publish of the order.paid message to the queue is drawn as an asynchronous message (open arrowhead, for example -) in Mermaid), or, if drawn as a plain call because the code awaits it, the output explicitly notes the discrepancy with the code comment that says it is not awaited and the consequence (a publish failure fails the request after the order is saved as PAID).
