# Research: Supporting Architecture and Analysis Diagrams

Scope: UML Component, UML Deployment, DFD, C4 model, UML Package and Object, BPMN basics.
Purpose: rule base for a "how to draw diagrams correctly" skill for Claude.

**Verification status (read this first)**
- C4 rules: verified from the official site c4model.com (home, system-context, container, component, code, notation pages).
- DFD rules: verified from IBM, Allan Nait-Ibrahim course rules page, and search summaries of Lucid, Visual Paradigm and others.
- BPMN rules: verified from draw.io and the Wikipedia BPMN article.
- UML component, deployment, package, object: verified from Wikipedia articles (which cite the OMG UML 2.5.x spec) and a uOttawa thesis reproduction of the spec. **The uml-diagrams.org reference pages and the OMG specification PDF could not be fetched directly (TLS certificate error), so UML claims are second-hand. Check exact symbol semantics against the OMG UML 2.5.1 spec before shipping the skill.**
- Where sources disagree, the conflict is stated in a "Conflict" note.

---

## 1. UML Component Diagram

### 1.1 Purpose
- Shows the modular structure of a system: components, the interfaces they provide and require, and how those interfaces are wired together.
- Components are "wired together to form larger components or software systems" (UML 2.5.1 via Wikipedia).

### 1.2 When to use / not use
- USE: to show deployable or replaceable modules, their contracts (provided and required interfaces), and dependencies between modules (e.g. Web UI, API service, payment adapter).
- USE: to document plug-in or adapter boundaries.
- DO NOT USE: for runtime topology (use Deployment). DO NOT USE for message order (use Sequence). DO NOT USE for class-level detail (use Class).
- DO NOT USE for C4-style "box and arrow" overviews unless you also want UML interface semantics. C4 Container diagrams are the lighter alternative for stakeholders.

### 1.3 Audience
- Architects and developers. Less useful for non-technical readers.

### 1.4 Notation elements
| Element | Meaning |
|---|---|
| Component (rectangle with the `«component»` keyword, or the UML 1.x protruding-tab style, still allowed in UML 2.5) | A modular, replaceable unit with encapsulated contents |
| Provided interface (lollipop / ball) | An interface the component offers to others |
| Required interface (socket / half-circle) | An interface the component needs from others |
| Assembly connector (ball and socket joined) | Links one component's required interface to another's provided interface |
| Port (small square on the component boundary) | A typed interaction point; may expose provided and/or required interfaces |
| Delegation connector (from a port/interface on the component boundary to an inner part) | Forwards an external interface to an internal part |
| Dependency (dashed arrow with `«use»` or similar) | General usage dependency |
| Artifact (`«artifact»` rectangle) | Physical file or deployable unit that implements a component (e.g. `order-service.jar`) |

**Conflict (provided vs required symbol):**
- Wikipedia (UML 2.5.1 citation): lollipop = provided, socket = required.
- O'Reilly UML 2.0 in a Nutshell (ch. 5): ball half of a ball-and-socket = provided, socket = required. Same convention.
- draw.io summary (via search): required = lollipop, provided = socket. **Opposite.**
- Rule for the skill: use the convention lollipop = provided, socket = required (two sources agree), and add a legend on every diagram.

### 1.5 Drawing rules and naming
- Every component has a name. Use the deployable or module name (`Payment Adapter`), not a class name.
- Label every interface with its name (`IPaymentGateway`). Interfaces are named with an `I` prefix by convention, not by the UML standard.
- Each assembly connector must go from a **required** interface (socket) to a **provided** interface (lollipop). A validator rejects the reverse. An Eclipse forum thread reports that a connector drawn in the wrong direction or type (delegation instead of assembly) was rejected.
- Use delegation connectors only for connections across a component boundary. Do not use them between two sibling components.
- Use the rectangle-with-compartment form when interfaces are many; otherwise use lollipops and sockets.
- Show dependency arrows only where a component actually uses another. Do not draw one arrow per method.

### 1.6 Method: derive from architecture or code
1. List deployable/cohesive modules (folders with their own package, separately built projects, services).
2. For each module, list the interfaces it exposes (public API, controllers, exported functions) = provided.
3. For each module, list the interfaces it calls (imported interfaces, HTTP clients, injected services) = required.
4. Match each required interface to a provided interface in another module. Draw assembly connectors. Unmatched required interfaces point to external systems: draw them as stubs labeled with the external system.
5. Add artifacts if build output is relevant.
6. Check: every module boundary in the code corresponds to one component.

### 1.7 Common mistakes
1. Drawing classes as components. Fix: one component per deployable/cohesive module.
2. Reversing socket and lollipop or drawing an assembly from provided to provided. Fix: required to provided only.
3. Showing internal classes inside components. Fix: stop at module level; use Class diagrams for internals.
4. Mixing deployment nodes into the component diagram. Fix: put servers and containers on a Deployment diagram.
5. Unlabeled interfaces. Fix: name every provided and required interface.
6. Arrows between components without an interface. Fix: connect through interfaces, or use a dependency only when no interface exists yet, and say so.
7. Using delegation between siblings. Fix: delegation only across the parent boundary.
8. Undocumented symbol convention. Fix: add a legend for lollipop/socket and stereotypes.

### 1.8 Quality checklist
- [ ] Every component is a deployable or cohesive module (not a class)?
- [ ] Every provided and required interface is named?
- [ ] Every assembly connector goes required to provided?
- [ ] Delegation connectors used only across a component boundary?
- [ ] External systems shown as labeled stubs, not as internal components?
- [ ] Legend explains lollipop, socket, stereotypes?
- [ ] No deployment nodes or sequence messages on the diagram?

### 1.9 Worked example (web app)
```
[Browser SPA] --(required: IOrderApi)--> (provided: IOrderApi) [API Service]
[API Service] --(required: IPaymentGateway)--> (provided: IPaymentGateway) [Payment Adapter]
[API Service] --(required: IOrderRepository)--> (provided: IOrderRepository) [Data Access]
[Payment Adapter] --(required: PaymentGateway HTTP API)--> stub [External Payment Gateway]
[Data Access] --(required: SQL)--> stub [Database]
```
Legend: lollipop = provided; socket = required; stub = external system (not owned).

---

## 2. UML Deployment Diagram

### 2.1 Purpose
- Shows the run-time physical or execution topology: nodes, the software artifacts deployed on them, and the communication paths between nodes.

### 2.2 When to use / not use
- USE: to show how artifacts map to servers, containers, VMs, devices, and to show network communication paths.
- USE: to document environments (production vs staging) separately.
- DO NOT USE: for logical module structure (Component) or for stakeholder overviews (C4 Deployment is simpler).
- DO NOT USE for a single environment with one server: a plain textual or table list may be clearer.

### 2.3 Audience
- Operations, DevOps, architects, infrastructure reviewers.

### 2.4 Notation elements
| Element | Meaning |
|---|---|
| Node (3-D box) | A run-time computational resource |
| Device node (`«device»`) | Hardware resource with processing and memory (computer, phone, server) |
| Execution environment node (`«executionEnvironment»`) | Software that hosts other executables (web server, JVM, container runtime, DB engine) |
| Artifact (`«artifact»` rectangle) | Physical piece of information: file such as `.jar`, `.war`, `.exe`, DB schema script |
| Artifact inside node box | Artifact deployed on that node (static deployment) |
| Dependency with `«deploy»` (dashed arrow) | Dynamic deployment of an artifact instance onto a node |
| Communication path (association line) | Connection between nodes; label with protocol or medium (HTTPS, JDBC, TCP/IP) |
| Deployment specification (`«deployment spec»`) | Configuration properties of a deployed artifact (e.g. execution, transaction settings) |
| Manifestation (`«manifest»`) | Relationship from an artifact to the model element it implements |
| Nesting | Subnode inside a node (e.g. container inside VM inside server) |

Note: Wikipedia cites OMG UML 2.5.2 but links the 2.5.1 PDF. Treat the version as "UML 2.5.x".

### 2.5 Drawing rules and naming
- Name each node with its role and host (`Web Server (nginx)`, `App Server (Node 20)`, `DB Server (PostgreSQL 16)`).
- Put the technology in the node name or stereotype.
- Put artifacts inside the node that runs them. Do not place an artifact outside any node.
- Label every communication path with protocol and port where known.
- A node may stand for a cluster; state the cluster size in its name (e.g. `App Server x3`).
- Show each environment on its own diagram.

### 2.6 Method
1. Read deployment config: Dockerfiles, docker-compose, Kubernetes manifests, Terraform, CI/CD scripts, `.env` (values only, not secrets).
2. Each host, VM, container, or managed service = node. Each runtime that hosts code (web server, JVM) = execution environment nested in the node.
3. Each build output (jar, image, static bundle, DB migration script) = artifact; place inside the node it runs on.
4. Each network link between hosts (load balancer to app, app to DB) = communication path; label protocol and port.
5. Each external managed service (payment gateway) = node or external stub, marked as not owned.
6. Check: each artifact corresponds to a component or a container; each node exists in config.

### 2.7 Common mistakes
1. Drawing a logical module as a node. Fix: modules are components; nodes are hosts.
2. Artifacts outside any node. Fix: nest each artifact in its host node.
3. Communication lines without protocol. Fix: label protocol and port.
4. Mixing environments on one diagram. Fix: one diagram per environment.
5. Listing containers without their host. Fix: nest container inside VM or server.
6. Putting secrets or credentials in node names or properties. Fix: omit secret values.
7. Confusing device and execution environment. Fix: hardware = device; software host = execution environment.

### 2.8 Quality checklist
- [ ] One diagram per environment?
- [ ] Every node is a host or runtime, with technology named?
- [ ] Every artifact sits inside its node?
- [ ] Every communication path labeled with protocol or medium?
- [ ] Node counts (clusters) stated?
- [ ] No secrets?
- [ ] Legend present?

### 2.9 Worked example (web app, production)
```
«device» Client Browser                              [Browser] (no artifact)
   | HTTPS 443
«device» Edge: Load Balancer
   | HTTP 8080
«device» App Server x2
   «executionEnvironment» Node.js 20
      «artifact» api-service.zip
      «artifact» spa-bundle (static files)
   | JDBC / TCP 5432
«device» DB Server
   «executionEnvironment» PostgreSQL 16
      «artifact» schema-migrations.sql
   External (not owned):
«device» Payment Gateway (SaaS)  <-- HTTPS 443 from App Server
```

---

## 3. DFD (Data Flow Diagram)

### 3.1 Purpose
- Shows how data moves through a system: external sources and sinks, processes that transform data, data stores where data rests, and the flows between them.
- Focus: data, not control flow or timing.

### 3.2 When to use / not use
- USE: requirements and analysis of information systems, especially data transformation (order processing, reporting, batch pipelines).
- USE: to check that every data store and flow in a design is accounted for.
- DO NOT USE: to show decision logic (use Activity or BPMN), object interaction over time (use Sequence), or static data structure (use ERD or Class).
- DO NOT USE: as an object model; processes are functions, not classes.

### 3.3 Audience
- Analysts, business stakeholders, developers, auditors.

### 3.4 Notation (two common sets)
| Element | Yourdon (Yourdon-DeMarco / Yourdon-Coad) | Gane-Sarson |
|---|---|---|
| External entity | Rectangle | Rectangle |
| Process | Circle (bubble) | Rounded-corner rectangle |
| Data store | Two parallel horizontal lines (open rectangle) | Open-ended rectangle (open on the right) |
| Data flow | Arrow (single-headed) | Arrow (single-headed) |

- Meaning: external entity = a person, system, or organisation outside the system boundary that sends or receives data; process = transforms data; data store = data at rest; data flow = data in motion.
- **Conflict:** a Visual Paradigm page swaps the process shapes (Yourdon rounded rectangles; Gane-Sarson rectangles with circles). Most sources (IBM, Lucid, SmartDraw) say Yourdon = circles and Gane-Sarson = rounded rectangles. Use the majority.
- Naming: IBM calls the Yourdon set "Yourdon and Coad"; many course notes call it "Yourdon-DeMarco". Both refer to the same symbols.

### 3.5 Levels
- **Context diagram (Level -1 or "Level 0 context"):** one process (numbered 0 by some sources) representing the whole system, plus all external entities and the data flows between them. No data stores (in the strict rules), because stores are internal.
- **Level 0 (overview):** the single process decomposed into its main sub-processes (numbered 1, 2, 3...), with the data stores that are internal, and the same external entities and flows as the context diagram. IBM: Level 0 "visualizes the entire system as a single process" in the context view; Level 1 "explores the component parts... in more detail"; Level 2 and 3 go further.
- **Level 1, Level 2:** each process at the previous level is decomposed into numbered sub-processes (e.g. 2.1, 2.2, 2.3).
- Rule of thumb: about 5 plus or minus 2 processes per diagram (one source) or 3 to 7 bubbles per Level 1 DFD (another). Treat as a guideline, not a rule.

### 3.6 Drawing rules and naming
- **Processes:** label with a verb phrase (e.g. "Validate order", "Calculate tax"). Avoid "Handle", "Process", "Do".
- **Data flows:** label with a noun or noun phrase (e.g. "Order request", "Payment receipt"). Name the data, not the action.
- **Data stores:** label with a noun or noun phrase (e.g. "Orders", "Customer file").
- **External entities:** label with the role or system name (e.g. "Customer", "Payment gateway").
- Every process must have at least one input and one output.
- Data flows between two processes, between a process and a store, between a process and an external entity. Flow types not allowed: store to store, external entity to external entity (in strict rules).
- A data store cannot be connected directly to an external entity (IBM). An external entity cannot send data directly to a data store (IBM).
- Data flows should not cross (IBM: "for clarity").
- **Balancing:** inputs and outputs of a parent process at level N must match the union of the external inputs and outputs of its child diagram at level N+1 (allannait course rule 5.5: "dataflows coming into and going out of an entire level correspond to the dataflows" at the next lower level).
- Numbering must be consistent and hierarchical (e.g. 2 -> 2.1, 2.2).
- Read-only and write-only data stores are a warning sign (course rule: "beware of read-only or write-only stores"). Check the store has both a writer and a reader.

### 3.7 DFD error types (from course notes)
- **Black hole:** a process has input but no output. Fix: add the missing output flow, or the process is a sink (should be an external entity).
- **Miracle (white hole):** a process has output but no input. Fix: add the missing input flow.
- **Gray hole:** a process has outputs that its inputs cannot support (insufficient input for the output produced). Fix: add or label the missing input, or split the process.
- **Unbalanced decomposition:** child diagram flows do not match parent flows. Fix: reconcile flows at each level.

### 3.8 Method
1. Identify external entities: people, systems, and organisations that send or receive data. Draw them outside a boundary.
2. Draw the context diagram: one process for the system, all external flows. No stores.
3. List the main functions from requirements or use cases. Each = a process candidate.
4. Identify data stores from data needs: stored entities, files, tables, caches, queues. Each should later map to an ERD entity or a store.
5. Draw Level 0: main processes, internal stores, flows. Balance with the context.
6. Decompose each Level 0 process to Level 1 if it is complex. Balance again.
7. Name processes (verb phrase), flows (noun), stores (noun), entities (role).
8. Run the error checklist (black hole, miracle, gray hole, balancing, store rules).

### 3.9 Common mistakes
1. Showing control flow (if/then, loops) as data flow. Fix: use Activity or BPMN for decision logic.
2. Processes named with "Handle" or "Process". Fix: verb phrase with specific object.
3. Flows named with verbs. Fix: name the data.
4. Store connected to an external entity directly. Fix: route through a process.
5. Unbalanced child diagram. Fix: match flows at each level.
6. Black and miracle holes left in. Fix: add missing flows or decompose.
7. Physical details (tables, files, screens) in the logical DFD. Fix: keep logical names; put physical design in ERD or Component.
8. Mixing notations. Fix: pick Yourdon or Gane-Sarson and state it in the legend.

### 3.10 Quality checklist
- [ ] Context diagram has one process and only external entities plus flows?
- [ ] Every process has at least one input and one output?
- [ ] Process labels are verb phrases; flow and store labels are nouns?
- [ ] No store connected directly to an external entity?
- [ ] Levels balanced: parent flows = child boundary flows?
- [ ] Numbering consistent and hierarchical?
- [ ] No black holes, miracles, or unexplained gray holes?
- [ ] Notation named in legend?

### 3.11 Worked example (web app, Level 0)
```
Context (one process "0 Order and payment system"):
  [Customer] -- Order request -->  (0)  -- Order confirmation --> [Customer]
  [Payment gateway] <-- Payment request -- (0) -- Payment result --> (0)
  Note: no stores at context level.

Level 0 (decomposition of process 0):
  (1 Accept order)     <- Order request from [Customer]
  (1 Accept order)     -> Order record to <D1 Orders>
  (2 Process payment)  <- Order record from <D1 Orders>
  (2 Process payment)  -> Payment request to [Payment gateway]
  [Payment gateway]    -> Payment result to (2 Process payment)
  (2 Process payment)  -> Payment record to <D2 Payments>
  (3 Confirm order)    <- Payment record from <D2 Payments>
  (3 Confirm order)    -> Order confirmation to [Customer]
Balance: inputs/outputs of 0 = Order request, Customer confirmation,
         Payment request, Payment result (same as context).
```

---

## 4. C4 Model (Simon Brown)

### 4.1 Purpose
- A hierarchical set of diagrams for software architecture at four zoom levels: System Context, Container, Component, Code. Created by Simon Brown (2006-2011), drawing on UML and the 4+1 model.
- Scope: static structure at different abstraction levels; no delivery process prescribed.
- Notation independent: you may use any shapes and colours, but every diagram must have a key.

### 4.2 When to use / not use
- USE: to communicate architecture to mixed audiences; start with Context and Container (Brown recommends this pair for newcomers).
- USE: as the default architecture overview for any software system.
- DO NOT USE: as a replacement for Sequence (behavior), ERD (data), or detailed Deployment in production runbooks. C4 has supplementary Dynamic and Deployment diagrams for these.
- DO NOT USE Component or Code diagrams by default: the site says to create them "only if you feel they add value".

### 4.3 Audience (per level)
| Level | Shows | Audience |
|---|---|---|
| 1. System Context | Your software system as a box, with users (people) and external systems around it | Everyone, technical and non-technical |
| 2. Container | Applications and data stores inside the system (web app, SPA, mobile app, API, database schema, message broker) with technology choices and communication | Technical people: architects, developers, ops, support |
| 3. Component | Components inside one container (responsibilities, technology) | Architects and developers |
| 4. Code | Classes, interfaces, functions, DB tables inside one component (UML class or ER notation) | Architects and developers; generate on demand from IDE |

### 4.4 Notation elements and labeling rules
- **Software system:** the system in scope is the primary box. External systems are supporting elements.
- **Person:** an actor (user, role, persona). Drawn as a person icon or stick figure.
- **Container:** "an application or a data store" (web app, SPA, mobile app, API, database schema, file system).
- **Component:** grouping of related functionality inside a container with an interface.
- **Code element:** class, interface, function, table.
- Every diagram must have: a **title** stating type and scope (e.g. "System Context diagram for Order System"), and a **key/legend** explaining all shapes, border styles, lines and arrowheads.
- Every element must have an explicit **type** (Person, Software System, Container, Component).
- Every element must have a short **description** of its responsibilities.
- Every container and component must have a **technology** stated (e.g. "Single-page app, React").
- Every line must represent a **unidirectional** relationship.
- Every line must be **labelled**, with the label matching direction and intent (e.g. "Reads orders from"). Avoid vague labels such as "Uses".
- Relationships between containers must have **technology or protocol** labelled (e.g. "Makes API calls to [JSON/HTTPS]").
- Colours are not prescribed; keep them consistent in and across diagrams; consider black-and-white printing and colour blindness.
- Acronyms must be understandable or explained in the key.

### 4.5 Level rules
- **Context:** technology and protocol details are not important here; focus on people and systems. Labels name people and systems, not technologies.
- **Container:** shows technology choices and how containers communicate. Do not include deployment details (they vary by environment; use a Deployment diagram per environment).
- **Component:** only for containers complex enough to need it. Shows components with responsibilities and technology. Supporting elements: other containers, people and systems connected to these components.
- **Code:** only for the most important or complex components. Show only the attributes and methods that tell the story. Prefer generation from tooling.

### 4.6 Method
1. Context: list the users (people) and external systems that interact with the system. Draw the system as one box. Label each relationship with purpose.
2. Container: list deployable or runnable parts of the system (web app, API, DB, queue, scheduled job). For each, name the technology. Draw relationships with protocol.
3. Component: for each container with real internal structure, list the major modules (controllers, services, repositories, adapters). Only if it adds value.
4. Code: only for a critical component, or generated from the IDE.
5. Add a key and title to every diagram. Check the lines are unidirectional and labelled.
6. Optional: draw Dynamic diagrams for key flows, and Deployment diagrams per environment.

### 4.7 Common mistakes
1. Drawing all four levels for every system. Fix: Context + Container by default; others only when they add value.
2. Technology in a Context diagram. Fix: keep to people and systems.
3. Deployment details (servers, clusters) in a Container diagram. Fix: move to a Deployment diagram per environment.
4. Unlabeled arrows or vague labels ("Uses"). Fix: specific verb phrase plus protocol.
5. Bidirectional arrows. Fix: two unidirectional lines, each labelled.
6. Missing technology on containers. Fix: state it on each container.
7. Missing key or title. Fix: add a title with type and scope and a legend.
8. Treating Component as a class diagram. Fix: components are groupings with responsibilities; code elements belong to level 4.

### 4.8 Quality checklist
- [ ] Each diagram has a title with type and scope?
- [ ] Each diagram has a key/legend?
- [ ] Each element has type, description, and (for container/component) technology?
- [ ] Each line is unidirectional and labelled with a specific intent?
- [ ] Container relationships have protocol or technology?
- [ ] No deployment details in Context or Container?
- [ ] Component and Code diagrams exist only where they add value?

### 4.9 Worked example (web app)
```
SYSTEM CONTEXT: "System Context diagram for Online Shop"
  [Customer] (Person)           --- Browses and places orders using --> [Online Shop] (Software System)
  [Online Shop]                 --- Charges payments via --> [Payment Gateway] (External Software System)
  [Online Shop]                 --- Sends order emails via --> [Email Service] (External Software System)

CONTAINER: "Container diagram for Online Shop"
  [Customer] (Person)
  [Web SPA] (Container, React)        --- Makes API calls to [JSON/HTTPS] --> [API] (Container, Node.js)
  [API] (Container, Node.js)          --- Reads and writes orders [SQL/TCP] --> [Database] (Container, PostgreSQL)
  [API] (Container, Node.js)          --- Charges payment [HTTPS/REST] --> [Payment Gateway] (external)
  [Customer] browses                  --- Loads app [HTTPS] --> [Web SPA]
```

---

## 5. UML Package Diagram and Object Diagram (brief)

### 5.1 Package diagram
- **Purpose:** groups model elements into namespaces and shows dependencies between packages (layering, modularity).
- **Notation:** a package is a folder-tab rectangle. Members are drawn inside the boundary, or the package name is written inside the rectangle if they are not drawn.
- **Dependencies:**
  - Package import (`«import»`, dashed arrow): an importing namespace gets the public members of the target package. An unlabelled dependency between packages is treated as import by default.
  - Package merge (`«merge»`): contents of two packages are combined. **Conflict:** the Wikipedia article says merge is "no longer used" in UML 2.5.1 yet still describes its semantics. Avoid merge unless the spec you target includes it.
  - Access (`«access»`): listed as a dependency type; sources were thin on rules.
- **Rules:** each package is an encapsulated namespace; names must be unique within it; elements can be referenced unqualified if owned, imported, or in an enclosing namespace (uml-diagrams.org summary).
- **Mistakes and fixes:** drawing classes as packages (fix: package = namespace or module); cyclic package dependencies not called out (fix: flag and remove); package names not matching code folders (fix: align).
- **Worked example:** `[UI] --«import»--> [Application] --«import»--> [Domain]`; `[Infrastructure] --«import»--> [Domain]`. No cycle.

### 5.2 Object diagram
- **Purpose:** a snapshot of instances and links at one point in time, usually to illustrate a class diagram or test an invariant.
- **Notation:** an object (instance) is a rectangle with name and class: `instanceName : ClassName`. Attributes shown as slots with values. Links are lines between instances (instances of associations).
- **Relation to class diagram:** same notation family; class = type, object = instance. UML 2.5 does not formally define object diagrams (uml-diagrams.org; Wikipedia notes UML 2.5.1 gives notation for instances).
- **Unverified:** the underlining of instance names is a common UML convention but was **not** confirmed by the sources read. Verify in the spec.
- **Rules:** objects must conform to classes (same class name, slot names match attributes); links must match association ends.
- **Mistakes and fixes:** using object diagrams as general design (fix: use them only as examples or snapshots); slot values not matching class types (fix: check types); no context of when the snapshot applies (fix: state the scenario in a note).
- **Worked example:** `o1 : Order { id = 1001, status = "PAID" } --- o2 : Customer { name = "A" }`.

---

## 6. BPMN Basics (brief)

### 6.1 Purpose
- Business Process Model and Notation (OMG BPMN 2.0): models business processes for analysts and stakeholders, including who does what and how organisations exchange messages.

### 6.2 When to prefer BPMN over UML Activity
- PREFER BPMN when:
  - the audience is business stakeholders or analysts;
  - the process crosses organisations or roles (pools and lanes needed);
  - you need to show message exchange between participants (message flow);
  - you need richer event and gateway types (timers, boundary events, parallel, event-based).
- PREFER UML Activity when:
  - you model software behaviour (method logic, use case steps) for developers;
  - the diagram lives inside a UML model with other UML diagrams.
- Source: Wikipedia BPMN says the flowchart is "very similar to activity diagrams from UML", BPMN has a larger symbol set, and BPMN is for business processes only. draw.io says BPMN "makes it a good choice to document processes for stakeholders in any department." The choice rule above is my judgement; no source gave a formal rule.

### 6.3 Elements
| Element | Meaning |
|---|---|
| Pool | Whole organisation or major participant (system, company, customer). Pools separate participants |
| Lane | Role or sub-unit inside a pool; organises tasks |
| Task | A unit of work; complex tasks marked with `+` (sub-process) |
| Gateway | Decision or merge/split: exclusive (XOR), inclusive (OR), parallel (AND), event-based. Gateways route flow, they do not decide |
| Event | Start (thin circle), intermediate, end (thick circle); timers, messages, errors |
| Sequence flow | Solid line with solid arrowhead; order of execution; **never crosses pools** |
| Message flow | Dashed line; communication between two pools; **never connects activities within the same pool** |
| Data object | Document or data item used by tasks |

### 6.4 Rules and mistakes
- Sequence flow must stay within a pool. Message flow must cross pools.
- Every gateway that splits flow should have a matching merge (not always enforced, but expected).
- Mistakes: using BPMN for data models (fix: use ERD); sequence flow across pools (fix: message flow); gateways without labels on branches (fix: label conditions).

### 6.5 Quality checklist
- [ ] Pools map to real participants?
- [ ] Sequence flows stay in one pool; message flows cross pools?
- [ ] Gateway branches labelled with conditions?
- [ ] One start and at least one end per pool process?

---

## 7. Which diagram for which question?

| Project question | Diagram |
|---|---|
| Who uses the system and what can they do? | Use Case |
| What are the business rules / steps of a process? | Activity (software) or BPMN (business, cross-team) |
| How do objects interact over time for one scenario? | Sequence |
| What are the classes, attributes and relationships? | Class |
| What is the database structure? | ERD |
| What is the lifecycle of one entity (states)? | State Machine |
| How is the system divided into modules and what are their interfaces? | Component |
| How is the system deployed on hardware or containers? | Deployment |
| What data moves between parts, and where is it stored? | DFD |
| What is the big picture for stakeholders? | C4 Context |
| What are the main deployable parts and their technology? | C4 Container |
| How is a container structured internally? | C4 Component (optional) |
| How are packages or namespaces layered? | Package |
| What does a concrete snapshot of instances look like? | Object |

### 7.1 Recommended order during project analysis
1. **Requirements:** Use Case diagram (actors and goals); Activity or BPMN for business processes; DFD context and Level 0 for data flows (optional, for information systems).
2. **Design:** C4 Context and Container; ERD for data; Class for domain model; Sequence for key use cases; State Machine for entities with lifecycle.
3. **Implementation:** Component diagram for modules; Deployment for environments; C4 Component and Code only where useful; Package for code structure; Object diagrams as examples.

### 7.2 Consistency rules between diagrams
- Every use case has at least one Activity or Sequence diagram realizing it.
- Every message in a Sequence diagram must exist as an operation on a class (Class diagram).
- Every ERD entity maps to a Class (or is explicitly a value type or persistence-only table).
- Every DFD data store maps to an ERD entity or table.
- Every DFD process maps to a class, service, or component operation.
- Every C4 Container maps to a Deployment node or artifact.
- Every Component provided interface is used by at least one required interface or an external consumer.
- Every external entity in DFD matches a Use Case actor or C4 Context external system.
- Every State Machine transition corresponds to an operation or event in the Class diagram.
- Every BPMN pool maps to an actor or external system in the Use Case or C4 Context.

---

## Sources

- C4 model home: https://c4model.com/ (verified: four levels, supplementary diagrams, notation independent)
- C4 System Context: https://c4model.com/diagrams/system-context (verified)
- C4 Container: https://c4model.com/diagrams/container (verified)
- C4 Component: https://c4model.com/diagrams/component (verified)
- C4 Code: https://c4model.com/diagrams/code (verified)
- C4 Notation: https://c4model.com/diagrams/notation (verified)
- C4 FAQ: https://c4model.com/faq (search result, not fetched)
- InfoQ, C4 architecture model: https://www.infoq.com/articles/c4-architecture-model/ (search result, not fetched)
- UML Component Diagram (Wikipedia, cites UML 2.5.1): https://en.wikipedia.org/wiki/Component_diagram (verified)
- UML Component Diagrams Reference (uml-diagrams.org): https://uml-diagrams.org/component-diagrams-reference.html (search result; fetch failed with TLS error)
- UML Deployment Diagram (Wikipedia, cites UML 2.5.2 with 2.5.1 PDF): https://en.wikipedia.org/wiki/Deployment_diagram (verified)
- UML spec reproduction, deployment section 10.4 (uOttawa): https://site.uottawa.ca/~tcl/gradtheses/mnojoumian/ThesisFiles/FinalSpec/UML/10.4.html (verified)
- UML spec reproduction, component (uOttawa): https://site.uottawa.ca/~tcl/gradtheses/mnojoumian/ThesisFiles/FinalSpec/UML/8.3.2.html (search result)
- O'Reilly UML 2.0 in a Nutshell, Component Views: https://www.oreilly.com/library/view/uml-20-in/0596007957/ch05s02.html (search result)
- O'Reilly UML 2.0 in a Nutshell, Deployment Diagrams: https://www.oreilly.com/library/view/uml-20-in/0596007957/ch06.html (search result)
- draw.io component diagrams: https://www.drawio.com/docs/diagram-types/uml/component-diagrams/ (search result; conflicts on lollipop/socket)
- Package diagram (Wikipedia, cites UML 2.5.1): https://en.wikipedia.org/wiki/Package_diagram (verified)
- UML package diagrams reference (uml-diagrams.org): https://uml-diagrams.org/package-diagrams-reference.html (search result; fetch failed)
- Object diagram (Wikipedia): https://en.wikipedia.org/wiki/Object_diagram (verified)
- DFD rules, Allan Nait-Ibrahim course (ANAP1525): https://allannait.github.io/anap1525/dfd/rules.html (verified)
- DFD symbols and levels, IBM: https://www.ibm.com/think/topics/data-flow-diagram (verified)
- DFD symbols, Lucid: https://lucid.co/diagram/dfd/symbols-and-notation (redirected from lucidchart; search result)
- DFD symbols, Visual Paradigm (conflict on process shapes): https://skills.visual-paradigm.com/?p=1136 (search result)
- DFD symbols, SmartDraw: https://www.smartdraw.com/data-flow-diagram (search result)
- DFD symbols, TechTarget: https://www.techtarget.com/data-technologies/definition/What-is-a-data-flow-diagram-DFD (search result)
- DFD mechanics slides (black hole, miracle, gray hole): https://www.slideshare.net/slideshow/dfd-mechanics/9211310 (search result)
- BPMN basics, draw.io: https://www.drawio.com/docs/diagram-types/bpmn-2-0/ (verified)
- BPMN (Wikipedia): https://en.wikipedia.org/wiki/Business_Process_Model_and_Notation (verified)
- BPMN lecture, Univ. of Crete: https://www.csd.uoc.gr/~hy565/lectures/BPMN_lecture.pdf (search result)
- Package/object notes, uml-diagrams.org overview: https://uml-diagrams.org/class-diagrams-overview.html (search result)

**Not accessed:** OMG UML 2.5.1 specification (formal/2017-12-05) and OMG BPMN 2.0.2 specification. Recommended for final verification of symbol semantics, especially component connectors, deployment «deploy»/«manifest», package access, and object-diagram instance underlining.
