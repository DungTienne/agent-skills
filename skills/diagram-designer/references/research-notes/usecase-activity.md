# UML Use Case and Activity Diagrams: Drawing Rules Research

Purpose: input for an authoritative "how to draw diagrams correctly" skill for Claude.
Scope: UML 2.x use case diagrams and activity diagrams.

**Source-quality note (read first).**
- The OMG UML 2.5.1 specification was not retrieved in full. Normative token-semantics wording for fork/join and the exact include/extend definitions come from secondary sources.
- uml-diagrams.org returned a TLS certificate error to the fetch tool. Its pages were seen only as search snippets.
- agilemodeling.com did not resolve. Scott Ambler's guidance is not included.
- The Microsoft Learn pages are for Visual Studio 2013/2015 but describe the UML elements faithfully. They are cited for notation and practitioner guidance, not as the standard.
- Where sources disagree, the disagreement is stated in the relevant section.

---

## Part 1: UML Use Case Diagram

### 1.1 Purpose, when to use, when not to use

**Purpose.** A use case diagram shows who uses a system (actors) and which goals they achieve with it (use cases), plus the scope of the system. Microsoft: it "summarizes some of the relationships between use cases, actors, and systems" and "does not show the detail of the use cases" [MS-UCG].

**Use it when:**
- Establishing scope and context at the start of analysis, or communicating scope to stakeholders.
- Listing the major goals of each actor in one view.
- Showing how major use cases decompose into shared or variant use cases (include/extend/generalization), at a high level.

**Do not use it when:**
- You need step order, branching logic, or parallelism. Use an activity diagram or a sequence diagram. Microsoft: the diagram "does not show the order in which steps are performed" [MS-UCG].
- You need business rules, quality-of-service requirements, or implementation constraints. Microsoft: these "must be represented separately" [MS-UCG].
- You need data structure. Use a class diagram.
- You need internal architecture. Use a component diagram.

**Abstraction level.** Highest level of the requirements. Microsoft advises describing system behavior "with just a few major use cases" and avoiding "decomposing the use cases into too much detail" [MS-UCG]. Tobias Dürschmid's SE textbook says use cases describe "what the user wants to achieve, not how they click through the UI" [DUR]. Visual Paradigm says the diagram should not exceed about 20 use cases [VP-UC]. Treat 20 as a heuristic from one source, not a rule.

### 1.2 Notation elements

| Element | Notation | Exact meaning |
|---|---|---|
| Actor | Stick figure (or custom icon) | A role played by a person, organization, device, or external system that interacts with the system. Not a person or job title. Microsoft: "a class of person, organization, device, or external software component" [MS-UCG]. Dürschmid: "An actor is a role, not a specific person" [DUR]. |
| Use case | Oval (ellipse) with a verb-phrase name | A goal-level function that one or more actors pursue to achieve a result. |
| System boundary (subject) | Rectangle around the use cases, labelled with the system name | The system in scope. Use cases inside it are supported by the system. Actors go outside. Dürschmid: "Actors are placed outside the subject, and use cases are placed inside" [DUR]. |
| Association | Plain line, actor to use case | The actor takes part in the use case. Has no direction and no arrowhead. Optional multiplicities at each end. |
| Include | Dashed arrow with open head, labelled `<<include>>` | The base use case always contains the behaviour of the included use case. Used for shared or mandatory sub-goals. Arrowhead points to the **included** use case. |
| Extend | Dashed arrow with open head, labelled `<<extend>>` | The extending use case adds optional behaviour to the base use case, under a condition (often at an extension point). Arrowhead points to the **base** (extended) use case. |
| Generalization (use case) | Solid line, hollow triangle | A specialized use case is a particular way of achieving the general use case's goal. The triangle points to the **general** (parent) use case. Specialized use cases inherit goals and actors. |
| Generalization (actor) | Solid line, hollow triangle | The specialized actor inherits the use cases of the general actor and may add its own. Triangle points to the general actor. |
| Dependency | Dashed arrow, no stereotype (or a stereotype) | Source's design depends on target's design. Microsoft lists it as a generic relationship [MS-UCG-REF]. |
| Note / comment | Folded-corner box with dashed link | Free text attached to an element. |

**Include vs extend: arrow direction and the common mix-up.**
- Microsoft: for include, "The included use case is at the arrowhead end" [MS-UCG-REF]. For extend, "The extended use case is at the arrowhead end" [MS-UCG-REF].
- Dürschmid agrees: include arrow points from the including use case to the included use case; extend arrow points from the extending use case to the base use case [DUR].
- Mnemonic: the arrow points at the use case that is *being called* (include) or *being added to* (extend).
- Common mix-up: people read the include arrow backwards, as if the base case were "using" the other. Visual Paradigm's own include/extend article, and an academic paper on use case relationships, both report that practitioners often reverse the arrows [VP-IE][ACAD]. Always check the stereotype label, not only the arrow.
- Semantics: include is unconditional reuse. Extend is conditional and optional. Dürschmid: include is "like an unconditional call; extend is like a conditional hook" [DUR]. With no condition on an extend, UML treats it as true, so the extension always runs [DUR].
- Fowler's opinion: "my advice is to ignore extend" and he finds include "useful", with "one level" of included use cases usually enough [FOW]. This is a practitioner preference, not a rule of the standard. Include it as a style note only.

**Other rules from the sources.**
- Include and extend are dependencies, not generalizations. The Microsoft/UML reference treats them as dependency relations, and an academic paper quotes the reference to this effect [ACAD].
- Do not create loops of include, extend, or generalization. A use case must not include, extend, or generalize itself, and an actor must not generalize itself. Microsoft: loops "may generate errors" [MS-UCG].
- Extension points are optional. Microsoft: the diagram does not show the exact circumstances of the extension; record those in a comment or in text [MS-UCG-REF].

### 1.3 Drawing rules and naming conventions

- **Actors** are roles, not people or job titles. Name them by the role they play in the system: "Customer", "Payment Gateway", "Time" [DUR][MS-UCG]. One person may hold several roles.
- **Non-human actors** (external systems, devices, scheduled triggers) are valid actors [DUR][MS-UCG].
- **Actor placement.** Outside the system boundary.
- **Use case names** are verb phrases describing a goal: "Place Order", "Pay for Order", "Track Shipment" [DUR][VP-UC]. Visual Paradigm: "verb + noun or noun phrase" [VP-UC]. Microsoft: use titles "the actors themselves would understand. Do not use titles that are related to your code" [MS-UCG].
- **Each use case should be triggered** by an actor, an external system, or a time event [DUR].
- **Each actor should connect to at least one use case** [VP-UC].
- **Associations** connect actors to use cases they take part in. Multiplicity is optional. Microsoft: multiplicities are hidden by default when both ends are 1, and many teams leave them out [MS-UCG].
- **Include the mandatory shared sub-goals**, not every step. The included use case "should make sense independently" so it can be reused [MS-UCG].
- **Put a use case inside the boundary only if the system supports it.** Use cases outside the boundary are valid and show business context (e.g., "Deliver Meal" outside a website's boundary) [MS-UCG].
- **Use a single boundary** for the whole system, or several boundaries for major subsystems. Multiple boundaries can show versions [MS-UCG].
- **Use cases describe functional requirements only** [MS-UCG][VP-UC].
- **Separate detail**: keep scenarios in text, or link an activity diagram from the use case [MS-UCG][VP-UC].
- **Do not model internal steps as use cases** (e.g., "Validate Input", "Write to Database") [DUR].

### 1.4 Step-by-step method: deriving the diagram from requirements

Based on the Microsoft guidelines [MS-UCG] and Dürschmid [DUR], adapted to a skill workflow.

1. **Collect the requirements text.** User stories, business process descriptions, interview notes, and the glossary.
2. **Define the system boundary.** Ask: what is in scope? What is built by us, and what is an external dependency? Name the system.
3. **Extract actors.** Scan the text for nouns that act or are acted upon, and for words like "user", "admin", "customer", "system", "external API", "scheduler". Merge synonyms. Group people by role, not job title. Mark each as human, external system, or time.
4. **Extract goals.** For each actor, list what they want to achieve. Phrase each goal as a verb phrase. Drop goals that are internal steps.
5. **Check granularity.** A use case should be a complete goal with a value to the actor. If it is a single click or a single internal step, merge it into its parent goal. If it is a huge multi-goal process, split it.
6. **Draw the boundary and place elements.** Actors outside, use cases inside. Out-of-scope use cases may sit outside the boundary for context.
7. **Draw associations.** Connect each actor to each use case where that actor participates. Do not connect actors to each other.
8. **Find shared behaviour.** If the same sub-goal appears in several use cases (e.g., "Log In", "Pay"), extract it and draw an `<<include>>` from the base use case to it. Include only what is always needed.
9. **Find optional behaviour.** If a use case has an optional variant under a condition (e.g., "Apply Discount Code" only when a code exists), draw an `<<extend>>` from the variant to the base use case, and record the condition in a note or in the text.
10. **Find specializations.** If two or more use cases are different ways to reach the same goal (e.g., "Pay by Card", "Pay by Gift Card" both achieving "Pay"), create the general use case and draw generalization arrows from each specialized case to it.
11. **Refine ambiguities.** For each relationship, check: "Does this always happen (include) or only sometimes (extend)?"
12. **Link details.** Attach a text description or an activity diagram to each important use case. The use case diagram is the index, not the specification.
13. **Validate.** Run the checklist in Section 1.6.

**Questions to ask the requester when the text is unclear.**
- Who starts this goal? Who else is involved? Is anything outside our system involved?
- Is this step always done, or only in some cases?
- Is this a separate goal for the user, or an internal step?
- Is this in scope for this release or a later one?

### 1.5 Common mistakes and fixes

1. **Actors as people or job titles** (e.g., "John", "Sales Manager"). Fix: name the role, e.g., "Sales Agent". Merge duplicates.
2. **Use cases named as functions or internal steps** (e.g., "Validate Form", "Insert Row", "Database Query"). Fix: rename as a user-level goal, or drop it into the parent use case.
3. **Use case names as nouns** (e.g., "Order", "Payment"). Fix: use a verb phrase: "Place Order", "Pay for Order".
4. **Reversed include or extend arrows.** Fix: arrow points to the included use case (include) or to the base use case (extend). Check the stereotype label.
5. **Using include for optional behaviour.** Fix: if it only sometimes happens, use extend with the condition noted.
6. **Using extend for mandatory shared steps.** Fix: if it always happens, use include.
7. **Step order or flow shown with arrows between use cases.** Fix: arrows between use cases are only include, extend, generalization, or dependency. Model order in an activity diagram or sequence diagram and link it.
8. **Actors connected to each other**, or **actors inside the boundary**. Fix: actors go outside; actor-to-actor links are only generalization (between actors, for inheritance).
9. **Business rules, NFRs, or UI details in use case names or notes.** Fix: move them to a requirements list, linked to the use case.
10. **Loops of include, extend, or generalization.** Fix: break the loop. A use case cannot include or extend itself.
11. **Too many use cases on one diagram** (above roughly 20, per Visual Paradigm). Fix: split by subsystem or actor, or raise the level of abstraction.
12. **Missing system boundary** when scope matters. Fix: draw the boundary, or state explicitly in a note that the diagram has no boundary.
13. **Actors with no use case, or use cases with no actor.** Fix: every actor connects to at least one use case [VP-UC]. Every top-level use case is triggered by an actor or external event. Unconnected use cases are either missing an actor or are internal and should be removed.
14. **Using extension points as a mandatory design mechanism.** Fix: keep extension point detail in text unless the flow is truly ambiguous [DUR].

### 1.6 Quality checklist (yes/no)

1. Is the system boundary drawn (or explicitly noted as absent)?
2. Are all actors outside the boundary?
3. Are all actors roles (not people, not job titles)?
4. Does each actor connect to at least one use case?
5. Is every use case a verb phrase describing a user goal?
6. Is every use case inside the boundary, or deliberately outside to show context?
7. Does every top-level use case have an actor or an external/time trigger?
8. Is every include arrow pointing to the *included* (shared, mandatory) use case?
9. Is every extend arrow pointing to the *base* (extended) use case, with the condition recorded?
10. Are all generalization arrows hollow triangles pointing to the *general* use case?
11. Are there no loops in include, extend, or generalization relationships?
12. Are there no arrows showing step order between use cases?
13. Are business rules and NFRs kept out of the diagram?
14. Is the diagram at a single level of abstraction (no mix of goals and internal steps)?
15. Is the diagram readable (roughly 20 use cases or fewer, or split into multiple diagrams)?

### 1.7 Worked example: online shop "Place Order"

Plain-text structure of the diagram.

```
Subject: "Online Shop" (boundary rectangle)

  Inside boundary (use cases, ovals):
    - Place Order                (base use case)
    - Pay for Order              (included, mandatory)
    - Pay by Credit Card         (specialization of Pay for Order)
    - Pay by Gift Card           (specialization of Pay for Order)
    - Apply Discount Code        (extends Place Order, optional)
    - Track Shipment             (separate goal)

  Outside boundary (actors, stick figures):
    - Customer                   (human role, primary)
    - Payment Gateway            (external system)
    - Shipping Provider          (external system)

  Associations (plain lines):
    - Customer <-> Place Order
    - Customer <-> Track Shipment
    - Payment Gateway <-> Pay for Order
    - Shipping Provider <-> Track Shipment

  Relationships:
    - Place Order --<<include>>--> Pay for Order
        (dashed arrow; arrowhead on Pay for Order; always happens)
    - Apply Discount Code --<<extend>>--> Place Order
        (dashed arrow; arrowhead on Place Order; condition noted:
         "customer has a valid discount code")
    - Pay by Credit Card --(generalization, hollow triangle)--> Pay for Order
    - Pay by Gift Card   --(generalization, hollow triangle)--> Pay for Order
        (triangles point to the general case)
```

Notes for the example:
- "Pay for Order" is included because payment always happens when an order is placed.
- "Apply Discount Code" is an extension because it happens only under a condition. The condition goes in a note.
- The payment specializations are generalization, not include, because they are alternative ways to achieve the same goal.
- Step order (review cart, check stock, charge, ship) belongs in the activity diagram for "Place Order", not here.

---

## Part 2: UML Activity Diagram

### 2.1 Purpose, when to use, when not to use

**Purpose.** An activity diagram models a process or algorithm as a flow of control and data through actions. Microsoft: it "shows a business process or a software process as a flow of work through a series of actions" [MS-AD-REF]. It is a UML behaviour diagram. Wikipedia notes UML 1.x treated these as a specialized state diagram, while UML 2.x based them on Petri-net-like token semantics [UML-DIAG-SEARCH].

**Use it when:**
- Describing a business process or a workflow between users and the system [MS-AD-G].
- Describing the steps of a use case, especially where there are branches, loops, or parallel threads [MS-UCG][MS-AD-G].
- Describing the algorithm or detailed design of a software operation [MS-AD-G].
- Showing data flow between actions (object nodes, pins) [MS-AD-G].
- Showing concurrency and synchronization (fork/join) [MS-AD-G].

**Do not use it when:**
- You need the interaction between objects in time order (messages between components). Use a sequence diagram.
- You need the states of a single object over its lifetime. Use a state machine diagram.
- You need the list of who uses the system and what goals they have. Use a use case diagram. Microsoft suggests using a use case diagram alongside an activity diagram to show a different view: actions become use cases [MS-AD-G].
- You need data structure. Use a class diagram [MS-AD-G].
- You only have a single linear sequence with no decisions or parallelism. A numbered list is clearer.

**Abstraction level.** Microsoft advises: "Try to describe your process or algorithm with just a few actions," and use Call Behavior Actions to define each action in more detail in a separate diagram [MS-AD-G]. Visual Paradigm suggests a single initial node for most business process modeling [VP-AD].

### 2.2 Notation elements

| Element | Notation | Exact meaning |
|---|---|---|
| Initial node | Filled solid circle | Where control starts when the activity is invoked. A token flows out of it at start [MS-AD-REF]. |
| Action | Rounded rectangle, verb-phrase name | One step of work done by a person, the system, or both. An action starts when a token has arrived on all its incoming flows, and when it ends, tokens are sent on all outgoing flows [MS-AD-REF]. |
| Control flow | Solid arrow | Passes control from one node to the next. Interpreted as a token moving along the connector [MS-AD-REF]. |
| Decision node | Diamond, one input, two or more outputs | A conditional branch. A token arrives on exactly one of the outputs, chosen by guards [MS-AD-REF]. |
| Guard | Condition in square brackets on an outgoing flow, e.g., `[Payment Approved]` | Condition that must be true for a token to flow along that connector. Usually on decision outputs [MS-AD-REF]. |
| Merge node | Diamond, two or more inputs, one output | Rejoins alternative branches. A token arriving on any input emerges on the output [MS-AD-REF]. |
| Fork node | Solid thick bar, one input, multiple outputs | Splits one flow into concurrent flows. Each incoming token produces a token on each outgoing flow [MS-AD-REF]. |
| Join node | Solid thick bar, multiple inputs, one output | Synchronizes concurrent flows. Waits until every incoming flow has a token, then produces one token on the output [MS-AD-REF]. |
| Activity final node | Bullseye (filled circle inside a ring) | Ends the whole activity. When a token reaches it, all concurrent flows in the activity terminate [MS-AD-G][VP-AD]. |
| Flow final node | Circle with an X | Ends only the one flow that reaches it. Other concurrent flows continue [IBM-CN][VP-AD]. |
| Object node | Rectangle with a name (and optional type) on a flow | Data that passes between actions. Like a variable or buffer. Has optional ordering and upper bound [MS-AD-G]. |
| Input pin / output pin | Small square on an action's edge | Data an action receives or produces. Like parameters [MS-AD-G]. |
| Object flow | Arrow to/from an object node or pin | Flow of data, not control [MS-AD-REF]. |
| Activity partition / swimlane | Vertical or horizontal band, labelled | Groups actions by responsible actor, role, or subsystem. Conventional columns [MS-AD-G][VP-AD]. |
| Send signal action | Action shape with a signal name | Sends a signal or message; control passes on immediately [MS-AD-G]. |
| Accept event action | Action shape with an event name | Waits for a signal or event. With no incoming flow, it starts a new thread each time the event occurs [MS-AD-G]. |
| Call behavior action | Action with a behaviour icon | Invokes a sub-activity defined in another diagram [MS-AD-REF]. |
| Activity parameter node | Object node on the activity boundary | Data passing into or out of an activity when it is called [MS-AD-REF]. |
| Comment | Folded-corner box | Free text, can label a swimlane when transparent [MS-AD-G]. |

**Decision vs fork: the most common syntax mistake.** Visual Paradigm: "confusing Decision Nodes with Fork Nodes" is one of the most common mistakes. A decision chooses one branch by guard; a fork runs all branches and "does not evaluate conditions" [VP-AD]. Use a diamond for "or", a bar for "and".

**Decision vs merge vs bar: symbols.** Decision and merge are both diamonds. Context tells them apart: one input with several guarded outputs is a decision; several inputs with one output is a merge [MS-AD-REF][VP-AD].

**Sources disagree on some details.**
- Initial node count. Visual Paradigm: a diagram "typically has exactly one initial node" [VP-AD]. IBM: "An activity can have several, and each starts its own flow" [IBM-CN]. UML allows several. Recommend one for business processes; allow several for independent triggers.
- Activity final count. IBM: an activity "can have several" [IBM-CN]. Microsoft: "You can use more than one Activity Final Node to reduce the clutter" [MS-AD-G].
- Flow final. Microsoft's reference does not list a flow final node [MS-AD-REF]; IBM and Visual Paradigm do [IBM-CN][VP-AD]. Use flow final only when you mean "end this branch only".

### 2.3 Drawing rules and naming conventions

- **Action names** are short, active verb phrases that say what is typically achieved: "Check Stock", "Charge Payment", "Ship Order" [MS-AD-G][VP-AD]. Microsoft: "Make sure that the title of each action clearly indicates what it typically achieves" [MS-AD-G].
- **One initial node** for a single business process entry point. Multiple initial nodes only when there are separate independent starting triggers [VP-AD][IBM-CN].
- **Every action** has at least one incoming and one outgoing control flow, unless it leads directly to a final node [VP-AD].
- **Decision outputs** must have explicit, mutually exclusive, and complete guards. Microsoft: "define the guards so that it is clear when each path should be taken" [MS-AD-G]. Visual Paradigm: "Guard Conditions Must Be Mutually Exclusive" and "Outputs should always have explicit guard conditions" [VP-AD]. Guards are optional in process models where branches are just options [MS-AD-G].
- **Use a merge node** to bring alternative flows back together. Do not connect a decision branch straight into an action. Microsoft: "an action does not start until threads of control have arrived at all its incoming connectors. Therefore, you should bring only concurrent flows together at an action" [MS-AD-G].
- **Use a join** only for concurrent flows. Joining mutually exclusive branches with a join deadlocks, because the join waits for all inputs.
- **Every fork has a matching join.** Visual Paradigm: "Always Match Forks with Joins" [VP-AD]. An unmatched join is an orphan join, which makes synchronization invalid [VP-AD-search].
- **Decision after fork, then join.** If a decision sits in one parallel branch, its alternative outputs must be merged before reaching the join, or the join will wait forever [UML-DIAG-SEARCH].
- **Loops** are drawn with branches. Keep loops well structured, as in program code [MS-AD-G].
- **Final nodes.** Use activity final when the whole process ends. Use flow final when one parallel branch ends while others continue [VP-AD][IBM-CN].
- **Swimlanes** group actions by responsible actor or subsystem. They show handoffs [MS-AD-G][VP-AD]. Visual Paradigm recommends limiting the number of swimlanes [VP-AD-search]. Microsoft: label swimlanes with a transparent comment [MS-AD-G].
- **Object nodes** show data. Use them for data that matters; do not diagram every variable [MS-AD-G].
- **Do not use fork/join just for visual effect.** Use concurrency only when parallel execution is a requirement [VP-AD-search].
- **Keep sub-activities separate.** Use a call behavior action for a complicated step, and put its detail in a separate diagram [MS-AD-G].
- **Name the activity** after the use case it details (Microsoft convention): "The name of the whole activity is the same as the including use case" [MS-UCG].

### 2.4 Step-by-step method: deriving the diagram from requirements

Based on [MS-AD-G], [MS-UCG], and [VP-AD].

1. **Identify the process scope.** Which use case or business process is modeled? Name the activity after that use case or process.
2. **Find the entry trigger.** What starts the process: a user action, an external event, a timer? If the trigger is an external event, use an accept event action or an initial node, as appropriate [MS-AD-G].
3. **List the actions in order.** Read the requirements text and write each step as a short verb phrase. Keep to a few major actions. Break complicated steps out as call behavior actions.
4. **Identify the actor for each action.** Note who performs it (customer, system, payment gateway). This drives swimlanes.
5. **Connect the actions in sequence** with control flows. Each action ends before the next begins, unless you mark a fork.
6. **Find decisions.** Look for "if", "when", "unless", "otherwise", "depending on", "either ... or". Place a decision node. Write the guard on each outgoing flow in brackets. Ensure guards are mutually exclusive and cover all cases. Add an "else" branch or a "default" when the text leaves a case open.
7. **Find loops.** Look for "repeat", "until", "for each", "retry". Draw a branch that returns to an earlier action. Give the loop an exit guard.
8. **Find merges.** Where alternative branches rejoin, add a merge node before the next action.
9. **Find parallelism.** Look for "at the same time", "in parallel", "meanwhile", "while", "both". Place a fork before the parallel actions and a join after them. Ensure all branches reach the join. Use a flow final where a branch ends alone.
10. **Find data.** Note what data the process produces or consumes (order, invoice, token). Add object nodes where the data flow matters for a later design step. Skip them if not needed.
11. **Find signals and events.** Look for "notify", "wait for", "receives", "callback", "timeout". Use send signal or accept event actions where appropriate.
12. **Add start and end.** One initial node. Final nodes: activity final for normal end, plus error or cancel ends. Use a flow final for a parallel branch that ends alone.
13. **Add swimlanes** if two or more actors take part and handoffs matter.
14. **Check exceptions.** For each action that can fail, add a decision path for failure, and show where the flow goes: retry, notify, or end.
15. **Validate.** Run the checklist in Section 2.6.

**Questions to ask when the text is ambiguous.**
- What happens if this step fails? Is there a retry, a notification, or an end?
- Are these steps always done in this order, or can they happen in parallel?
- Who performs this step? Is it a person, the system, or an external service?
- Are the decision conditions exclusive? What if none applies?
- Is there a timeout or cancel path?

### 2.5 Common mistakes and fixes

1. **Decision used where parallel execution is meant.** Fix: use a fork if all branches run; use a decision if only one runs.
2. **Fork without a matching join.** Fix: add a join after the parallel branches, or use a flow final on branches that end alone.
3. **Join receiving a decision branch.** The join waits forever for the branch that was not taken. Fix: merge the alternative branches first, or restructure so the decision is before the fork.
4. **Decision with missing or overlapping guards.** Fix: make guards mutually exclusive and complete. Add an explicit else.
5. **Unlabeled decision outputs.** Fix: label every outgoing flow of a decision with a guard [VP-AD][MS-AD-G].
6. **Decision branches connected directly to an action.** Fix: merge the branches with a merge node first. Microsoft: "it would not be correct to connect from the decision node directly back to ... an action" [MS-AD-G].
7. **Merge used where a join is needed (or the reverse).** A merge rejoins alternatives; a join synchronizes concurrent flows [MS-AD-REF]. Fix: use merge for "either", join for "both".
8. **Flow final used where activity final is meant (or the reverse).** Fix: activity final ends the whole process; flow final ends one branch only [VP-AD][IBM-CN].
9. **Multiple initial nodes for one process entry.** Fix: use one initial node, unless there are truly independent triggers [VP-AD].
10. **Actions named as nouns or vague verbs** ("Processing", "Handle"). Fix: short verb phrase: "Validate Card", "Send Receipt" [VP-AD][MS-AD-G].
11. **Too many or too few actions.** Too fine: every variable assignment is an action. Too coarse: one action for the whole process. Fix: aim for a few actions per screen; use call behavior actions for detail [MS-AD-G].
12. **Actions with no incoming or no outgoing flow** (dead ends). Fix: connect them, or connect to an activity final [VP-AD].
13. **Swimlanes used for every detail, or with too many lanes.** Fix: limit lanes to actors that matter for handoffs [VP-AD-search].
14. **Loops with no exit.** Fix: every loop has a guarded exit branch.
15. **Fork and join used decoratively when the process is sequential.** Fix: use concurrency only when parallel execution is a real requirement [VP-AD-search].
16. **Showing the data structure inside the diagram.** Fix: data structure belongs in a class diagram. Use object nodes only for data flow [MS-AD-G].
17. **Missing error or cancel paths.** Fix: add a failure decision after each action that can fail, and an accept event action for cancel, if needed [MS-AD-G].

### 2.6 Quality checklist (yes/no)

1. Is there exactly one initial node (or multiple only for independent triggers)?
2. Does every action have an incoming and an outgoing control flow (or lead to a final node)?
3. Does every action have a verb-phrase name?
4. Does every decision have guards on all outgoing flows?
5. Are the guards mutually exclusive and complete (is there an else or default)?
6. Is every decision followed by a merge before the next action (not a direct connection to an action)?
7. Is every merge bringing together alternative (exclusive) flows, not concurrent ones?
8. Is every fork matched by a join, or does each parallel branch end in a flow final?
9. Does every join bring together concurrent flows only (not alternatives)?
10. Does a decision never sit inside a parallel branch before the join without a merge?
11. Is every loop guarded with an exit?
12. Is there at least one activity final node (or a flow final for each path)?
13. Are the final nodes correctly chosen (activity final for whole end, flow final for one branch)?
14. Are swimlanes used only where actors or systems hand off work, and are they labelled?
15. Are failure and cancel paths shown where the requirements mention them?
16. Are complicated actions either described briefly or linked to a sub-activity diagram?
17. Is the diagram at one consistent level of detail?

### 2.7 Worked example: "Place Order" (online shop)

Plain-text structure of the diagram. Swimlanes: Customer | Web Shop | Payment Gateway.

```
Activity: "Place Order"

Swimlane Customer:
  (initial node) ->
  [Action] "Review Cart"          -> (control flow) ->
  [Decision] "Has discount code?"
     [yes] -> [Action] "Apply Discount Code" (Customer) -> [Merge]
     [no]  -> ----------------------------------------------> [Merge]

Swimlane Web Shop:
  [Merge] -> [Action] "Check Stock" ->
  [Decision] "Stock available?"
     [no]  -> [Action] "Notify Out Of Stock" -> (activity final)
     [yes] -> [Fork]
                 |-> Swimlane Payment Gateway:
                 |     [Action] "Charge Payment"
                 |     -> [Decision] "Payment approved?"
                 |          [declined] -> [Action] "Notify Payment Declined"
                 |                          -> (activity final)
                 |          [approved] -> (continue to join)
                 |
                 |-> Swimlane Web Shop:
                       [Action] "Reserve Stock"  -> (continue to join)
                 [Join] (waits for both branches)
                 -> [Action] "Send Confirmation Email"
                 -> [Action] "Ship Order" (Shipping Provider lane)
                 -> (activity final)
```

Notes for the example:
- One initial node.
- Discount application is optional, so it is a decision with a merge, not an include.
- Stock check is a decision with explicit guards.
- The fork covers two concurrent branches: payment and stock reservation. Each runs in parallel and reaches the join.
- The payment decline branch ends the whole activity (activity final), because the order cannot continue. A flow final would be wrong here, because the other branch must not keep running.
- The decision inside the payment lane is resolved before the join: the approved path reaches the join; the declined path ends the activity. If the decline path also had to reach the join, it would need a merge before the join. Here it ends the activity instead, which avoids the join waiting forever.
- The join has exactly one matching fork.

---

## Sources

Primary/official (read):
- [MS-UCG] Microsoft Learn, "UML Use Case Diagrams: Guidelines" (VS 2013 docs, dd409432): https://learn.microsoft.com/en-us/previous-versions/visualstudio/visual-studio-2013/dd409432(v=vs.120)
- [MS-UCG-REF] Microsoft Learn, "UML Use Case Diagrams: Reference" (VS 2015 docs): https://learn.microsoft.com/en-us/previous-versions/visualstudio/visual-studio-2015/modeling/uml-use-case-diagrams-reference?view=vs-2015
- [MS-AD-G] Microsoft Learn, "UML Activity Diagrams: Guidelines" (VS 2013 docs, dd409465): https://learn.microsoft.com/en-us/previous-versions/visualstudio/visual-studio-2013/dd409465(v=vs.120)
- [MS-AD-REF] Microsoft Learn, "UML Activity Diagrams: Reference" (VS 2013 docs, dd409360): https://learn.microsoft.com/en-us/previous-versions/visualstudio/visual-studio-2013/dd409360(v=vs.120)
- [IBM-CN] IBM Rational Software Architect docs, "Control nodes": https://www.ibm.com/docs/zh-tw/SS8PJ7_9.6.1/com.ibm.xtools.modeler.doc/topics/cctrlnodes.html
- [VP-UC] Visual Paradigm, "What is use case diagram" guide: https://www.visual-paradigm.com/guide/uml-unified-modeling-language/what-is-use-case-diagram/
- [VP-AD] Visual Paradigm, "UML activity diagram notation guide": https://guides.visual-paradigm.com/uml-activity-diagram-notation-guide/
- [DUR] Tobias Dürschmid, Software Engineering book, "UML Use Case Diagrams": https://tobiasduerschmid.github.io/SEBook/uml_use_case_diagram.html
- [FOW] Martin Fowler, "Include And Extend" (bliki): https://martinfowler.com/bliki/IncludeAndExtend.html

Search-snippet only (not fetched in full; used for cross-checks):
- [VP-IE] Visual Paradigm, "include and extend use cases" blog: https://blog.visual-paradigm.com/include-and-extend-use-cases/ (and https://ai.visual-paradigm.com/?p=4899)
- [ACAD] "Digging into Use Case Relationships" (academic paper): https://www.academia.edu/96132268/Digging_into_Use_Case_Relationships
- [UML-DIAG-SEARCH] uml-diagrams.org, activity diagram controls and reference pages: https://uml-diagrams.org/activity-diagrams-controls.html and https://www.uml-diagrams.org/activity-diagrams-reference.html (fetch failed on TLS certificate; snippets only)
- [UML-DIAG-UC] uml-diagrams.org, use case reference and include page: https://www.uml-diagrams.org/use-case-reference.html and https://www.uml-diagrams.org/use-case-include.html (fetch failed on TLS certificate; snippets only)
- [VP-AD-search] Visual Paradigm guides on activity diagrams (fork/join, swimlanes, flow final): https://guides.visual-paradigm.com/?p=6912 and https://www.visual-paradigm.com/learning/handbooks/software-design-handbook/activity-diagram.jsp
- Warwick UML notes on include/extend arrow direction: https://www.dcs.warwick.ac.uk/~ananda/umlNotes/node79.html
- O'Reilly, "Use Cases: Patterns and Blueprints", ch. 9 (include vs extend): https://www.oreilly.com/library/view/use-cases-patterns/0131451340/ch09.html
- IBM, "Extend relationships": https://www.ibm.com/docs/SS8PJ7_9.7.0/com.ibm.xtools.modeler.doc/topics/cextend.html

Not reached (should be checked before finalizing the skill):
- OMG UML 2.5.1 specification (omg.org): normative definitions of include/extend, activity node semantics, and token rules for fork/join/decision/merge.
- uml-diagrams.org pages (TLS error during fetch).
- Scott Ambler, agilemodeling.com activity diagram guidance (domain did not resolve).
- Martin Fowler, UML Distilled, activity diagram chapter (not fetched).
- Sparx Enterprise Architect documentation (not fetched).
- Microsoft Learn pages for newer Visual Studio versions were not checked; the cited pages are VS 2013/2015.
