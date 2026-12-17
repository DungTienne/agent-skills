# Mermaid vs PlantUML: Diagram-as-Code Syntax Reference

Research notes for a "draw diagrams correctly" Claude skill that emits diagram-as-code.

**Verification legend**

- **[verified]**: syntax confirmed against Context7 documentation output (mermaid-js / plantuml.com / C4-PlantUML) during this research.
- **[knowledge]**: standard syntax from prior knowledge that the Context7 query did not return verbatim. Confirm before relying on it in production skill output.

**Scope note.** Mermaid evolves quickly. Some diagram types (architecture, C4, swimlanes) are marked beta or experimental. Pin the Mermaid version when it matters.

---

## 0. Quick decision summary

| Need | Use |
|---|---|
| Use case diagram | PlantUML (Mermaid has none) |
| Activity diagram with swimlanes and fork/join | PlantUML (new activity syntax) |
| Flowchart / simple process flow in a Markdown doc | Mermaid |
| Sequence diagram | Either. Mermaid for docs on GitHub, PlantUML for richer control |
| Class diagram with full UML relations | PlantUML |
| ER diagram | Mermaid for crow's foot in docs. PlantUML for Chen or IE with more control |
| State diagram | Mermaid (`stateDiagram-v2`) or PlantUML. Both are solid |
| Component / deployment | PlantUML (native). Mermaid only approximates with flowchart or architecture beta |
| C4 | PlantUML with C4-PlantUML (stable). Mermaid C4 is experimental |
| DFD | Neither (approximate, see section 11) |

---

## 1. Use case diagram

### 1.1 Mermaid

**No native use case diagram.** Mermaid has no actor / use case / include / extend keywords. Approximate with a `flowchart`:

- Actors: rounded or stick-figure-like shapes, e.g. `actor` is not available in flowchart. Use `id([Actor])` (stadium) or `id(Actor)`.
- Use cases: ellipse-like shape `id((Use case))` (circle) or `id(["Use case"])` (stadium).
- System boundary: `subgraph`.
- Include / extend: dotted arrows with labels.

**Approximation example** (flowchart, 17 lines):

```mermaid
flowchart LR
    %% Actors
    customer(["Customer"])
    clerk(["Clerk"])

    subgraph checkout_system["Checkout System"]
        direction TB
        uc_checkout(["Checkout"])
        uc_pay(["Make payment"])
        uc_help(["Get help"])
    end

    customer --> uc_checkout
    clerk --- uc_checkout
    uc_checkout -. "include" .-> uc_pay
    uc_help -. "extend" .-> uc_checkout
```

Gotchas of the approximation:

- `include` and `extend` are not UML-typed. They are just labeled dotted arrows. Stereotypes like `<<include>>` are not enforced.
- No notion of generalization between actors.
- Recommend PlantUML when the reviewer expects real UML semantics.

### 1.2 PlantUML

- **Header:** `@startuml` ... `@enduml`
- **Actors:** `:Name:` (colon form) or `actor Name` [verified]. Alias with `as`: `actor "Food Critic" as fc` [verified]
- **Use cases:** `(Name)`, `usecase Name`, or `usecase "Long name" as UC1` [verified]
- **System boundary:** `rectangle Name { ... }` (or `package`) [verified]
- **Association:** `actor -- (usecase)` [verified via examples]
- **Include:** `(checkout) .> (payment) : include` [verified]
- **Extend:** `(help) .> (checkout) : extends` [verified]
- **Direction:** `left to right direction` [verified]

**Example** (copy-paste, 13 lines):

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle
actor Customer as cust
actor Clerk as clerk
rectangle Checkout {
  cust -- (Checkout)
  (Checkout) .> (Make payment) : include
  (Get help) .> (Checkout) : extends
  (Checkout) -- clerk
}
@enduml
```

**Gotchas**

- `packageStyle rectangle` is a legacy skinparam name. The docs example uses it [verified]. Using `rectangle` instead of `package` for the system boundary is the reliable choice.
- Parentheses `( )` denote use cases. Colons `: :` denote actors. Mixing them up renders the wrong shape silently.
- Use aliases (`as X`) when names have spaces, then reference the alias in relations.
- Generalization between actors uses `<|--` [knowledge].

---

## 2. Activity diagram

### 2.1 Mermaid (flowchart)

- **Header:** `flowchart TD` or `flowchart LR`. Older `graph` is still accepted [knowledge].
- **Start / end:** stadium `id([Start])` and `id([End])` [verified: stadium is the "Start or end" shape in the swimlanes doc].
- **Action:** `id[Text]` [verified]
- **Decision:** `id{Question?}` [verified]
- **Labelled edges:** `A -- yes --> B` or `A -->|yes| B` [knowledge; both forms are common]
- **Fork / join:** not native in flowchart. In `stateDiagram-v2`, `<<fork>>` and `<<join>>` are native [verified]. In flowchart, approximate with a thick bar node (see example).
- **Swimlanes:** Mermaid has a swimlanes page, but I did not verify its syntax. Stable approximation: `subgraph` per lane [knowledge].

**Example** (flowchart with decision, loop, and lane-like subgraphs, 18 lines):

```mermaid
flowchart TD
    start([Start]) --> validate[Validate order]
    validate --> valid{Valid?}
    valid -- no --> reject[Reject order]
    valid -- yes --> split@{ shape: rect, label: "Fork" }
    split --> pay[Charge card]
    split --> stock[Reserve stock]
    pay --> join_bar[/"Join"/]
    stock --> join_bar
    join_bar --> ship[Ship order]
    reject --> stop([End])
    ship --> stop
```

Note: the `split@{ shape: ... }` form is a newer Mermaid syntax (v11.3+) [knowledge]. It is less portable. For broad compatibility, use `split[Fork]` with a thick-line `===>` edge styling, or a trapezoid `[/ /]`.

**Simpler, more portable fork/join version:**

```mermaid
flowchart TD
    start([Start]) --> validate[Validate order]
    validate --> fork1[ ]:::bar
    fork1 --> pay[Charge card]
    fork1 --> stock[Reserve stock]
    pay --> join1[ ]:::bar
    stock --> join1
    join1 --> ship[Ship order]
    ship --> stop([End])
    classDef bar fill:#000,stroke:#000,height:4px
```

**Gotchas**

- Reserved word `end` (lowercase) breaks flowcharts. Capitalize it (`End`), or wrap it in quotes `["end"]` [verified: flowchart docs].
- Node text containing `(`, `)`, `[`, `]`, `{`, `}`, or `:` must be quoted: `id["Text (with parens)"]` [verified].
- `id[(Text)]` is a cylinder (database) shape [knowledge].
- No native swimlanes in stable flowchart. Lanes via `subgraph` do not enforce ordering.

### 2.2 PlantUML (new activity syntax)

PlantUML's current activity diagram is the **new syntax** (the page is titled `activity-diagram-beta` in the docs [verified]). The legacy `(*) -->` syntax is deprecated. Do not generate it.

- **Header:** `@startuml` ... `@enduml`
- **Start / stop:** `start` ... `stop` (or `end`) [verified]
- **Action:** `:text;` (colon ... semicolon) [verified]
- **If / else:** `if (cond?) then (yes) ... else (no) ... endif` [verified]. Also `if (x) is (v) then` and `if (x) equals (v) then` [verified].
- **Fork / join:** `fork` / `fork again` / `end fork` [verified]
- **While loop:** `while (cond?) is (yes)` ... `endwhile` [knowledge]
- **Swimlanes:** `|Lane name|` before an action, e.g. `|Customer| :Place order;` [verified]. Color: `|#AntiqueWhite|Lane|` [verified].
- **Notes:** `note right: text` [knowledge]
- **Repeat:** `repeat` ... `repeat while (cond?)` [knowledge]

**Example** (swimlanes, if/else, fork/join, 26 lines):

```plantuml
@startuml
|Customer|
start
:Place order;
|Shop|
:Validate order;
if (Valid?) then (yes)
  fork
    :Charge card;
  fork again
    :Reserve stock;
  end fork
  |Warehouse|
  :Pick and pack;
  |Shop|
  :Mark shipped;
else (no)
  :Reject order;
endif
|Customer|
:Receive confirmation;
stop
@enduml
```

**Gotchas**

- Each action ends with `;`. Forgetting it merges the next statement into the same action, or breaks the parse [knowledge].
- `end` is a valid terminator in the new syntax as well as `stop` [verified].
- Swimlane lines are declared with a leading `|`. Lane names with spaces are fine, but avoid `|` in names.
- The `if` label in parentheses is required for `then` labels to render.
- Legacy `(*)` syntax will be wrong in modern PlantUML. Do not emit it.

---

## 3. Sequence diagram

### 3.1 Mermaid

- **Header:** `sequenceDiagram` [verified]
- **Participants:** `participant A as Alice` [knowledge]. Actor symbol: `actor Alice` [verified].
- **Arrows:**
  - `->>` solid with arrowhead (sync call) [knowledge]
  - `-->>` dashed with arrowhead (return) [knowledge]
  - `-)` async (open arrowhead) [knowledge]
  - `-x` lost message [knowledge]
- **Activation:** shortcut `A->>+B: msg` and `B-->>-A: reply` [verified]. Explicit `activate B` / `deactivate B` [knowledge].
- **Blocks:** `alt cond` / `else` / `end`, `opt`, `loop`, `par` / `and` / `end`, `critical`, `break` [verified: alt, opt; others knowledge].
- **Notes:** `Note right of John: text`, `Note over A,B: text` [verified: right of; knowledge: over]
- **Autonumber:** `autonumber` line [knowledge]

**Example** (sequence with actor, activation, alt/else, notes, loop, 20 lines):

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant API as Order API
    participant DB as Database
    User->>+API: POST /orders
    API->>+DB: INSERT order
    DB-->>-API: id = 42
    alt stock available
        API-->>User: 201 Created (id 42)
    else out of stock
        API-->>User: 409 Conflict
    end
    loop every 5s
        API->>DB: poll status
    end
    Note right of DB: Writes are idempotent
    API-->>-User: done
```

**Gotchas**

- The word `end` inside a message or note breaks the diagram. Wrap it in parentheses or quotes: `(end)` [verified: sequence docs].
- Semicolons end statements. Escape them as `#59;` in messages [knowledge].
- Participant names with spaces need the `as` alias form [knowledge].
- `Note` keyword is case-sensitive in some versions. Use the form in the docs [verified].

### 3.2 PlantUML

- **Header:** `@startuml` ... `@enduml`
- **Participant types:** `participant`, `actor`, `boundary`, `control`, `entity`, `database`, `collections`, `queue` [verified]. Syntax: `<type> Label as Alias` [verified].
- **Arrows:** `->` (sync), `-->` (dashed return), `->>` (async style), `->x` (lost), `<->` (bi-directional), `-\` and `-/` (half arrows) [verified: full table in the docs].
- **Activation shortcuts:** `++` activate target, `--` deactivate source, `**` create, `!!` destroy [verified].
- **Explicit activation:** `activate B` / `deactivate B` [knowledge]
- **Blocks:** `alt cond` / `else` / `end`, `opt`, `loop`, `par` / `else` / `end`, `group`, `break`, `critical` [knowledge]
- **Notes:** `note left of A : text`, `note over A, B : text`, multi-line `note ... end note` [knowledge]
- **Autonumber:** `autonumber` [knowledge]

**Example** (sequence, 20 lines):

```plantuml
@startuml
autonumber
actor User
participant "Order API" as API
database Database as DB
User -> API ++ : POST /orders
API -> DB ++ : INSERT order
DB --> API -- : id = 42
alt stock available
  API --> User : 201 Created (id 42)
else out of stock
  API --> User : 409 Conflict
end
loop every 5s
  API -> DB : poll status
end
note right of DB : Writes are idempotent
API --> User -- : done
@enduml
```

**Gotchas**

- Shortcut `++` / `--` applies to the participant immediately after the arrow. Mismatched pairs leave lifelines activated forever [verified].
- Aliases must be unique. Duplicate alias silently merges participants [knowledge].
- `database`, `queue` and others change the shape, not the semantics [verified].

---

## 4. Class diagram

### 4.1 Mermaid

- **Header:** `classDiagram` [verified]
- **Visibility:** `+` public, `-` private, `#` protected, `~` package [verified: plantuml uses same chars; mermaid uses same chars in class body, knowledge].
- **Class body:**

  ```
  class Animal {
    +String name
    -int age
    +makeSound() void
  }
  ```
  [knowledge]

- **Generics:** tilde `~` notation: `List~int~`, nested `List~List~int~~`. Commas in generics are NOT supported [verified].
- **Relationships** [knowledge, cross-checked with mermaid class docs]:
  - Inheritance: `A <|-- B`
  - Composition: `A *-- B`
  - Aggregation: `A o-- B`
  - Association: `A --> B`
  - Dependency: `A ..> B`
  - Realization: `A ..|> I`
  - Dashed link: `A .. B`
- **Multiplicity:** placed in quotes before or after the arrow: `Customer "1" --> "*" Ticket` [verified]. Supported values: `1`, `0..1`, `1..*`, `*`, `n`, `0..n`, `1..n` [verified].
- **Labels:** `A --> B : label` [verified]
- **Interfaces and annotations:** `<<interface>>` and `<<abstract>>` inside a class block, or `class I { <<interface>> }` [knowledge]
- **Enums:** `class Color { <<enumeration>> RED GREEN }` [knowledge]
- **Namespaces:** `namespace Auth["Authentication Service"] { class UserService { +login() } }` (v11.15.0+) [verified]

**Example** (class diagram with relations and multiplicity, 22 lines):

```mermaid
classDiagram
    direction LR
    class Order {
        +String id
        -List~LineItem~ items
        +total() Money
    }
    class LineItem {
        +int quantity
        +Money unitPrice
    }
    class PaymentMethod {
        <<interface>>
        +charge(amount) bool
    }
    class CreditCard
    class Money
    Order "1" *-- "1..*" LineItem : contains
    Order o-- "0..1" PaymentMethod : paid by
    PaymentMethod <|.. CreditCard : implements
    LineItem ..> Money : uses
```

**Gotchas**

- Generics with commas (`Map<K, V>`) are not supported [verified].
- Two classes with the same name but different generic arguments are not supported [verified].
- Generic type parameters in a class definition are not part of the class name. Relationships must use the bare name [verified].
- Multiplicity placement matters: before the arrow means the other end [knowledge].

### 4.2 PlantUML

- **Header:** `@startuml` ... `@enduml`
- **Class declarations:** `class Name`, `abstract class`, `interface`, `enum`, `annotation` [verified]
- **Visibility:** `-` private, `#` protected, `~` package, `+` public [verified]. Icons appear by default.
- **Generics:** `class Foo<T>`. Also `Foo<? extends Element>` [verified]. Disable old style with `skinparam genericDisplay old` [verified].
- **Relations** [verified table]:
  - Extension: `<|--`
  - Implementation: `<|..`
  - Composition: `*--`
  - Aggregation: `o--`
  - Dependency: `-->` (or `..>` weaker)
  - Realization: `..|>` [verified in examples]
  - Dotted: replace `--` with `..`
- **Multiplicity:** `"1" -- "*"` between class names [knowledge]
- **Labels:** `A --> B : label` [knowledge]
- **Namespaces:** `namespace x.y { ... }` [knowledge]
- **Abstract:** `abstract class` renders in italics [verified]

**Example** (class diagram, 22 lines):

```plantuml
@startuml
interface PaymentMethod {
  +charge(amount: Money): bool
}
class CreditCard
class Order {
  +id: String
  -items: List<LineItem>
  +total(): Money
}
class LineItem {
  +quantity: int
  +unitPrice: Money
}
class Money
Order "1" *-- "1..*" LineItem : contains
Order o-- "0..1" PaymentMethod : paid by
PaymentMethod <|.. CreditCard : implements
LineItem ..> Money : uses
enum Status {
  NEW
  PAID
  SHIPPED
}
Order --> Status
@enduml
```

**Gotchas**

- Visibility characters must be the first non-space in a member line. A leading space is fine, but `+` after a type name is not recognized [knowledge].
- `Foo<? extends Element>` uses angle brackets. Mermaid uses tildes. Do not mix them [verified].
- Relation direction matters for arrowheads. Read `A <|-- B` as "B extends A" [verified].
- Use `skinparam classAttributeIconSize 0` to hide icons if needed [knowledge].

---

## 5. ER diagram

### 5.1 Mermaid (`erDiagram`)

- **Header:** `erDiagram` [verified]
- **Relationship syntax:** `ENTITY_A <left-card><line><right-card> ENTITY_B : label` [verified]
- **Cardinality tokens** [verified table]:

  | Token (left side) | Token (right side) | Meaning |
  |---|---|---|
  | `\|o` | `o\|` | Zero or one |
  | `\|\|` | `\|\|` | Exactly one |
  | `}o` | `o{` | Zero or more |
  | `}\|` | `\|{` | One or more |

  Written without backslashes in code: `||--o{` means "exactly one to zero or more".

- **Line style** [verified]:
  - `--` identifying (solid)
  - `..` non-identifying (dashed)
- **Attributes:** `type name KEY "comment"`. Keys: `PK`, `FK`, `UK`. Multiple keys: `PK, FK` [verified]. Comments are double-quoted and cannot contain `"` [verified].
- **Entity with attributes:**

  ```
  CAR {
      string registrationNumber PK
  }
  ```
  [verified]

- **Entity names:** letters, digits, underscore, hyphen. Hyphen is used in the doc example (`NAMED-DRIVER`) [verified].

**Example** (ER diagram, 22 lines):

```mermaid
erDiagram
    CUSTOMER ||--o{ ORDER : places
    ORDER ||--|{ ORDER_LINE : contains
    PRODUCT ||--o{ ORDER_LINE : "ordered in"
    CUSTOMER {
        int id PK
        string email UK "Login name"
        string country
    }
    ORDER {
        int id PK
        int customer_id FK
        date placed_at
    }
    ORDER_LINE {
        int order_id PK, FK
        int product_id PK, FK
        int quantity
    }
    PRODUCT {
        int id PK
        string sku UK
        decimal price
    }
```

**Gotchas**

- Identifying vs non-identifying: `--` vs `..`. Using `..` for a child that cannot exist alone is a modelling mistake, not a rendering error [verified].
- Cardinality reading: the token adjacent to an entity describes the number of that entity's counterpart. Read carefully [verified].
- Attribute comments cannot contain double quotes [verified].
- Markdown and unicode in attribute names are not supported [verified].
- Relationship labels with spaces must be quoted: `ORDER ||--o{ ITEM : "is in"` [verified in streaming example].

### 5.2 PlantUML: IE (crow's foot) and Chen

PlantUML has two ER notations.

**A. Information Engineering (IE), crow's foot.** Uses class diagrams with `entity` [verified]:

- Header: `@startuml` ... `@enduml`
- Entity: `entity "Name" as alias { ... }` [verified]
- Mandatory attribute: `*name : type` [verified]
- Separator: `--` between key and non-key attributes [verified]
- Stereotypes: `<<generated>>`, `<<FK>>` [verified]
- Relations: `}|..||` style. Use `}o`, `|o`, `||`, `}|` to match Mermaid [verified in IE example: `e01 }|..|| e02`]
- Layout: `skinparam linetype ortho` avoids angled crow's feet [verified]

**Example** (IE, 18 lines):

```plantuml
@startuml
skinparam linetype ortho
entity "Customer" as cust {
  *customer_id : number <<generated>>
  --
  *email : text
  country : text
}
entity "Order" as ord {
  *order_id : number <<generated>>
  --
  *customer_id : number <<FK>>
  placed_at : date
}
cust ||..o{ ord
@enduml
```

**B. Chen notation.** Uses `@startchen` ... `@endchen` [verified]:

- `entity "Name" as ALIAS { "attr" as Alias <<key>> }`
- Attribute stereotypes: `<<key>>`, `<<derived>>`, `<<multi>>`, `<<weak>>` [verified]
- Typed attributes: `Number : INTEGER <<key>>` [verified]
- Composite attributes: nested braces `Name { Fname Lname }` [verified]
- Relationship: `relationship "name" as ALIAS { ... }` [verified]
- Cardinality on link: `RENTED_TO -1- CUSTOMER`, `RENTED_TO -N- MOVIE` [verified]
- Identifying relationship: `<<identifying>>` [verified]
- Specialization: `=>= d {SUB1, SUB2}` [verified in complex example]

**Chen example** (14 lines):

```plantuml
@startchen
entity "Customer" as CUSTOMER {
  "customer number" as Number <<key>>
  "member bonus" as Bonus <<derived>>
}
entity "Movie" as MOVIE {
  "barcode" as Code <<key>>
}
relationship "was-rented-to" as RENTED_TO {
  "date rented" as Date
}
RENTED_TO -1- CUSTOMER
RENTED_TO -N- MOVIE
@endchen
```

Note: In the docs, underscores are escaped as `RENTED\_TO` in the Markdown source. In the actual PlantUML source, use plain `RENTED_TO`. Verify in a render.

**Gotchas**

- IE notation is a class-diagram extension. Anything valid in class diagrams is valid here [verified].
- Chen notation is a separate mode (`@startchen`). Do not mix it with `@startuml` syntax.
- Chen rendering quality with complex models is weaker. Prefer IE for most engineering ER diagrams.
- Mermaid has no Chen notation.

---

## 6. State diagram

### 6.1 Mermaid (`stateDiagram-v2`)

- **Header:** `stateDiagram-v2`. The older `stateDiagram` also exists [verified].
- **Start / end:** `[*] --> S1`, `S1 --> [*]` [verified]
- **Transitions with label:** `A --> B : event [guard] / action` (label after colon) [verified: `if n < 0` style]
- **Composite states:** `state First { [*] --> second; second --> [*] }` [verified]
- **Named composite:** `state "Label" as Alias` or `NamedComposite: Label` [verified]
- **Fork / join:** `state fork_state <<fork>>`, `state join_state <<join>>` [verified]
- **Choice:** `state if_state <<choice>>` [verified]
- **Notes:** `note right of State1` ... `end note`, or `note left of State2 : text` [verified]
- **Direction:** `direction LR` (global or inside composite) [verified]

**Example** (state diagram, 24 lines):

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Idle
    Idle --> Processing : submit
    state Processing {
        [*] --> Validating
        Validating --> Charging : valid
        Validating --> [*] : invalid
        Charging --> [*]
    }
    state check <<choice>>
    Processing --> check
    check --> Shipped : paid
    check --> Failed : declined
    Shipped --> [*]
    Failed --> Idle : retry
    note right of Processing
        Long running step.
    end note
```

**Gotchas**

- Composite state IDs must be unique across the whole diagram [knowledge].
- Choice / fork / join must be declared with `state name <<type>>` before use in the example style [verified].
- `end note` closes multi-line notes [verified].
- Using `stateDiagram` (v1) gives fewer features. Use `-v2`.

### 6.2 PlantUML

- **Header:** `@startuml` ... `@enduml`
- **Start / end:** `[*] --> State1`, `State1 --> [*]` [verified]
- **Transitions:** `A --> B : event / action` [verified]
- **Composite:** `state Name { ... }` [verified]
- **Alias:** `state "Long name" as Alias` [verified]
- **Fork / join:** `state f <<fork>>`, `state j <<join>>` [verified]
- **Choice:** `state c <<choice>>` [verified]
- **History:** `[H]` (shallow) and `[H*]` (deep) [verified]
- **Start/end stereotypes:** `<<start>>`, `<<end>>` [verified]
- **Notes:** `note right of Name : text` [verified]
- **Line breaks in labels:** `\n` [verified]

**Example** (state diagram with composite and history, 20 lines):

```plantuml
@startuml
[*] --> Idle
Idle --> Processing : submit
state Processing {
  [*] --> Validating
  Validating --> Charging : valid
  Validating --> [*] : invalid
  Charging --> [*]
}
state check <<choice>>
Processing --> check
check --> Shipped : paid
check --> Failed : declined
Failed --> Idle : retry
Shipped --> [*]
note right of Processing : Long running step.
@enduml
```

**Gotchas**

- `[H]` and `[H*]` are PlantUML-only. Mermaid has no history pseudo-state [verified].
- `[*]` inside a composite refers to that composite's initial/final pseudo-state. It is not global [verified].
- Labels with `\n` render line breaks. Mermaid labels with `<br/>` are the equivalent [knowledge].

---

## 7. Component diagram

### 7.1 Mermaid (approximation)

Mermaid has no UML component diagram. Options:

1. **`flowchart`** with `subgraph` for containers and labelled edges for interfaces [knowledge].
2. **`architecture-beta`** (beta): services, groups, edges with port sides [verified: docs list group, service, junction, edges with `:T|B|L|R` sides, arrows with `<` and `>`]. Use for cloud/infra-style diagrams, not UML components.

**Flowchart approximation example** (14 lines):

```mermaid
flowchart LR
    subgraph web["Web tier"]
        spa["SPA"]
    end
    subgraph core["Core"]
        api["Order API"]
        svc["Pricing service"]
    end
    db[("Orders DB")]
    spa -- "HTTPS / JSON" --> api
    api -- "in-process" --> svc
    api --> db
```

**Architecture-beta example** (beta syntax; verify version):

```mermaid
architecture-beta
    group cloud(cloud)[Cloud]
    service web(internet)[Web] in cloud
    service db(database)[Orders DB] in cloud
    web:R -- L:db
```

Edge syntax from the docs: `{serviceId}{{group}}?:{T|B|L|R} {<}?--{>}? {T|B|L|R}:{serviceId}{{group}}?` [verified].

**Gotchas**

- `architecture-beta` is beta. Syntax can change [verified: docs mark it beta, v11.1.0+].
- Mermaid does not draw UML interfaces (lollipop) or ports natively.

### 7.2 PlantUML (native)

- **Components:** `component Name`, or short form `[Name]` [verified]
- **Interfaces:** `interface Name` or `() Name` [knowledge for `()` form]
- **Links:** `[A] --> [B]`, `HTTP - [Comp]` (interface as a socket) [verified]
- **Grouping:** `package`, `node`, `cloud`, `database`, `folder`, `frame` [verified]

**Example** (component, 16 lines):

```plantuml
@startuml
package "Web tier" {
  [SPA] as spa
}
package "Core" {
  [Order API] as api
  [Pricing service] as svc
}
database "Orders DB" as db
interface "HTTPS" as https
spa -- https
https -- api
api --> svc : in-process
api --> db : SQL
@enduml
```

**Gotchas**

- Short form `[Name]` creates a component. Using `[Name]` inside `node` renders a box [verified].
- Interface socket `HTTP - [Comp]` vs `[Comp] - HTTP` controls placement [verified].
- Grouping keyword determines the visual container. `package` is generic, `node` is for deployment semantics [verified].

---

## 8. Deployment diagram

### 8.1 Mermaid (approximation)

No native deployment diagram. Use flowchart with `subgraph` for nodes/hosts and `architecture-beta` for cloud topology (beta). Mermaid `architecture-beta` is the closest to a deployment view.

**Flowchart example** (12 lines):

```mermaid
flowchart TB
    subgraph host1["Node: app-server-01"]
        api["Order API<br/>artifact: api.jar"]
    end
    subgraph host2["Node: db-server"]
        db[("PostgreSQL 16")]
    end
    cdn{{"CDN"}}
    client["Browser"] -- "HTTPS 443" --> cdn
    cdn --> api
    api -- "JDBC 5432" --> db
```

**Gotchas**

- `<br/>` inside labels is supported in flowchart [knowledge].
- No native deployment artifact or node stereotype. Use labels.

### 8.2 PlantUML (native)

- **Nodes:** `node "Name" { ... }` [verified]
- **Artifacts:** `artifact "api.jar"` [verified keyword in deployment element list]
- **Databases:** `database "PostgreSQL"` [verified]
- **Cloud:** `cloud "Name"` [verified]
- **Other keywords:** `actor`, `agent`, `card`, `file`, `folder`, `frame`, `hexagon`, `interface`, `queue`, `stack`, `storage`, `usecase` [verified list]
- **Links:** `-->` with label [verified]

**Example** (deployment, 18 lines):

```plantuml
@startuml
node "app-server-01" {
  artifact "api.jar" as jar
  [Order API] as api
}
node "db-server" {
  database "PostgreSQL 16" as pg
}
cloud "CDN" as cdn
actor "Browser" as br
br --> cdn : HTTPS 443
cdn --> api : HTTP
api --> pg : JDBC 5432
jar .. api : deployed as
@enduml
```

**Gotchas**

- `node` is the deployment keyword. Using `package` for hosts loses semantics [verified].
- Element keywords are listed in the docs and should match exactly. Typos silently fall back to a generic box [knowledge].

---

## 9. C4 model

### 9.1 Mermaid C4 (experimental)

- **Header:** `C4Context`, `C4Container`, `C4Component`, `C4Dynamic`, `C4Deployment` [verified: C4Context, C4Container]
- **Elements:** `Person`, `Person_Ext`, `System`, `System_Ext`, `SystemDb`, `SystemQueue`, `System_Boundary`, `Enterprise_Boundary`, `Boundary`, `Container`, `ContainerDb`, `ContainerQueue`, `Container_Ext`, `Container_Boundary` [verified]
- **Relations:** `Rel(from, to, label, ?techn, ?descr)`, `BiRel`, `RelIndex` [verified for `Rel`]
- **Styling:** `UpdateElementStyle`, `UpdateRelStyle`, `UpdateLayoutConfig` [verified]
- **Limitations (docs, verified):** sprites, tags, links, legend are not supported. C4 diagram is marked unfinished.

**Example** (container diagram, 15 lines):

```mermaid
C4Container
    title Container diagram for Order System
    Person(customer, "Customer", "Places orders")
    System_Ext(email, "Email Service", "Sends notifications")
    Container_Boundary(c1, "Order System") {
        Container(web, "Web App", "React", "Browser UI")
        Container(api, "Order API", "Java, Spring", "Order logic")
        ContainerDb(db, "Database", "PostgreSQL", "Orders")
    }
    Rel(customer, web, "Uses", "HTTPS")
    Rel(web, api, "Calls", "JSON/HTTPS")
    Rel(api, db, "Reads/writes", "JDBC")
    Rel(api, email, "Sends mail", "SMTP")
```

**Gotchas**

- Mermaid C4 is experimental. Rendering and layout are less controllable than C4-PlantUML [verified: docs flag it].
- Colours in the docs example are demonstration styling; the default palette is standard C4 [verified].
- Do not rely on tags, sprites, or legends.

### 9.2 PlantUML C4-PlantUML (stable)

- **Include:** `!include https://raw.githubusercontent.com/plantuml-stdlib/C4-PlantUML/master/C4_Container.puml` [verified]
- **Standard library include (no URL):** `!include <C4/C4_Container>` [verified]
- **Local file include:** `!include C4_Container.puml` requires `-DRELATIVE_INCLUDE="."` [verified]
- **Available modules:** `C4_Context`, `C4_Container`, `C4_Component`, `C4_Dynamic`, `C4_Deployment`, `C4_Sequence` (check the stdlib for exact names) [verified for Container; others knowledge]
- **Macros:** `Person`, `Person_Ext`, `System`, `System_Ext`, `SystemDb`, `Container`, `ContainerDb`, `Component`, `System_Boundary`, `Container_Boundary`, `Rel` [verified]
- **Rel signature:** `Rel(from, to, "label", "technology")` [verified]

**Example** (container diagram, 14 lines):

```plantuml
@startuml C4_Container_Sample
!include <C4/C4_Container>

Person(customer, "Customer", "Places orders")
System_Ext(email, "Email Service", "Sends notifications")
System_Boundary(sys, "Order System") {
  Container(web, "Web App", "React", "Browser UI")
  Container(api, "Order API", "Java, Spring", "Order logic")
  ContainerDb(db, "Database", "PostgreSQL", "Orders")
}
Rel(customer, web, "Uses", "HTTPS")
Rel(web, api, "Calls", "JSON/HTTPS")
Rel(api, db, "Reads/writes", "JDBC")
Rel(api, email, "Sends mail", "SMTP")
@enduml
```

**Gotchas**

- Remote `!include https://...` fetches from the network at render time. Offline rendering fails. Prefer `!include <C4/...>` stdlib form for reproducibility [verified: stdlib form exists].
- Mixing `C4_Context` and `C4_Container` macros in one diagram is not supported [knowledge].
- Using the wrong include file means macros are undefined and PlantUML errors out [knowledge].

---

## 10. Data flow diagram (DFD)

**Neither Mermaid nor PlantUML has a native DFD.** Approximate as follows.

### 10.1 Mermaid (flowchart)

- Process: rounded rectangle `id(Process)` or `id[Process]` [verified shape syntax]
- Data store: cylinder `id[(Store)]` [knowledge]
- External entity: stadium or `id([Entity])` [knowledge]
- Data flow: labelled arrow `A -- "data" --> B` [verified]

**Example** (DFD-style, 10 lines):

```mermaid
flowchart LR
    user(["Customer"]) -- "order request" --> p1(["1.0 Validate order"])
    p1 -- "valid order" --> p2(["2.0 Process payment"])
    p2 -- "payment record" --> store[("D1 Orders")]
    p2 -- "receipt" --> user
```

### 10.2 PlantUML

- Use `rectangle` for processes, `database` for stores, `actor` for external entities, and `-->` labelled arrows [knowledge].
- Or use `component` with `[Process]` syntax.

**Example** (10 lines):

```plantuml
@startuml
actor Customer
rectangle "1.0 Validate order" as p1
rectangle "2.0 Process payment" as p2
database "D1 Orders" as d1
Customer --> p1 : order request
p1 --> p2 : valid order
p2 --> d1 : payment record
p2 --> Customer : receipt
@enduml
```

**Gotchas**

- DFD numbering and level conventions are not enforced. Add them as labels.
- Data stores in DFD are open-ended rectangles in classical notation. Approximations use cylinders or databases.
- Gane-Sarson vs Yourdon symbols differ. Pick one and document it.

---

## 11. Rendering and validation

### 11.1 Mermaid

- **Mermaid CLI (`mmdc`)** [knowledge; the Context7 query for mmdc returned no CLI example]:
  - Install: `npm install -g @mermaid-js/mermaid-cli`
  - Render: `mmdc -i diagram.mmd -o diagram.svg` (also `.png`, `.pdf`)
  - Theme: `mmdc -i in.mmd -o out.svg -t dark`
  - Without install: `npx -p @mermaid-js/mermaid-cli mmdc -i in.mmd -o out.svg`
  - Note: `mmdc` uses Puppeteer and a headless Chromium. First run downloads it.
- **Mermaid Live Editor:** `https://mermaid.live`. Export SVG, PNG, or Markdown (verified in docs).
- **Config directives:** `%%{init: { 'theme': 'dark' } }%%` at the top of a diagram [verified].
- **Mermaid JS API:** `mermaid.initialize({...})` and per-diagram config [verified].
- **Diagram URLs:** The Live Editor encodes the diagram into the URL hash (base64 of JSON or pako-compressed). The exact encoding is [knowledge]. Prefer the Live Editor's own export instead of hand-building URLs.
- **GitHub native rendering:** fenced block with language `mermaid` in `.md`, issues, PRs, and wikis [knowledge].
- **VS Code:** extension "Markdown Preview Mermaid Support" [knowledge] or "Mermaid Preview".

### 11.2 PlantUML

- **Jar CLI** [verified from `--help-more` output in docs]:
  - Render: `java -jar plantuml.jar diagram.puml` (PNG by default)
  - SVG: `java -jar plantuml.jar --format svg diagram.puml` [verified]
  - Output dir: `java -jar plantuml.jar --format svg --output-dir out diagrams/` [verified]
  - Syntax check (CI): `java -jar plantuml.jar --check-syntax src/diagrams` [verified]
  - Stop on first error: `--stop-on-error` [verified]
  - Pipe: `cat diagram.puml | java -jar plantuml.jar --svg -pipe > out.svg` [verified]
  - Dark mode: `--dark-mode` [verified]
  - Extract source from PNG or SVG: `--extract-source` [verified]
  - Graphviz check: `--check-graphviz` [verified]
  - Decode / encode URL: `--decode-url`, `--encode-url` [verified]
  - Built-in HTTP server: `--http-server[:port]` (default 8080) [verified]
  - Keyword list: `--list-keywords` [verified]
- **`plantuml` CLI wrapper:** distribution-dependent. The jar is the reliable path [knowledge].
- **Server URL encoding** [verified, plantuml.com/text-encoding]:
  1. UTF-8 encode the source.
  2. Deflate (raw) compress.
  3. Re-encode with PlantUML's base64 variant. The alphabet is `0-9A-Za-z-_`, not `+/`.
  - URL form: `https://www.plantuml.com/plantuml/svg/<encoded>`. Use `png` or `svg` as the format segment [verified form; `svg`/`png` segment is verified in the docs' `plantuml/img/` example]. Newer docs also support a `~1` prefix for deflate. Confirm before relying on it [knowledge].
  - Hex alternative: prefix `~h` with hex-encoded source. Longer URLs [verified].
- **Online editor:** `https://www.plantuml.com/plantuml` (textarea and render) [verified in docs URL].
- **VS Code:** extension "PlantUML" (jebbs) [knowledge]. Needs Java. Graphviz is needed for some diagram types (component, deployment, class layout) [verified: `--check-graphviz`].
- **Dark mode / themes:** `--theme <name>`, `--dark-mode` [verified].

### 11.3 Shared tips

- Always validate by actually rendering. Silent misrenders are common.
- Keep Mermaid and PlantUML source in `.mmd` / `.puml` files alongside the Markdown that embeds them, and generate SVG in CI [knowledge].

---

## 12. Common syntax errors and gotchas

### 12.1 Mermaid

| Symptom | Cause | Fix |
|---|---|---|
| Whole flowchart breaks | Lowercase `end` as a node label | Capitalize (`End`) or quote `["end"]` [verified] |
| Sequence diagram breaks at "end" | `end` used as text | Wrap in `(end)` or `"end"` [verified] |
| Parse error on node label | Parentheses, brackets, or `:` in text | Quote the label: `id["Text (x)"]` [verified] |
| Nested shapes fail | Shape inside shape without quotes | Quote labels [verified: "Nodes inside Nodes" in breaker table] |
| Comment breaks renderer | `{ }` inside `%%` comment | Remove braces in comments [verified] |
| Class generics wrong | Using `<T>` instead of `~T~` | Use tildes [verified] |
| Class generic with comma fails | `Map~K,V~` | Not supported. Use a single type or wrap [verified] |
| Two classes same name, different generics | Not supported | Rename [verified] |
| Attribute comment fails | `"` inside comment | Remove double quote [verified] |
| Semicolon in sequence message | Statement terminator | Escape as `#59;` [knowledge] |
| `#` in label | Entity code prefix | Escape as `#35;` [verified] |
| Unicode or markdown in ER attribute | Not supported | Plain ASCII [verified] |
| Diagram blank on GitHub | Wrong fence or old version | Use ` ```mermaid ` and check GitHub's Mermaid version [knowledge] |
| Architecture diagram changed | Beta | Pin version [verified] |

### 12.2 PlantUML

| Symptom | Cause | Fix |
|---|---|---|
| Nothing renders | Missing `@startuml` / `@enduml` | Always wrap [knowledge] |
| Actor/usecase shape wrong | Using `:x:` vs `(x)` incorrectly | `:Name:` = actor, `(Name)` = use case [verified] |
| Activity action merges with next | Missing `;` | End every action with `;` [knowledge] |
| `(*) -->` diagram fails | Legacy syntax | Use new activity syntax [verified] |
| Generic brackets wrong | Using `~` | Use `<T>` [verified] |
| Duplicate alias merges participants | Reused `as` alias | Unique aliases [knowledge] |
| Remote `!include` fails | No internet or wrong URL | Use `!include <C4/...>` [verified] |
| `RELATIVE_INCLUDE` error | Local include without flag | Add `-DRELATIVE_INCLUDE="."` [verified] |
| Angled crow's feet | IE layout | `skinparam linetype ortho` [verified] |
| Lifelines never end | Unmatched `++` / `--` | Balance activation shortcuts [verified] |
| Silent misrender with unknown keyword | Typo in element keyword | Check `--list-keywords` [verified] |
| Graphviz missing | Component / deployment / class layout | Install Graphviz or set `--dot-path` [verified] |
| Long URL fails | Hex (`~h`) too long | Use deflate encoding [verified] |

---

## 13. Comparison table

| Diagram type | Better tool | Why |
|---|---|---|
| Use case | **PlantUML** | Native actors, use cases, include, extend. Mermaid has none. |
| Activity (simple flow) | Mermaid flowchart | Simpler, renders in GitHub |
| Activity (swimlanes, fork/join) | **PlantUML** | Native swimlanes and fork/join |
| Sequence | Tie. Mermaid for GitHub docs; PlantUML for `alt`/`par` control and history | Both solid |
| Class | **PlantUML** | Full UML relation set, generics, namespaces, enums |
| ER (crow's foot) | Mermaid for docs; PlantUML IE for richer formatting | Mermaid is simpler and renders in GitHub |
| ER (Chen) | **PlantUML** | Only option |
| State | Mermaid `stateDiagram-v2` | Good support, renders in GitHub. PlantUML for `[H]` history |
| Component | **PlantUML** | Native component, interface, package |
| Deployment | **PlantUML** | Native node, artifact, database |
| Architecture (cloud topology, beta) | Mermaid `architecture-beta` | Purpose-built, but beta |
| C4 | **PlantUML + C4-PlantUML** | Stable, full macro set |
| DFD | Mermaid flowchart or PlantUML (approximation) | Neither native |
| Gantt / timelines | Mermaid | Native gantt |

---

## 14. Recommended default tool

**Default: Mermaid for quick diagrams in Markdown and GitHub. PlantUML for UML-strict work.**

Rules for the skill:

1. **Markdown / GitHub / README / wiki:** use Mermaid. It renders natively and needs no tooling.
2. **Use case, component, deployment, class with full UML, Chen ER, C4, activity with swimlanes or fork/join:** use PlantUML.
3. **State and sequence:** either. Prefer Mermaid for docs, PlantUML when history states or complex `par` / activation are needed.
4. **DFD:** use Mermaid flowchart with the approximation in section 10. Tell the user it is an approximation.
5. **Always** emit source in a separate file (`.mmd` or `.puml`) when the diagram is for a repo, and state the render command.
6. **Always** render-check before claiming success. Use `mmdc` or `plantuml --check-syntax`.
7. **Pin versions** when Mermaid beta/experimental types are used.

---

## 15. Sources

### Context7 library IDs used

- `/websites/mermaid_js` (Mermaid, official docs, mermaid.js.org) [primary]
- `/mermaid-js/mermaid` (Mermaid, GitHub source, resolved but not queried)
- `/websites/mermaid_ai_open-source` (Mermaid, resolved but not queried)
- `/websites/plantuml` (PlantUML, plantuml.com) [primary]
- `/plantuml/plantuml` (PlantUML, resolved but not queried)
- `/plantuml-stdlib/c4-plantuml` (C4-PlantUML, primary for C4)

### Documentation URLs (as returned by Context7)

- Mermaid flowchart: https://mermaid.js.org/syntax/flowchart.html
- Mermaid sequence diagram: https://mermaid.js.org/syntax/sequenceDiagram.html
- Mermaid class diagram: https://mermaid.js.org/syntax/classDiagram.html
- Mermaid ER diagram: https://mermaid.js.org/syntax/entityRelationshipDiagram.html
- Mermaid state diagram: https://mermaid.js.org/syntax/stateDiagram.html
- Mermaid C4: https://mermaid.js.org/syntax/c4.html
- Mermaid architecture: https://mermaid.js.org/syntax/architecture.html
- Mermaid swimlanes (page exists; syntax not verified): https://mermaid.js.org/syntax/swimlanes.html
- Mermaid syntax reference (breakers table): https://mermaid.js.org/intro/syntax-reference.html
- Mermaid directives and config: https://mermaid.js.org/config/directives.html , https://mermaid.js.org/config/theming.html
- Mermaid live editor and getting started: https://mermaid.js.org/intro/getting-started.html
- Mermaid all examples: https://mermaid.js.org/syntax/all-examples.html
- PlantUML use case: https://plantuml.com/en-dark/use-case-diagram
- PlantUML activity (beta): https://plantuml.com/activity-diagram-beta
- PlantUML sequence: https://plantuml.com/en-dark/sequence-diagram
- PlantUML class: https://plantuml.com/class-diagram
- PlantUML IE: https://plantuml.com/en-dark/ie-diagram
- PlantUML Chen ER: https://plantuml.com/en-dark/er-diagram
- PlantUML state: https://plantuml.com/en-dark/state-diagram
- PlantUML component: https://plantuml.com/component-diagram
- PlantUML deployment: https://plantuml.com/deployment-diagram
- PlantUML command line: https://plantuml.com/command-line
- PlantUML text encoding: https://plantuml.com/en-dark/text-encoding
- C4-PlantUML README: https://github.com/plantuml-stdlib/c4-plantuml/blob/master/README.md

### Items not verified via Context7 (from prior knowledge; confirm before shipping)

- Mermaid sequence arrow variants (`-)`, `-x`, `-->>`) and `critical` / `break` / `par` blocks.
- Mermaid `mmdc` flags and install path.
- Mermaid `architecture-beta` keyword name in current release.
- Mermaid `split@{ shape: ... }` syntax (v11.3+).
- PlantUML `while`/`repeat` in new activity syntax and `note` in activity.
- PlantUML `namespace` in class diagrams.
- PlantUML `~1` deflate URL prefix.
- Mermaid DFD shape conventions (cylinder for stores, stadium for entities).
