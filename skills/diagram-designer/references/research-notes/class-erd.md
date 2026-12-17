# Research: UML Class Diagram and ERD drawing rules

Purpose: source-backed drawing rules for a "how to draw diagrams correctly" skill.
Confidence legend: **[V]** verified in a fetched source; **[S]** seen only in search snippets or secondary material; **[GAP]** not verified, needs a primary source before the skill asserts it.

Important caveats up front:
- The OMG UML 2.5.1 specification itself could not be fetched (OMG returned 403). UML rules below come from secondary sources that cite UML 2.x (Wikipedia, Visual Paradigm, draw.io, agilemodeling.com, Fowler). Treat the OMG PDF as the tie-breaker if the skill must be normative.
- uml-diagrams.org returned a certificate error; only search snippets were seen from it.
- Sources disagree on the meaning of aggregation (see Section 2.2).

---

## PART A. UML CLASS DIAGRAM

### A1. Purpose and when to use

- Shows static structure: classes, their attributes and operations, and how classes relate.
- Three levels of detail (Ambler, agilemodeling.com style guide [V]: "UML class diagrams are used for a variety of purposes, from understanding your requirements to describing your detailed design"):
  - **Domain (analysis / conceptual) class diagram**: business concepts and their relationships. Identify responsibilities, not operations. Visibility is not shown (Ambler: "Show visibility only on design models"; "Show types only on design models"). Show types on analysis models only when the type is a real requirement.
  - **Design (implementation) class diagram**: software classes. Show visibility, types, operations, and language-specific naming.
  - Implementation-level class diagrams are usually generated or reverse-engineered; do not hand-draw every class of a large codebase.
- **Use** for: domain modelling in OO projects, showing a few related classes for a design decision, documenting a public API surface, showing inheritance/interface hierarchies.
- **Do not use** for: database schema (use ERD), workflows (activity/sequence diagram), runtime behaviour, deployment, or as a dump of every class in the codebase. Ambler: "if you only model one thing in Agile, model the domain" [S].
- Never mix requirements capture and design in one diagram (course material, search snippet [S]). A domain model should not contain operations (same source [S]).

### A2. Notation elements

**Class box**
- Three compartments, top to bottom [V, uml-diagrams/draw.io/Wikipedia]:
  1. Name (bold, centred, capitalised first letter; abstract classes in *italics*) [V Wikipedia for bold/centred; V Visual Paradigm for italic abstract].
  2. Attributes (left-aligned, lowercase first letter).
  3. Operations (left-aligned, lowercase first letter).
- Ambler [V]: never show a class with only two compartments; use an ellipsis for an incomplete list; label uncommon compartments.

**Visibility** (prefix to member name) [V draw.io, Wikipedia]
- `+` public
- `-` private
- `#` protected
- `~` package
- Note: UML 2 has no notation for "internal" beyond `~` in these sources. Language-specific visibility should use property strings (Ambler [V]).

**Derived** attribute: leading `/` (e.g. `/age`) [V Wikipedia, draw.io].

**Static (classifier scope)**: underlined name (attribute or operation) [V Wikipedia, draw.io]. Ambler: list static members before instance members [V].

**Abstract class**: class name in italics [V Visual Paradigm]. Abstract operations are conventionally italic too [GAP: not verified in a fetched source].

**Interface**: `<<interface>>` stereotype, or lollipop notation for "class realizes interface" (Ambler [V]). Interface is a contract; do not repeat its operations in realizing classes (Ambler [V]).

**Enumeration**: `<<enumeration>>` stereotype with literal list [GAP: not verified in fetched source; standard UML practice].

**Attribute syntax** [V Visual Paradigm, draw.io]
- `name : type` (draw.io shows `attributeName: type`)
- Full form per UML: `visibility name : type [multiplicity] = default` [GAP for the full form in a fetched source; the parts are standard UML 2 syntax].

**Operation syntax** [V draw.io, Visual Paradigm]
- `name(paramName : type) : returnType`
- Ambler [V]: name operations with a strong verb; name attributes with a domain-based noun; keep signatures consistent; for object parameters list only the type.

**Relationships** (line endings matter)

| Relationship | Notation [V unless noted] | Meaning |
|---|---|---|
| Association | Solid line; optional arrowhead for navigability | Classes know each other. Arrow on one end = unidirectional; both ends or no arrow = bidirectional. |
| Navigability | Open arrowhead at the navigable end; a small cross at an end that cannot be reached (Wikipedia) | Direction of reference. |
| Aggregation | Hollow (open) diamond on the **whole** side | See A2.2 - meaning disputed. |
| Composition | Filled (solid) diamond on the **whole** side | Part cannot exist without the whole; a part belongs to only one composite. |
| Generalization | Solid line, hollow triangle at the **parent** (superclass) end | "is-a". Arrow points child to parent (Visual Paradigm). |
| Realization | Dashed line, hollow triangle at the interface end | Class implements interface (draw.io). |
| Dependency | Dashed line, open arrowhead pointing to the supplier | Client uses supplier transiently; changes in supplier can affect client. |
| Association class | Class box attached by a dashed line to the middle of an association line | Attributes of the link itself. Ambler [V]: model on analysis diagrams; do not name the association when it has an association class; centre the dashed line. |
| N-ary association | Diamond connected to each participant | Three or more classes in one association. |

**Multiplicity** (written at line ends) [V Wikipedia, Visual Paradigm]
- `1` or `1..1` exactly one; `0..1` zero or one; `*` or `0..*` zero or more; `1..*` one or more; `m..n` range; `3..4`, `6` exact values.
- Ambler [V]: always indicate multiplicity; avoid `*` alone (prefer `0..*` or `1..*`); question minimums/maximums that look wrong.

**Role names**: label at the association end; required when two associations exist between the same two classes or on recursive associations (Ambler [V]).

**Association name**: centred on the line, concise, active voice, read left to right (Ambler [V]). Add a direction triangle when the name alone is ambiguous.

### A3. Aggregation vs composition: the disputed point

- Visual Paradigm [V]: aggregation = unfilled diamond, parts can exist independently; composition = filled diamond, parts live and die with the whole. Diamond on the whole end.
- Wikipedia [V]: aggregation "denotes a weaker, part-whole relationship"; composition: the container controls the parts' lifecycle; diamond on the containing class's end.
- Fowler, *UML Distilled* and blog "Aggregation and Composition" [V]: aggregation (hollow diamond) "has no semantics beyond that of a regular association. It is, as Jim Rumbaugh puts it, a modeling placebo." Advice: do not use it without explanation. Composition does carry meaning: an object can be a part in only one composition relationship.
- UML 2 spec via Wikipedia [V]: "UML 2 does not specify any semantic for the aggregation compared to the simple association."
- Ambler [V]: "Apply composition when the parts share the persistence lifecycle of the whole"; "Apply composition to aggregates of physical items"; "Don't worry about getting the diamonds exactly right."
- **Resolution for the skill**: the only rule all sources accept is that a **filled diamond** means strong ownership with shared lifecycle. For hollow diamond, say "part-of, weak; prefer plain association plus role names unless the project's notation guide defines it". Do not state that hollow diamond has a precise meaning.

### A4. Drawing rules and naming conventions

- Class names: **complete singular nouns**, common domain terminology (Ambler [V]). Example: `Order`, not `Orders`.
- Operation names: strong verbs. Attribute names: domain nouns (Ambler [V]).
- Names: UML class names are normally PascalCase in design models; attributes/operations camelCase (Wikipedia: "capitalized first letter" for class, lowercase for members [V]). For design diagrams, follow the target language's conventions (Ambler [V]).
- Do not model scaffolding code such as relationship-maintenance code (Ambler [V]).
- Do not model implied relationships or every single dependency (Ambler [V]).
- Draw relationships horizontally where possible; place subclasses below superclasses (Ambler [V]). Whole to the left of part (Ambler [V]).
- Inheritance sentence rule: "X is a kind of Y" must read correctly (Ambler [V]). Subclass should inherit everything from superclass (Ambler [V]); beware data-based inheritance (Ambler [V]).
- Do not redraw inherited associations unless something changes (Ambler [V]).
- Make associations bidirectional only when collaboration happens in both directions (Ambler [V]).

### A5. Derivation procedure (requirements or code to class diagram)

1. **Collect nouns** from user stories, use cases, glossary, and existing code (class, table, and DTO names). Candidate classes = nouns that have identity and state and matter to the business. Drop synonyms; pick the term the domain uses (Ambler: "use common terminology" [V]).
2. **Collect verbs** between nouns. Each verb phrase that links two candidates is a candidate association. Verbs that describe an action on one class become operations (strong verb names).
3. **Attributes**: adjectives and properties of nouns. Attribute types only on design models.
4. **Multiplicity**: for each association ask both questions. "How many A can one B have?" and "How many B can one A have?" Write min..max. Set minimum to `0` if the relationship is optional in the business rule. Question any `*` alone (Ambler [V]).
5. **Navigability**: draw an arrow only where one side actually needs to reach the other in code/use cases. Default to bidirectional only on analysis models, unidirectional on design models (rule synthesized from Ambler A4 [V]).
6. **Aggregation vs composition vs association**:
   - Composition: whole owns part; part cannot exist without whole; deleting whole deletes part (lifecycle shared, Ambler [V]).
   - Aggregation: part-of, parts can exist and be shared (Visual Paradigm [V]); given the disputed status, prefer association + role name unless the team's notation guide defines hollow diamond.
   - Otherwise plain association.
7. **Generalization**: only when the sentence "X is a kind of Y" reads true for every instance and the subclass inherits all superclass features (Ambler [V]). Do not use inheritance just to share code.
8. **Interfaces**: when several unrelated classes share a contract (Ambler [V]).
9. **Association classes**: when the link itself has data that belongs to neither class (e.g. Enrollment with `grade` between Student and Course) (Ambler [V] on notation).
10. **Review**: run the checklist in A6.

### A6. Class diagram common mistakes (fix in one line)

1. Diamond on the part end instead of the whole end -> move the diamond to the whole side.
2. Using inheritance for code reuse only -> use composition/delegation unless "is a kind of" holds (Ambler).
3. Missing multiplicity -> write `m..n` on every association end (Ambler: always indicate).
4. Using `*` alone -> use `0..*` or `1..*`.
5. Operations on a domain model -> remove; keep responsibilities.
6. Visibility and types on an analysis model -> remove; keep them on design models.
7. Two-compartment class box -> add an empty third compartment (Ambler: never show two compartments).
8. Repeating interface operations in every realizing class -> show only the interface; attach via realization.
9. Association name plus association class -> remove the name (Ambler).
10. Modelling every dependency or implied relationship -> keep only collaborations that matter to the design.
11. Relationship-maintenance code modelled as classes -> delete scaffolding.
12. Plural or vague names (`Orders`, `Data`, `Manager`) -> singular domain noun.
13. Bidirectional association where only one direction is used -> make unidirectional with arrow.
14. Mixing domain and DB schema in one diagram (e.g., FK attributes like `customerId` on a domain class) -> keep FK out of the domain model; FKs belong on the ERD.
15. Hollow diamond used for "contains" without explanation -> use composition or add a note (Fowler).

### A7. Quality checklist (yes/no)

- [ ] Is the diagram level stated (domain or design)?
- [ ] Are all class names singular nouns in the agreed terminology?
- [ ] Does every class have at least three compartments (name, attributes, operations)? (Or is it explicitly a domain class with name only?)
- [ ] Are visibility symbols present only on design diagrams?
- [ ] Does every association end have a multiplicity?
- [ ] Are there no bare `*` multiplicities?
- [ ] Are role names present where two associations link the same pair, and on recursive associations?
- [ ] Does each association name read in the stated direction?
- [ ] Is every generalization "X is a kind of Y" true for all instances, with subclass placed below parent?
- [ ] Are composition diamonds only on real whole-part lifecycle relations?
- [ ] Is each hollow diamond explained by a note or the team's notation guide?
- [ ] Is every interface realized by a dashed line with hollow triangle (or lollipop), with its operations not copied into implementers?
- [ ] Are static members underlined and listed before instance members?
- [ ] Are no FK attributes or join-table classes present (unless it is a design model that intentionally represents them)?
- [ ] Are no scaffolding or implied relationships present?

### A8. Worked example (class diagram, online shop, domain level)

Classes and relationships (text form):

```
Customer 1 ---- places ----- 0..* Order
Order 1 <>---- composition ---- 1..* OrderItem        (filled diamond on Order side)
OrderItem 0..* ---- refers to ---- 1 Product
Product 0..* ---- belongs to ---- 1..* Category          (or 0..1 if a product may be uncategorised)
Product <|-- DigitalProduct                              (generalization; hollow triangle at Product)
Product <|-- PhysicalProduct
```

- Domain-level boxes: name only (no visibility, no types). Example: `Order` with attribute `orderDate` is allowed only on design models; on domain models list responsibilities in a note instead.
- Design-level `Order`:
  - `- id : UUID`
  - `- orderDate : Date`
  - `- status : OrderStatus`
  - `+ addItem(product : Product, qty : int) : void`
  - `+ total() : Money`
  - `/ itemCount : int` (derived)
- Note that `Order` has `OrderItem` as composition, because items cannot exist without an order (shared lifecycle).

---

## PART B. ENTITY-RELATIONSHIP DIAGRAM (ERD)

### B1. Purpose and levels

| Level | Content | Keys | Data types | Audience | Source |
|---|---|---|---|---|---|
| Conceptual | Main entities and relationships, business names | No PK | No | Management, business | Red Gate [V] |
| Logical | Entities plus attributes, PK and FK, technology-independent | Yes | No | Architects, analysts | Red Gate [V] |
| Physical | Tables, columns, engine-specific types, indexes | Yes | Yes | DBAs, developers | Red Gate [V] |

- Lucid [V]: conceptual defines scope and major entities; logical adds operational/transactional entities and business rules; physical adds technical detail to implement.
- Red Gate [V] notes the conceptual vs logical boundary is fuzzy.
- SlideShare deck [S]: logical model has PK; conceptual has none.
- Use ERD for: database design, schema reviews, reverse-engineering existing DDL, planning migrations.
- Do not use ERD for: behaviour, process flow, class hierarchies with operations.

### B2. Chen notation

Source: Wikipedia ER model [V] and OpenDSA [V].

- **Entity**: rectangle (strong entity). Weak entity: double rectangle (IBM [V]).
- **Attribute**: ellipse attached to one entity or relationship.
  - Key attribute: underlined name (Wikipedia [V]).
  - Multivalued: double ellipse (IBM says multivalued ovals; exact symbol [GAP: not verified in fetched text]).
  - Derived: dashed ellipse (IBM [V]).
  - Composite: ellipse with sub-ellipses (IBM describes composite; symbol [GAP]).
- **Relationship**: diamond. Weak relationship (to owner): double diamond (IBM [V]). Relationships can have their own attributes (Wikipedia [V]).
- **Cardinality**: written as `1`, `N` (or `M`) on the line next to the entity. Chen originally used look-across cardinality (Wikipedia [V]).
- **Participation** (Wikipedia [V]):
  - Double line: total participation (every entity must take part).
  - Single line: partial participation.
  - Arrow (key constraint): at most one.
  - Thick line: exactly one.
- **Associative entity**: a diamond inside a rectangle, informs junction tables (IBM [V]).
- **Supertype/subtype**: not verified. [GAP]

### B3. Crow's foot (IE) notation

Sources: Wikipedia [V], draw.io [V], Lucid [V], Red Gate/Vertabelo search snippet [S].

- **Entity**: rectangle with attributes listed inside, PK marked (Lucid [V]).
- **Relationship**: a line between entities, no diamond (OpenDSA [V]). Can be labelled with the verb.
- **Cardinality symbols** (drawn at each line end; ring = zero, bar = one, fork = many) [V draw.io, Wikipedia]:
  - Inner symbol = minimum; outer symbol = maximum (Wikipedia [V]).
  - ring + bar = zero or one (optional, at most one)
  - bar + bar = exactly one (mandatory)
  - ring + fork = zero or many (optional)
  - bar + fork = one or many (mandatory)
- **Participation**: the ring marks optional. Barker (Oracle) uses solid lines for mandatory and dashed lines for optional (Lucid [V], IBM [V]). Caution: draw.io uses dashed lines only in examples and does not define identifying vs non-identifying [V].
- **Identifying vs non-identifying**: the rule (identifying = child PK includes parent PK, drawn with solid line; non-identifying = dashed line) is widely used but **not verified in any fetched source**. [GAP] Lucid says IDEF1X marks dependent entities with rounded corners; it defers the rules to IDEF1X [V]. Verify against the IDEF1X standard before the skill states it.
- Barker-Ellis (Oracle Designer) variant: same-side for minimum and look-across for maximum (Wikipedia [V]). Note this when comparing with Chen.
- Crow's foot is the common relational-DB form; Chen is common for conceptual design with non-technical stakeholders [S].
- Cardinality history: Crow's foot traces to Gordon Everest (1976), used at ICL by 1978, popularised by Barker (Wikipedia [V]). Chen: Peter Chen, 1976 [V].

### B4. Chen vs Crow's foot: side by side

| Aspect | Chen | Crow's foot |
|---|---|---|
| Relationship | Diamond between entity boxes | Plain line |
| Attributes | Ovals attached to entity | Listed inside entity box |
| Cardinality | Text `1`, `N`, `M` on line (look-across) | Symbols at line end (same-side for min/max in Barker) |
| Relationship attributes | Allowed | Not allowed; promote the relationship to an entity (Wikipedia [V]) |
| Use | Conceptual, teaching | Logical/physical, implementation |

### B5. Attributes, keys and naming

- Every entity needs a **primary key** (candidate key chosen). Lucid [V]. Mark PK (crow's foot) or underline (Chen).
- FK: points to another entity's PK (Lucid [V]). Show FK explicitly on logical/physical ERD; not on conceptual.
- Naming (search snippets [S], not authoritative): singular entity names; PK `{entity}_id`; FK mirrors referenced key name, e.g. `customer_id`; snake_case for columns. Follow one convention across the project; the choice matters less than consistency [S].
- Composite PK: [GAP] not verified.

### B6. Many-to-many

- Resolve with a **junction (bridge, associative) table** holding FKs to both sides; this turns the M:N into two 1:N relationships (Lucid [V]). Example: `order_item (order_id, product_id, qty, unit_price)`.
- Attributes of the relationship go into the junction table (IBM [V]: associative entity holds link attributes).
- Chen allows relationship attributes directly; crow's foot does not, so promote to entity (Wikipedia [V]).

### B7. Derivation procedure (requirements or DDL to ERD)

1. **Entities**: nouns with identity that the business needs to store. Name singular.
2. **Relationships**: verbs between entities. Name each relationship with a verb phrase.
3. **Cardinality**: for each pair, ask "how many X per Y?" and "how many Y per X?" Write min and max. Many-to-many -> junction entity.
4. **Participation**: minimum 0 vs 1 from business rule ("must every order have a customer?").
5. **Identifying**: weak entity (exists only through owner, identifying attributes include owner key). [GAP for exact rule in fetched sources; IBM [V] says weak entities depend on owner and are shown as double rectangles.]
6. **Attributes**: one value per attribute (1NF). Mark key, composite, derived, multivalued.
7. **Normalize to 3NF** (Wikipedia Database normalization [V]):
   - 1NF: each field holds a single value.
   - 2NF: every non-prime attribute depends on the full candidate key (no partial dependency on part of a composite key).
   - 3NF: every non-trivial functional dependency begins with a superkey or ends with a prime attribute; no transitive dependencies (non-key attributes depend only on the key).
   - BCNF: every non-trivial dependency begins with a superkey (no exception).
   - Check: a column that depends on another non-key column (e.g. `customer_city` in `order` when `customer_id` is present) is transitive; move it to `customer`.
8. **Derived data**: do not store totals or counts unless there is a documented reason; mark as derived (IBM [V] dashed ovals).
9. **Physical**: map to tables and columns; choose types and indexes per engine (Red Gate [V]).

### B8. ERD common mistakes (fix in one line)

1. Missing PK on an entity -> add a surrogate or natural PK.
2. Many-to-many drawn directly -> insert junction table with composite PK.
3. Cardinality with no participation (only max) -> add min (ring vs bar).
4. Attribute holding a list (`tags = "a,b,c"`) -> violates 1NF; use a table.
5. Transitive dependency (`zip -> city` in the customer row) -> move to its own table (3NF).
6. Storing derived totals without a rule -> mark derived or remove.
7. Relationship attributes in crow's foot -> promote relationship to junction entity.
8. Mixing conceptual and physical details (types on conceptual) -> keep types for physical only.
9. Inconsistent naming (`Customer`, `order_items`, `Prod`) -> one convention, singular, snake_case or Pascal per project.
10. FK shown but not linked to PK of referenced table -> draw the line from child FK to parent PK.
11. Copying class-diagram composition into ERD -> ERD has no diamonds; use identifying relationship or FK.
12. Using a class-diagram association with navigability as an ERD relationship -> ERD relationships are symmetric; direction only by FK.

### B9. ERD quality checklist

- [ ] Is the ERD level (conceptual, logical or physical) stated?
- [ ] Does every entity have a primary key (logical/physical)?
- [ ] Is every FK linked to the PK of the referenced table?
- [ ] Does every relationship show min and max cardinality?
- [ ] Are all M:N relationships resolved through a junction entity?
- [ ] Are all attributes atomic (1NF)?
- [ ] Are there no transitive dependencies (3NF)?
- [ ] Are derived attributes marked or documented?
- [ ] Are entity names singular and consistent?
- [ ] Are relationship labels verb phrases?
- [ ] Is the notation (Chen or crow's foot) stated on the diagram?
- [ ] On a physical ERD: are data types and nullable flags shown per column?

### B10. Worked example (online shop, logical/physical ERD)

Entities and columns (PK = primary key, FK = foreign key):

```
customer
  customer_id   PK  bigint
  email         unique, not null
  full_name     not null
  created_at    timestamp

category
  category_id   PK  int
  name          not null
  parent_id     FK -> category.category_id   (optional, self-reference)

product
  product_id    PK  bigint
  category_id   FK -> category.category_id   not null
  sku           unique, not null
  name          not null
  price         decimal(12,2) not null

orders
  order_id      PK  bigint
  customer_id   FK -> customer.customer_id   not null
  order_date    timestamp not null
  status        not null

order_item
  order_id      PK, FK -> orders.order_id    (identifying: part of composite PK)
  product_id    PK, FK -> product.product_id
  quantity      int not null
  unit_price    decimal(12,2) not null       (price at purchase time)
```

Cardinalities (crow's foot wording, min/max):
- customer 1 ---- places ---- 0..* orders      (customer: exactly one per order; a customer may have zero orders)
- orders 1 ---- contains ---- 1..* order_item   (order must have at least one item)
- product 1 ---- appears in ---- 0..* order_item
- category 0..1 ---- parent of ---- 0..* category (self-reference)
- category 1 ---- classifies ---- 0..* product

Junction: `order_item` resolves the orders <-> product M:N.
Note: `unit_price` on `order_item` is a snapshot, not a derived value from `product.price`; it is data not derivable in a stable way, so it is stored.

Conceptual ERD for the same domain: Customer, Order, Product, Category, with Customer-places-Order, Order-contains-Product (M:N, labelled), Category-classifies-Product. No keys, no attributes.

---

## PART C. Relationship between class diagram and ERD

- Class diagram = object model (behaviour + structure). ERD = data model (storage).
- Domain class model and ERD share nouns and relationships but differ:
  - Class models use associations and navigability; ERDs use symmetric relationships with FK direction.
  - Class models may have operations; ERDs have none.
  - Class models may use inheritance and interfaces; ERDs use supertype/subtype (notation varies, [GAP] not verified) or single-table/class-table strategies in the physical model.
  - Class models may have composition; ERDs use identifying relationships or FK with ON DELETE CASCADE.
  - Many-to-many: class model shows a plain multiplicity `*` on both ends; ERD requires a junction table.
- Ambler [V]: domain model is concept-focused; it should not include operations; design models are for implementation.
- Recommended workflow for the skill: derive the domain class diagram first; then derive the ERD by mapping associations to FKs or junction tables and by adding keys and types. Do not reverse-engineer the class diagram from the DB without noting that inheritance and composition were lost.

---

## Source conflicts to surface in the skill

1. **Aggregation (hollow diamond)**: Fowler says no semantics beyond association; Visual Paradigm and Wikipedia describe it as weaker part-whole. Skill should avoid asserting a precise meaning.
2. **Composition vs ERD identifying relationship**: both express ownership, but they are different notations. Do not transplant diamonds into ERDs.
3. **Chen vs crow's foot cardinality placement**: Chen uses look-across; Barker uses same-side for minimum. Stated explicitly by Wikipedia [V]. Always state which notation you use.

## Gaps still open (verify before the skill claims them)

- OMG UML 2.5.1 normative wording for multiplicity, aggregation, navigability (OMG returned 403).
- Identifying vs non-identifying relationship rules in crow's foot notation (IDEF1X primary source).
- Chen supertype/subtype notation.
- Abstract operation italic convention and enumeration stereotype (UML spec).
- dbdiagram.io DBML syntax for `Ref`, composite keys (dbdiagram docs not retrieved).
- Full text of Ambler's class-diagram guidelines (only the agilemodeling.com style list was fetched, which is good; the Ambler "domain model" page was not).

---

## Sources

Fetched and verified (V):
- Wikipedia, Class diagram - https://en.wikipedia.org/wiki/Class_diagram
- Wikipedia, Entity-relationship model - https://en.wikipedia.org/wiki/Entity%E2%80%93relationship_model
- Wikipedia, Database normalization - https://en.wikipedia.org/wiki/Database_normalization
- Martin Fowler, "Aggregation and Composition" (bliki) - https://martinfowler.com/bliki/AggregationAndComposition.html
- Scott Ambler, Agile Modeling, Class diagram style guidelines - https://agilemodeling.com/style/classdiagram.htm
- draw.io, UML class diagrams - https://www.drawio.com/blog/uml-class-diagrams.html
- draw.io, Crow's foot notation - https://www.drawio.com/blog/crows-foot-notation
- Visual Paradigm, What is a class diagram - https://www.visual-paradigm.com/guide/uml-unified-modeling-language/what-is-class-diagram/
- OpenDSA, ERD notations - https://opendsa-server.cs.vt.edu/ODSA/Books/Database/html/ERDNotations.html
- IBM, What is an entity relationship diagram - https://www.ibm.com/think/topics/entity-relationship-diagram
- Lucid, ER diagram tutorial - https://lucid.co/diagram/erd/tutorial
- Red Gate, Conceptual, logical and physical data models - https://www.red-gate.com/blog/conceptual-logical-physical-data-model/

Seen in search results only (S), not fully fetched:
- uml-diagrams.org class reference - https://uml-diagrams.org/class-reference.html (certificate error on fetch)
- OMG UML specification page - https://www.omg.org/spec/UML/2.5.1/About-UML (403 on fetch); spec home https://www.omg.org/spec/UML
- Fowler, UML Distilled (book), Class diagrams: advanced concepts, pp. 67 - https://martinfowler.com/umlsupp/uml-coverA.pdf (cover only)
- Ambler, Elements of UML 2.0 Style - https://cambridge.org/core/books/elements-of-uml-20-style/uml-class-diagrams/B2A7978ABA111D683E9CB9B3D6648801
- Red Gate, crow's foot notation - https://www.red-gate.com/blog/crow-s-foot-notation/ (redirect from Vertabelo, not fetched)
- Vertabelo, conceptual/logical/physical guide - https://vertabelo.com/tags/conceptual-data-model
- Lucid, ER diagram symbols and notation - https://lucid.co/diagram/erd/symbols-and-notation
- dbdiagram.io docs (not reached) - https://dbdiagram.io/docs
