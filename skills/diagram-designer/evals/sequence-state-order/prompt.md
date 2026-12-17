---
tags: [diagram-designer]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

đây là module đơn hàng trong thư mục src/ (nestjs). vẽ giúp mình sequence diagram cho luồng thanh toán đơn hàng (POST /orders/:id/pay) và state machine cho trạng thái của đơn hàng. dùng mermaid để nhúng vào docs, vẽ theo đúng code hiện tại nhé

Input files: src/order.status.ts, src/order.controller.ts, src/order.service.ts
