# Drawing Rules Research: UML Sequence Diagrams and UML State Machine Diagrams

Purpose: source material for an authoritative "how to draw diagrams correctly" skill for Claude.

Method and confidence:
- Sources were searched and fetched on 2026-12-17. Each rule is tagged by source strength.
- **[SRC]** = stated in at least one fetched source. **[STD]** = standard UML 2.x knowledge that I did not verify in a fetched text in this session. Verify [STD] items against the OMG UML 2.5.1 spec (formal/17-12-05) before hard-coding them into the skill.
- The OMG PDF itself was not retrieved. The uml-diagrams.org pages failed with certificate errors and were not read in full. The OMG spec page was found but not read.
- Practitioner conventions (layering, lifeline count, naming) are labeled **[CONV]**. They are not part of UML and must be presented as house style, not as the standard.

---

## PART 1. UML SEQUENCE DIAGRAM

### 1.1 Purpose, when to use, when NOT to use

- Purpose: show how participants (objects, actors, components) exchange messages over time for one interaction. It is the most common UML interaction diagram. [SRC: uml-diagrams.org intro; Wikipedia; IBM]
- Use when:
  - Documenting one use-case scenario (main success path, or one alternate path) end to end.
  - Showing the call flow through layers for one API endpoint or command.
  - Showing protocol-style exchanges (login handshake, payment callback, retry).
  - Explaining who is responsible for what at runtime.
- Do NOT use when:
  - Describing the lifecycle of one object across many events. Use a state machine. [SRC: uml-diagrams.org state intro]
  - Describing a business workflow with branching and parallel activities across many actors. Use an activity diagram. [CONV]
  - Describing static structure (classes, attributes, relations). Use a class diagram. [STD]
  - Showing every method of every class. A sequence diagram shows one scenario, not the whole system. [CONV]
- Scope rule: **one scenario per sequence diagram.** Do not combine unrelated use cases in one diagram. Use `alt` for the variants of one scenario, not for different use cases. [CONV]

### 1.2 Notation elements

| Element | Meaning and drawing |
|---|---|
| Frame | Rectangle around the whole diagram, with header `sd <Name>`. Names the interaction. [SRC: Visual Paradigm] |
| Lifeline | Rectangle head with `name : Type` (e.g. `:AuthService`, `order:Order`, or `:Order` for anonymous). A dashed vertical line below it shows existence over time. [SRC: Wikipedia; VP] |
| Actor | Stick figure. Represents an external user, device or system. Placed as the leftmost lifeline. [SRC: VP] |
| Stereotyped lifelines `<<boundary>>`, `<<control>>`, `<<entity>>` | Robustness/Jacobson-style roles: boundary = UI or external interface, control = coordinator/controller, entity = persistent data. [SRC: VP lists them as lifeline variants] Note: these stereotypes are a convention, not core UML semantics. [STD] |
| Activation (execution specification) | Thin rectangle on a lifeline. Its top and bottom mark start and end of the processing that handles a message. [SRC: Wikipedia; VP] |
| Synchronous call | Solid line with **filled** (solid triangle) arrowhead. Caller waits for completion. [SRC: Wikipedia says "solid arrow heads represent synchronous calls"; STD for filled-head convention] |
| Asynchronous message | Solid line with **open** arrowhead (stick arrow). Caller does not wait. [SRC: Wikipedia; STD] |
| Return message | **Dashed** line with open arrowhead, pointing back to the caller. [SRC: Wikipedia "dashed line" for return; VP "Return passes information back to the caller"] |
| Create message | Message with arrowhead aimed at the lifeline head, which is drawn lower at the point of creation. Label usually `<<create>>` or `new`. [SRC: VP "Create: instantiates the target lifeline"; STD for arrow style] |
| Destroy | An X at the end of a lifeline, with the dashed line stopping there. Should be caused by a message. [SRC: Wikipedia; VP] |
| Self-message | Arrow that leaves and returns to the same lifeline. Draws a new, nested activation box on top of the current one. [SRC: Wikipedia; VP] |
| Found message | Message with a filled black dot as its source. Sender is outside the diagram or unknown. [SRC: Wikipedia ("found messages originate from a filled-in circle")] |
| Lost message | Message whose receiver is unknown or never receives it. Drawn ending at a filled black dot. [SRC: VP "Lost: known sender, never reaches a receiver"; the exact symbol is STD] |
| Gate | Connection point on a frame or fragment boundary for a message that crosses it. [SRC: VP] |
| Combined fragment | Rectangle with a pentagon tag in the top-left corner holding the **interaction operator**. Operands are separated by dashed horizontal lines. Each operand's guard sits in `[ ]` at the top of the operand. [SRC: IBM; VP] |
| Interaction operators | See 1.2.1 below. |
| Interaction use (`ref`) | Frame tagged `ref` that names another interaction and is shorthand for its contents. Can have parameters and a return value. [SRC: VP; IBM "interaction uses reference existing interactions"] |
| Constraint / duration | `{time constraint}` or duration arrows for timing. [SRC: VP] |
| Note | Comment with no semantic meaning. [SRC: VP] |

#### 1.2.1 Interaction operators (combined fragments)

| Operator | Meaning | Guard | Source |
|---|---|---|---|
| `alt` | If / else-if / else. Only the operand whose guard is true runs. The `[else]` operand runs when no other guard is true. | Yes, one per operand | [SRC: IBM 8.5.5; VP] |
| `opt` | If without else. Operand runs only if the guard is true; otherwise nothing happens. | Yes | [SRC: IBM; VP] |
| `loop` | Repeats operand. Syntax `loop(min, max)` or `loop[guard]`; `max` may be `*` (infinity). The guard is tested each pass after the minimum count. | Yes | [SRC: IBM "loop(minint, maxint)", "*" for infinity; VP] |
| `par` | Operands run in parallel (interleaved). | No | [SRC: IBM; VP] |
| `break` | Guard true: the enclosing interaction is abandoned and the break operand runs instead. Like `break` in code. | Yes | [SRC: IBM] |
| `critical` | Operand is atomic: only one thread may run it at a time. | No | [SRC: IBM; VP "critical region"] |
| `neg` | Marks an invalid interaction that must not happen. | No | [SRC: IBM; VP] |
| `assert` | The operand is the only valid continuation at that point. | No | [SRC: IBM] |
| `ignore` / `consider` | Message names the fragment should ignore / should respond to (usually used as a pair). | No | [SRC: IBM] |
| `strict` | Enforces the listed order of operands. | No | [SRC: IBM] |
| `seq` | Weak sequencing: order is preserved per lifeline, but different lifelines may interleave. | No | [SRC: IBM] |
| `ref` | Interaction use (see above). | No | [SRC: VP] |
| `sd` | Not a combined fragment: the keyword on the outer frame. | - | [SRC: VP] |

### 1.3 Drawing rules and naming conventions

1. **One scenario, one diagram.** Title it with the use case and path, e.g. `sd Login - success` and `sd Login - invalid password`. [CONV]
2. **Lifeline order:** actor first (left), then the entry point of the system (UI), then the components in the order the message flow reaches them, moving right. The initiator is always the leftmost participant. [CONV; standard practice in Ambler and VP guidance]
3. **Time runs top to bottom.** Vertical distance is ordering only, not duration. [SRC: VP "Time in a sequence diagram is all about ordering, not duration"]
4. **Message names are operations.** Use the operation name of the receiving class, with arguments: `findByEmail(email)`. Do not use vague prose like "process data". [CONV; UML names messages as operations or signals]
5. **Return values.** A return arrow is required when the caller uses a value; otherwise it may be omitted for brevity. Label the return with the value or type, e.g. `user`, `token`. [STD; practice]
6. **Activation bars** on every lifeline that is doing work for a message. A call from a lifeline to another must start an activation on the receiver. [STD]
7. **Each lifeline must have a message.** A lifeline with no messages is either unused (delete it) or missing messages. [CONV]
8. **Guards** go in `[ ]` before the message label when a message happens only under a condition, e.g. `[user found]`. [SRC: IBM guards in brackets]
9. **Alternatives** use `alt` with one operand per case, last operand `[else]`. Do not draw two unlabeled arrows for alternatives. [SRC: IBM; VP]
10. **Loops** use `loop` with an explicit guard or count. Do not draw a repeat with an arrow back up. [SRC: IBM]
11. **Layering** for web apps (house convention): Actor -> UI (boundary) -> Controller -> Service -> Repository -> Database. Calls go down the layers; returns go up. The UI must not call the database directly. [CONV; not a UML rule]
12. **Limit lifelines to about 7 (max about 10).** If there are more, split into sub-scenarios and use `ref`. [CONV]
13. **Limit nesting depth.** Keep fragment nesting to at most 2 levels. Deeper nesting becomes a `ref` to another diagram. [CONV]
14. **Show async explicitly** for queues, events and fire-and-forget calls, with open arrowheads. [STD]
15. **Do not show internal helper methods** unless they matter to the scenario (for example, a password hash check that can fail). A self-message is the way to show them. [CONV]
16. **Name consistency.** Lifeline names must match component names in the architecture or class diagram. Use `name:Type` so that the type is traceable. [CONV]

### 1.4 Step-by-step method to derive a sequence diagram

Input: a use case, a requirement, or code (a controller action or a handler).

1. **Pick one scenario.** Choose the main success path first. Then list each extension or alternative as its own scenario, or as an `alt` branch in the same diagram if it is short. [CONV]
2. **Identify the initiator** (actor or event source) and its trigger (button press, HTTP request, timer, message). Place it at the far left. [CONV]
3. **List the participants** that take part in the steps. Use the layers of the architecture. Include external systems (payment gateway, email service) as lifelines. Do not include participants that only pass data through without behavior. [CONV]
4. **Write the steps as messages in order.** For each step, write sender, receiver, operation name with arguments. Mark sync or async. [CONV]
5. **Add returns** where a value is needed or where the caller waits for a result. [STD]
6. **Add activations** for every receiving lifeline during its work. [STD]
7. **Add alternatives and error paths** with `alt` and guards. Use the use case's extensions list (A1, A2 ...) for this. [CONV]
8. **Add loops** for repeated steps (retry, pagination, batch). Set the guard or count from the requirement. [CONV]
9. **Mark parallel work** with `par` only when the requirement says concurrent, not just "independent". [CONV]
10. **Check against the code** if the diagram documents existing code: each arrow must correspond to a real call, event or queue message in the code. Name the receiver's method as in code. [CONV]
11. **Run the quality checklist (1.6).**

From code specifically: start at the entry point (controller action or message handler). Follow each call in order. Each call to another class becomes a message. Each `if` becomes `alt`/`opt`, each loop becomes `loop`, each `try/catch` error branch becomes an `alt` operand or `break`. Stop at the database or external call boundary unless it is the focus.

### 1.5 Common mistakes and one-line fixes

1. **Several scenarios in one diagram.** Fix: one diagram per use case path; use `ref` to link them.
2. **Vague message names** like `process()` or `doStuff`. Fix: name the operation of the receiver with arguments.
3. **Solid return arrows** (or no dashed style). Fix: returns are dashed lines with open arrowheads.
4. **Synchronous arrow used for a queue or event.** Fix: use an open-arrowhead async message and name the queue or topic.
5. **Missing activation bars** under a call. Fix: add an activation on every receiving lifeline for the duration of the work.
6. **Conditions written as plain text next to an arrow** instead of guards. Fix: use `alt` or `opt` with `[condition]` operands, and `[else]` for the fallback.
7. **Random lifeline order, actor on the right.** Fix: actor leftmost, then flow order from left to right.
8. **More than 10 lifelines.** Fix: split into sub-diagrams and use `ref` interaction uses.
9. **UI calling the database directly.** Fix: draw the real layers; if it does happen in code, that is a defect to report, not a diagram to draw.
10. **Using loop for a branch, or alt for a repeat.** Fix: `loop` repeats one operand; `alt` picks one operand.
11. **Time gaps implying duration** (long vertical gaps for "slow" steps). Fix: use a duration constraint `{duration}` if the time matters; otherwise ignore spacing.
12. **Using a sequence diagram as a workflow with many branches.** Fix: use an activity diagram for the workflow and a sequence diagram for one path.
13. **Lifeline appears mid-diagram with no create message.** Fix: add `<<create>>` arrow at the point of creation, or make the object exist from the start.
14. **Return messages that go to no caller**, or returns without a matching call. Fix: each return is paired with a preceding sync call on the same activation.
15. **Missing guards on both branches of `alt`.** Fix: each operand has a guard, the last one `[else]`.

### 1.6 Quality checklist (yes/no)

1. Does the diagram show exactly one scenario (title says which)?
2. Is the initiator (actor or trigger) the leftmost lifeline?
3. Are all lifelines named `name:Type` and each has at least one message?
4. Are lifelines ordered by first participation, left to right?
5. Does every message name an operation (or signal/event) with arguments?
6. Are synchronous calls drawn with solid filled arrowheads, and async with open arrowheads?
7. Are return messages dashed, and does each return have a matching call?
8. Does every receiving lifeline have an activation bar during its work?
9. Are all conditional paths in `alt`/`opt` with guards, and does `alt` end with `[else]` when needed?
10. Are loops drawn with `loop` and an explicit guard or count?
11. Are there at most about 10 lifelines, and at most 2 levels of fragment nesting?
12. Does every message match a real call, event or method in the code or requirement?
13. Does the diagram respect the layering (no UI-to-DB calls, unless the code really does that)?
14. Do the lifeline names match the components and classes in the architecture?

### 1.7 Worked example: user login (structure in plain text)

Title: `sd Login - success and invalid password`

Lifelines, left to right:
- `:User` (actor)
- `:LoginPage` (`<<boundary>>`, UI)
- `:AuthController` (`<<control>>`)
- `:AuthService` (`<<control>>`)
- `:UserRepository` (`<<entity>>` access layer)
- `:Database` (external)

Messages in order:
1. `:User` -> `:LoginPage`: `submit(email, password)` (sync, activation on LoginPage starts).
2. `:LoginPage` -> `:AuthController`: `login(email, password)` (sync, activation starts on controller).
3. `:AuthController` -> `:AuthService`: `authenticate(email, password)` (sync).
4. `:AuthService` -> `:UserRepository`: `findByEmail(email)` (sync).
5. `:UserRepository` -> `:Database`: `SELECT ... WHERE email = ?` (sync).
6. Return `user` back through UserRepository, to AuthService (dashed).
7. Self-message on `:AuthService`: `verifyPassword(password, user.hash)` (nested activation).
8. Fragment `alt`:
   - Operand `[user found and password matches]`: `AuthService` -> `AuthController`: return `session token` (dashed); controller returns `token` to LoginPage; LoginPage shows dashboard to User (`redirect(dashboard)`).
   - Operand `[else]`: `AuthService` -> `AuthController`: return `AuthFailed` (dashed); LoginPage shows `"Invalid email or password"` to User.
9. Optional: a third operand `[account locked]` before `[else]` with `return AccountLocked`.

Notes: the same diagram would be split into two `sd` if the failure path needed its own lockout and retry logic. The passwords are never logged or drawn as stored values.

---

## PART 2. UML STATE MACHINE DIAGRAM

### 2.1 Purpose, when to use, when NOT to use

- Purpose: model the behavior of **one** object (or component) as a finite set of states, with transitions triggered by events. Behavior depends on the current state. [SRC: uml-diagrams.org "discrete behavior of a part of designed system through finite state transitions"; VP]
- Use when:
  - An entity has a lifecycle with defined stages (Order: Pending, Paid, Shipped, Delivered, Cancelled).
  - The same events are handled differently depending on the stage (a cancel request is valid in Pending but not in Shipped).
  - A UI component or protocol connection has modes (Idle, Connecting, Connected, Error).
  - Timers and timeouts change state.
- Do NOT use when:
  - There is no state that changes behavior, e.g. a single boolean flag or a pure calculation. [CONV]
  - Describing a sequence of calls among several objects. Use a sequence diagram. [SRC: uml-diagrams.org]
  - Describing a business workflow with parallel branches across actors. Use an activity diagram. [CONV]
  - Describing data structure. Use a class or ER diagram. [STD]
- Scope rule: **one state machine per object or component.** Do not mix two entities in one diagram. [CONV]

### 2.2 Notation elements

| Element | Meaning and drawing |
|---|---|
| Initial pseudostate | Solid black filled circle with one outgoing transition. Marks the default start. Only one per region. Its outgoing transition may have an effect but no trigger or guard. [SRC: VP] |
| Final state | Bull's-eye (circle inside a circle). Marks that its enclosing region has completed. When all regions of the top state machine complete, the machine is complete. [SRC: VP] |
| Simple state | Rounded rectangle with the state name. [STD] |
| Internal compartment | Optional lower part of a state with `entry / ...`, `exit / ...`, `do / ...`, and internal transitions. [SRC: IBM "action compartment"; VP] |
| Entry action | `entry / action`. Runs every time the state is entered, before internal behavior. [SRC: VP; Wikipedia "entry" in the compartment below the name] |
| Exit action | `exit / action`. Runs every time the state is exited. [SRC: VP; Wikipedia] |
| Do activity | `do / activity`. Ongoing, non-atomic behavior while in the state. Stops on its own or when the state is exited; can be interrupted by an event. [SRC: VP] |
| Transition | Arrow from source state to target state, labeled `trigger [guard] / effect`. [SRC: Wikipedia lists trigger, guard, actions; IBM; VP] |
| Trigger | Event that may fire the transition: call, signal, time (`after(5 s)`), change (`when(cond)`). [SRC: IBM lists event kinds] |
| Guard | Boolean condition in `[ ]`, evaluated when the event occurs. Transition is enabled only if true. Guards should be side-effect-free. [SRC: Wikipedia; VP] |
| Effect | Action(s) run when the transition fires, after `/`. [SRC: IBM "effect"; Wikipedia "actions"] |
| Completion transition | Transition with no trigger; fires when the source state's activity (do or entry) completes. [SRC: VP "a transition with no event or action is automatic"; STD for completion term] |
| Internal transition | Written inside the state as `event [guard] / effect`. Does NOT run exit or entry actions. [SRC: uml-diagrams.org comparison in search snippet; VP property "kind: internal"] |
| Self transition | Transition from a state to itself. Runs exit and entry actions again. [SRC: search snippet; STD] |
| Composite state | State with a region (or regions) containing substates and transitions. [SRC: IBM; VP] |
| Orthogonal state | Composite state with two or more regions, drawn as separate parts separated by a dashed line. Regions run concurrently. [SRC: IBM; VP] |
| Submachine state | State that references another state machine (reuse), semantically like a composite state. [SRC: VP] |
| Shallow history `H` | Circle with `H`. Entering the composite restores the last direct substate; does not restore that substate's own substates. [SRC: VP] |
| Deep history `H*` | Circle with `H*`. Restores the last full active configuration, including nested substates. [SRC: VP] Notation `H*` is STD. |
| Choice | Small diamond. Dynamic branch: guards are evaluated when the transition reaches it. If none is true the model is ill-formed, so use an `[else]`. [SRC: VP] |
| Junction | Small filled circle. Static branch or merge point. Outgoing transitions with false guards are disabled. At most one outgoing `[else]`. [SRC: VP] |
| Fork | Thick bar with one incoming transition and several outgoing transitions into orthogonal regions. Outgoing segments cannot have guards or triggers. [SRC: VP] |
| Join | Thick bar with several incoming transitions from orthogonal regions merging into one. Incoming transitions cannot have guards or triggers. [SRC: VP] |
| Entry point / exit point | Small circles on the boundary of a composite state or submachine. Entry point connects an outside transition to a vertex in a region. Exit point leaves the composite. [SRC: VP] |
| Terminate | Cross (X). Ends the state machine execution. Exit actions run only for the transition leading into it. [SRC: VP] |
| Note / constraint | Comment, or condition on an element. No semantic force for notes. [SRC: VP] |

### 2.3 Transition label syntax and execution rules

Label syntax (use this exact form in the skill):

```
trigger [guard] / effect
entry / action
exit / action
do / activity
```

- `trigger(args)` is optional. A transition with no trigger is a completion transition. [SRC: VP; STD]
- `[guard]` is optional. Boolean, side-effect-free. [SRC: Wikipedia; VP]
- `/ effect` is optional. Action or list of actions. [SRC: Wikipedia "labeled with the triggering events followed optionally by the list of executed actions"]
- Trigger, guard and effect are each optional. [SRC: IBM]

Execution rules:
- Event fires transition only if guard is true. If the guard is false, the event is discarded for that transition and nothing runs. [SRC: search snippet; STD for "discarded" wording]
- Run-to-completion: one event is fully processed before the next. [STD]
- Order when a transition fires between two states (UML 2.5 standard, verify in spec): exit action(s) of source state, then transition effect, then entry action(s) of target state. Exit runs before effect; entry runs after effect. [STD. VP says exit runs after the state's internal activities; these agree on the boundary order.]
- Entry actions run before internal behavior of the state; exit actions run after internal activities. [SRC: VP]
- Do activity runs while in the state; interrupted by leaving the state or by an outgoing transition. [SRC: VP]
- Self transition runs exit and entry. Internal transition does not. [SRC: uml-diagrams.org snippet; STD on order]

### 2.4 Drawing rules and naming conventions

1. **One state machine per entity.** Title: `stm <Entity> lifecycle`. [CONV]
2. **State names are nouns or adjectives describing a condition**: `Pending`, `Paid`, `Connected`. Do not use verbs like `Process` for states. [CONV; UML: state = condition]
3. **Transition labels use event names in verb form** that match the operation or event in the code: `pay(amount)`, `ship()`, `cancel()`. [CONV]
4. **Every state must be reachable** from the initial pseudostate. [CONV]
5. **Every non-final state should have at least one outgoing transition**, or be explicitly terminal and documented. Dead states are a defect. [CONV]
6. **Events not listed in a state are ignored** (or rejected). Document this in a state/event table. Do not add transitions for every event just to decorate the diagram. [CONV; events discarded when no enabled transition]
7. **Deterministic:** for one state and one event, at most one transition is enabled. Guards on competing transitions must be mutually exclusive. [STD]
8. **Guards must be exhaustive or use `[else]`** at a choice or junction. [SRC: VP "ill-formed" without else]
9. **Keep effects short**: actions that are real side effects (send email, write record). Do not put long business logic in effects. [CONV]
10. **Use composite states** when a state has its own sub-lifecycle with 4+ substates. [CONV]
11. **Use orthogonal regions** only for truly independent concurrent sub-lifecycles (e.g. payment status and shipping status). [CONV]
12. **Use history states** only when the requirement says "resume where we left". [CONV]
13. **Fork/join** only with orthogonal regions, and with no guards on fork outgoing or join incoming. [SRC: VP]
14. **Limit to about 10 to 12 states per diagram.** Above that, split into composite states. [CONV]
15. **Initial and final:** one initial per region; final states only where the object really ends. A closed lifecycle that never ends has no final state. [SRC: VP "closed-loop machine has no final state"]

### 2.5 Step-by-step method to derive a state machine

Input: a requirement, a use case set, or code (enum + switch on state, or a state field with if/else).

1. **Identify the entity** and its identity (what it is, which id). One entity per diagram. [CONV]
2. **List the states.** Ask: "What condition does this object have that changes what it does?" Use the enum values in code, or the business stages in requirements. Do not make a state for every field value. [CONV]
3. **Pick the initial state** (what the object is when created) and the final states (terminal outcomes). [CONV]
4. **List the events** that can happen to the object: user actions, incoming messages, timers, external results. Use the operation names. [CONV]
5. **Build the state/event table.** Rows = states, columns = events. Each cell: the target state, or "ignored / error". This step catches missing and conflicting transitions. [CONV; the table is the most reliable way to find gaps]
6. **Add guards** where the same event goes to different targets depending on data. [CONV]
7. **Add effects** for side effects that happen on the transition. Move repeated side effects to entry/exit actions of the state. [CONV]
8. **Add entry/exit/do** for behavior that belongs to the state, not to one transition. [CONV]
9. **Group related states** into composite states; split concurrent sub-lifecycles into orthogonal regions. [CONV]
10. **Check reachability, dead states, nondeterminism** (see the checklist 2.6).
11. **Draw.** Use the label syntax in 2.3.

From code: find the state field (enum or status column). Find every place it is assigned. Each assignment is a target state. The condition around it is a guard. The method that does the assignment is the trigger. The side effect in that method is the effect.

### 2.6 Common mistakes and one-line fixes

1. **Every field value drawn as a state** (e.g. `isActive`, `retryCount`). Fix: states are conditions that change behavior; drop values that are just data.
2. **Missing initial pseudostate.** Fix: add a filled black circle with one transition to the starting state.
3. **Transition labels with no event** (just a guard or action). Fix: every labeled transition needs a trigger, or it is a completion transition with the trigger stated.
4. **Guards with side effects or long code.** Fix: guards are pure Boolean checks; move side effects to the effect.
5. **Nondeterministic transitions** (two enabled transitions for one event with overlapping guards). Fix: make guards mutually exclusive or add priorities in a note.
6. **Choice without an `[else]` branch** where no guard can be true. Fix: add `[else]` or make the guards cover all cases.
7. **Confusing choice and junction** (both drawn as diamond or both as dot). Fix: diamond for dynamic choice, small filled circle for static junction.
8. **Dead states** (no outgoing transition and not final). Fix: add the missing transition or mark the state final.
9. **Unreachable states** not connected to the initial state. Fix: connect them or delete them.
10. **Using state machines for a sequence of calls.** Fix: use a sequence diagram for call order; use the state machine only for the states of the object.
11. **Entry/exit actions duplicated on every transition** into the same state. Fix: move the shared action into `entry /` of the state.
12. **Internal transition drawn as a self transition** (or vice versa), so exit and entry run unexpectedly. Fix: write `event / effect` inside the state for internal, and an external self-transition arrow only when exit and entry must run.
13. **Fork outgoing or join incoming with guards.** Fix: remove guards; use a choice before the fork if a choice is needed.
14. **History state used when the requirement does not mention resuming.** Fix: remove the history state; enter the composite at its initial state.
15. **Events not in the requirements or code.** Fix: every trigger must trace to a requirement, operation, timer or external message.

### 2.7 Quality checklist (yes/no)

1. Is there exactly one state machine for one entity (title names the entity)?
2. Is there exactly one initial pseudostate per region, with one outgoing transition and no guard?
3. Is every state reachable from the initial state?
4. Does every non-final state have at least one outgoing transition, or is it documented as terminal?
5. Are final states present only where the entity really ends?
6. Is every transition label in the form `trigger [guard] / effect` (trigger optional only for completion transitions)?
7. Are guards side-effect-free Boolean expressions?
8. For each state and event, is there at most one enabled transition (no overlapping guards)?
9. Do all choice vertices have an `[else]` or exhaustive guards, and do junctions have at most one `[else]`?
10. Do fork outgoing and join incoming transitions have no guards or triggers?
11. Are entry/exit/do actions used for behavior of the state, not repeated on each transition?
12. Are events and states traceable to requirements or code (enum values, operations, timers)?
13. Are composite states used when a state has 4+ substates, and orthogonal regions only for truly concurrent parts?
14. Is the total number of states about 12 or fewer on the top level?

### 2.8 Worked example: Order lifecycle (structure in plain text)

Title: `stm Order lifecycle`

States: `Pending`, `Paid`, `Shipped`, `Delivered` (final), `Cancelled` (final).

Initial: filled circle -> `Pending`.

Transitions:
- `Pending` -> `Paid`: `pay(amount) [amount == order.total] / recordPayment(amount)`
- `Pending` -> `Cancelled`: `cancel()`
- `Paid` -> `Shipped`: `ship() / createShipment()`
- `Paid` -> `Cancelled`: `cancel() [not shipped] / refundPayment()`
- `Shipped` -> `Delivered`: `confirmDelivery()`

Entry and do actions:
- `Paid`: `entry / notifyCustomer("payment received")`
- `Shipped`: `do / trackCarrierStatus()` (interrupted by `confirmDelivery()` or lost-package event)

Notes on the diagram:
- Cancel from `Shipped` is not drawn, so the event is ignored/rejected. The note says: "cancel in Shipped is rejected, returns error to caller".
- `pay` with a wrong amount has no transition, so it is ignored. The state/event table documents this.
- Drawing a fork/join is not needed here, so no orthogonal regions.

---

## Source disagreements and gaps found

1. **IBM alt example is wrong internally.** The IBM page (combined fragment example) shows guards `[x>5]` and `[x<=5]` and says that with x=6 "only the second operand's messages run". With x=6 the first guard is true, so the statement is an error in the source. Do not copy it. [SRC: IBM ccombfrag]
2. **Guard required on every operand?** IBM says each operand must have a guard, and in the same page says an operand with no guard always runs. Treat the `[else]` operand of `alt` as the way to express the no-guard case. [SRC conflict]
3. **Arrowhead styles.** Visual Paradigm lists message types without arrowhead styles. Wikipedia gives filled arrow = synchronous, open = asynchronous, dashed = return. The UML convention matches Wikipedia. Verify in the spec before hard-coding. [SRC conflict / gap]
4. **Lost message symbol** and **create message arrow style** are not confirmed in any fetched text. Verify in the spec. [GAP]
5. **Ref (interaction use) semantics** were confirmed only at the level of "shorthand for another interaction" (VP, IBM). Parameter and gate details are from VP only. [GAP]
6. **Choice vs junction:** Visual Paradigm defines choice as dynamic and junction as static. Wikipedia calls both "plumbing" with little value. Not a semantic disagreement, but Wikipedia does not give the rules. [SRC]
7. **Order of exit, effect and entry actions** is standard UML but was not verified in a fetched text in this session. Verify in the OMG spec before writing it as a hard rule. [GAP]
8. **Stereotypes `<<boundary>>`, `<<control>>`, `<<entity>>`** come from robustness analysis, not from UML core. Present them as a convention. [SRC: VP lists them; STD for "not core UML"]
9. **Layering, lifeline count (about 7 to 10), one-scenario rule** are practitioner conventions, not UML. Label them as house style in the skill.
10. **Official text not read.** The OMG UML 2.5.1 spec (formal/17-12-05) is the normative source. Only its landing page was found. The PDF was not fetched in this session.

---

## Sources

Fetched and used for rules:
- Visual Paradigm, Sequence diagram (gallery): https://www.visual-paradigm.com/VPGallery/diagrams/Sequence.html
- Visual Paradigm, What is a sequence diagram (guide): https://www.visual-paradigm.com/guide/uml-unified-modeling-language/what-is-sequence-diagram/
- Visual Paradigm, State machine diagram (gallery): https://www.visual-paradigm.com/VPGallery/diagrams/State.html
- Visual Paradigm, What is a state machine diagram (guide): https://www.visual-paradigm.com/guide/uml-unified-modeling-language/what-is-state-machine-diagram/
- IBM, Sequence diagrams overview: https://www.ibm.com/docs/en/SS8PJ7_9.5.0/com.ibm.xtools.sequence.doc/topics/cseqd_v.html
- IBM, Combined fragments in sequence diagrams: https://www.ibm.com/docs/en/SS8PJ7_9.5.0/com.ibm.xtools.sequence.doc/topics/ccombfrag_v.html
- IBM, Interaction operators in sequence diagrams (8.5.5): https://www.ibm.com/support/knowledgecenter/SSRTLW_8.5.5/com.ibm.xtools.sequence.doc/topics/rinteracoperate.html
- IBM, States, regions, and transitions: https://www.ibm.com/docs/zh-tw/SS8PJ7_9.6.1/com.ibm.xtools.modeler.doc/topics/cstate.html
- Wikipedia, Sequence diagram: https://en.wikipedia.org/wiki/Sequence_diagram
- Wikipedia, UML state machine: https://en.wikipedia.org/wiki/UML_state_machine

Found in search results but not fetched in full (failed or only snippets used):
- uml-diagrams.org, UML Sequence Diagrams: https://uml-diagrams.org/sequence-diagrams.html (TLS certificate error on fetch; intro only from snippet)
- uml-diagrams.org, State Machine Diagrams Reference: https://uml-diagrams.org/state-machine-diagrams-reference.html (snippet only)
- uml-diagrams.org, State Machine Diagrams: https://uml-diagrams.org/state-machine-diagrams.html (snippet only)
- OMG, UML 2.5.1 specification page (normative, PDF not read): https://www.omg.org/spec/UML/2.5.1

Attempted and unavailable:
- Scott Ambler, agilemodeling.com (DNS failure, both pages)
- Baeldung, UML state diagrams (HTTP 403)
- Lucidchart UML state machine page (404 after redirect)

Recommended additional sources for the skill author: OMG UML 2.5.1 PDF (interaction and state machine chapters), Martin Fowler, UML Distilled (3rd ed., sequence and state chapters), Scott Ambler (agilemodeling.com) once reachable.
