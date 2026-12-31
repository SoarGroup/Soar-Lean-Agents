# World conventions for Soar programs, version 6

Generated 31 December 2026, 14:42 by `gen_spec.py` from `World-Conventions-v6.xlsx` (728 rows). Do not edit by hand: change the workbook and rebuild. Rows are ordered by level, then by topic in development order, then by ID.

## Levels

| Level | Rows | Meaning |
|---|---|---|
| [L0 Definitional](#l0-definitional) | 114 | Describes what Soar is or does: definitions, syntax and architectural mechanisms. A program cannot violate it. |
| [L1 Architectural](#l1-architectural) | 25 | Tells the programmer what to do or avoid, where the architecture makes a violation fail. |
| [L2 Universal practice](#l2-universal-practice) | 15 | Adopted in essentially every Soar program. |
| [L3 Guidance](#l3-guidance) | 116 | Guidance from the Soar manual and tutorial that the library material supports. |
| [L4 Default rules](#l4-default-rules) | 9 | Conventions set by the default rules of soar-base (loaded with the shared library). |
| [L5 Selection space (classic)](#l5-selection-space-classic) | 13 | Conventions of the classic selection space that selection-world keeps. |
| [L6 Program organization](#l6-program-organization) | 19 | Library conventions for naming, files, flags and constants. |
| [L7 World state](#l7-world-state) | 47 | The world representation every agent-world program shares: ^world, objects and relations. |
| [L8 Desireds](#l8-desireds) | 37 | How goals are represented as desireds, and the library's bookkeeping for them. |
| [L9 Operators](#l9-operators) | 28 | Task, composite and non-task operators. |
| [L10 Application and output](#l10-application-and-output) | 17 | Internal and external operator application, output commands and events. |
| [L11 Learning](#l11-learning) | 8 | Chunking conventions for agent-world programs. |
| [L12 Scene and attention](#l12-scene-and-attention) | 10 | Holds when attention (attend/remove) over the scene is in use. |
| [L13 Grounding](#l13-grounding) | 35 | Holds when grounding (object-world) is in use. |
| [L14 Selection space](#l14-selection-space) | 75 | Holds when the selection-world selection space is in use. |
| [L15 Substates, search and look-ahead](#l15-substates-search-and-look-ahead) | 29 | Substates and search control in general, and look-ahead with its cost when in use. |
| [L16 Iterative deepening](#l16-iterative-deepening) | 50 | Holds when the iterative-deepening strategy is in use. |
| [L17 MEA operator subgoaling](#l17-mea-operator-subgoaling) | 5 | Holds when means-ends (MEA) operator subgoaling is in use. |
| [L18 Time and future events](#l18-time-and-future-events) | 17 | Holds when time, future events or idle waiting are in use. |
| [L19 Goal completion and memory storage](#l19-goal-completion-and-memory-storage) | 9 | Holds when goal completion or semantic-memory storage is in use. |
| [L20 Thor-Soar](#l20-thor-soar) | 45 | Applies only to Thor-Soar (the Thor-specific sheet). |
| [L21 Strategy selection](#l21-strategy-selection) | 1 | How a task description determines which problem-solving strategies an agent uses (for example look-ahead, iterative deepening, means-ends analysis, reinforcement learning) and how their flags are set. Added 21 Nov 2026; to be populated, and some existing rows may move here; its place in the order may change. |
| [L22 Multi-agent](#l22-multi-agent) | 4 | Holds when an agent models other agents (the Multi-agent sheet). Added 9 Dec 2026. |

## L0 Definitional

Describes what Soar is or does: definitions, syntax and architectural mechanisms. A program cannot violate it.

### Rule syntax/naming

**L0-001** (Definition, library: architecture, status: Accepted, formerly SYN-002) — A production never contains a literal identifier (S1, O22). Every identifier is matched by a variable; conditions are linked by shared variables.

*Rationale:* Identifiers are created at runtime and cannot be known when the rule is written.

*If violated:* Rule can never match the intended object.

*Example:*

```
(<s> ^ontop <on>) (<on> ^top-block <b>)
```

*Source:* Manual §2.2, p.15; §2.3.1.1, p.17; §3.3.5.2, p.53; Tutorial Part 1, 1.2.6 Hello-World Rule: Soar Details; Tutorial Part 1, 1.3.2 Hello-World Operator: Soar Version

**L0-002** (Definition, library: architecture, status: Accepted, formerly SYN-003) — The first condition of every rule begins with the keyword state and matches a state. Every other condition and every action is linked to that state, directly or through other conditions.

*Rationale:* Matching is rooted in states; unlinked actions make the rule fail to load.

*If violated:* Warning and rule not stored in production memory.

*Example:*

```
sp {x (state <s> ^thing <t>) (<t> ^clear yes) --> ...}
```

*Source:* Manual §2.3.1, p.17-18; §3.3.5.1, p.52; Manual §3.3.1; Tutorial Part 1, 1.2.6 Hello-World Rule: Soar Details; Tutorial Part 2, 2.2.2 Soar Version; Tutorial Part 2, 2.5.1 Syntax Errors

**L0-003** (Definition, library: architecture, status: Accepted, formerly SYN-004) — A rule must have at least one positive condition that references a state; a rule whose conditions are all negated fails to load. The first condition as written must be that positive test of the state, for example (state &lt;s&gt; ...) (L0-002). After it, negated conditions may be written in any order: the reorderer places each one after the positive conditions that bind its variables.

*Rationale:* Matching starts from a positively matched state; negated conditions can only test the absence of structure relative to bound variables.

*If violated:* Rule fails to load ("no positive conditions that reference a goal state").

*Example:*

```
(state <s> ^superstate nil -^name)
```

*See:* related L0-002; L0-019

*Source:* Manual §3.3.5.6, p.57-58; Soar kernel: production_reorder.cpp (vars requiring bindings), output_errors.cpp reorder_failed_no_roots; Tutorial Part 1, 1.4.3 Initial State Creation: The initialize-water-jug Operator

**L0-004** (Definition, library: architecture, status: Accepted, formerly SYN-005) — A production consists of sp {name ["doc"] [:type] conditions --&gt; actions}; the name, conditions and actions are required, the documentation string and type optional.

*Rationale:* Defined syntax.

*If violated:* Parse error.

*Example:*

```
sp {task*propose*op (state <s> ...) --> (<s> ^operator <o> +)}
```

*Source:* Manual §3.3, p.49

**L0-005** (Definition, library: architecture, status: Accepted, formerly SYN-006) — A production name must contain no whitespace and must not have the form of an identifier (one letter followed by digits). Symbolic constants must not have that form either.

*Rationale:* Whitespace ends the name; letter-digit names are confusable with identifiers.

*If violated:* Parse error, or constants printed as |G37| and confused with identifiers.

*Source:* Manual §3.1.1, p.44; §3.3.1, p.50; Tutorial Part 1, 1.2.4 Loading and Running Hello-World

**L0-006** (Definition, library: architecture, status: Accepted, formerly SYN-007) — Everything after a # on a line is a comment, up to the end of that line. When commenting out conditions or actions, keep the parentheses balanced in the text that remains.

*Rationale:* A # comment ends at the end of its line, so a multi-line comment needs a # on each line.

*If violated:* Parse error.

*Example:* # (&lt;ontop&gt; ^top-block &lt;t&gt;)

*Source:* Manual §3.3.4, p.51

**L0-007** (Definition, library: architecture, status: Accepted, formerly SYN-008) — Variables are written &lt;name&gt; with at least one non-pipe character; predicates &lt;&gt;, &lt;=&gt;, &lt;, &lt;=, &gt;=, &gt; precede a single value, and LTI predicates @, !@, @+, @- test long-term identifier links.

*Rationale:* Defined syntax.

*If violated:* Parse error.

*Example:*

```
(<c> ^color <> rust)
```

*Source:* Manual §3.3.5.2-3.3.5.3, p.53-54

**L0-008** (Definition, library: architecture, status: Accepted, formerly SYN-009) — Disjunctive tests &lt;&lt; ... &gt;&gt; may contain only constants (no variables or predicates) and need spaces inside the brackets; disjunctions of whole conditions are not allowed, so write separate rules instead.

*Rationale:* Defined syntax.

*If violated:* Parse error.

*Example:*

```
(<t> ^color << red blue >>)
```

*Source:* Manual §3.3.5.4, p.55

**L0-009** (Definition, library: architecture, status: Accepted, formerly SYN-010) — A conjunctive test {...} must not equate two variables (e.g. { &lt;a&gt; &lt;b&gt; }); use one variable throughout instead.

*Rationale:* Illegal syntax.

*If violated:* Parse error.

*Source:* Manual §3.3.5.5, p.56

**L0-010** (Definition, library: architecture, status: Accepted, formerly SYN-011) — A negated condition -(...) matches when no WME satisfies it under the current bindings. A negated conjunction -{...} matches when no single set of bindings satisfies all of its conditions together.

*Rationale:* Defined semantics.

*If violated:* Misread negation scope, e.g. negating only the last condition instead of the group.

*Example:* -{(&lt;s&gt; ^ontop &lt;on&gt;) (&lt;on&gt; ^bottom-object.type table)}

*Source:* Manual §3.3.5.6-3.3.5.7, p.56-58

**L0-011** (Definition, library: architecture, status: Accepted, formerly SYN-012) — A negation in front of an attribute with multiple values negates their conjunction (it matches if any one is absent), not each value separately.

*Rationale:* Defined expansion to a negated conjunction.

*If violated:* Rule matches when only one of the values is absent.

*Example:*

```
(<p> -^child oprah uma)
```

*Source:* Manual §3.3.5.8, p.59

**L0-012** (Definition, library: architecture, status: Accepted, formerly SYN-013) — A WME is identified by its timetag; a rule instantiation fires only once per set of matched timetags, so removing and recreating an identical WME lets the rule fire again.

*Rationale:* Instantiations are determined by timetags, not triples.

*If violated:* Unexpected refiring after delete/re-create.

*Source:* Manual §3.1.3, p.45

**L0-013** (Definition, library: architecture, status: Accepted, formerly SYN-014) — Attributes that will be used in attribute-path notation must not begin with a digit (^foo.3.bar parses .3 as a float).

*Rationale:* Parser ambiguity with floating-point numbers.

*If violated:* Mis-parsed condition.

*Source:* Manual §3.3.5.11, p.65; §3.3.6.2, p.68

**L0-014** (Definition, library: architecture, status: Accepted, formerly SYN-015) — Structured-value notation (^attr (^a v ...)) may be used in conditions only, never in actions.

*Rationale:* Defined syntax.

*If violated:* Parse error.

*Example:* ^ontop (^top-block &lt;t&gt; ^bottom-block &lt;b&gt;)

*Source:* Manual §3.3.5.12, p.67; §3.3.6.5, p.70

**L0-015** (Definition, library: architecture, status: Accepted, formerly SYN-016) — A variable that appears only in a rule's actions is bound to a new, unique identifier, shared by all of its occurrences in that firing; use this to create new objects.

*Rationale:* Unbound RHS variables generate fresh identifiers.

*If violated:* Unintended creation of new objects through typos in variable names.

*Example:* --&gt; (&lt;s&gt; ^operator &lt;o&gt; +) (&lt;o&gt; ^name wait)

*Source:* Manual §3.3.6.1, p.67-68

**L0-016** (Definition, library: architecture, status: Accepted, formerly SYN-017) — Operator preferences on the RHS use the forms + ! ~ - &gt; &lt; = with an optional second value or number for binary forms; identifier and value are always variables, and predicates cannot be used on the RHS. = followed by a number creates a numeric-indifferent preference, (&lt;s&gt; ^operator &lt;o&gt; = 0.5); this is the form RL rules use, with a constant number (L0-100).

*Rationale:* Defined syntax; RHS creates, conditions restrict.

*If violated:* Parse error, or a predicate mistaken for a preference.

*Example:*

```
(<s> ^operator <o1> > <o2>)
(<s> ^operator <o> = 0.5)
```

*See:* related L0-100

*Source:* Manual §3.3.6.4, p.69

**L0-017** (Definition, library: architecture, status: Accepted, formerly SYN-018) — In RHS preference lists, &gt; &lt; = followed by a value are read as binary; use a comma (or ^, ) or another preference) after a unary &gt; &lt; = to keep it unary.

*Rationale:* Defined disambiguation rule.

*If violated:* A unary best/worst/indifferent silently read as binary.

*Example:*

```
(<s> ^operator <o1> <o2> >, <o3>)
```

*Source:* Manual §3.3.6.5, p.70

**L0-018** (Definition, library: architecture, status: Accepted, formerly SYN-019) — LTI names such as @6 may not appear in rule actions; use the LTI predicates (@, !@, @+, @-) in conditions to test LTI links.

*Rationale:* LTI labels are runtime artefacts.

*If violated:* Rule fails to load or is task-specific.

*Example:* { @ &lt;orig&gt; &lt;retrieved&gt; }

*Source:* Manual §6.2.1.2, p.145; §3.3.5.3, p.54

**L0-019** (Definition, library: architecture, status: Accepted, formerly SYN-020) — The order of conditions does not matter to Soar except that the first must test the state; Soar reorders conditions internally for matching efficiency.

*Rationale:* The Rete matcher reorders conditions.

*If violated:* Expecting printed rules to keep source condition order.

*Source:* Manual §2.3.1, p.17

**L0-020** (Definition, library: architecture, status: Accepted, formerly SYN-021) — Every variable used in an action must be bound in the conditions or be a new variable linked into working memory by another action in the same rule.

*Rationale:* Unlinked action variables create disconnected structure.

*If violated:* Syntax error (disconnected RHS action variable)

*Source:* Tutorial Part 2, 2.5.1 Syntax Errors

**L0-021** (Definition, library: architecture, status: Accepted, formerly SYN-051) — Actions may call right-hand-side functions, written (name args ...); a function's value can be the value of a created WME. They are: stopping and pausing (halt, interrupt, wait); text output (write, crlf, log); mathematics (+ - \* /, div, mod, abs, atan2, sqrt, sin, cos, min, max, the set- functions, int, float, ifeq); generating and manipulating symbols (capitalize-symbol, compute-heading, compute-range, concat, dc, deep-copy, @, link-stm-to-ltm, make-constant-symbol, rand-float, rand-int, round-off, round-off-heading, size, strlen, timestamp, trim); and interface calls (exec for registered user functions, cmd for Soar commands).

*Rationale:* These are the only computations a rule can perform; everything else is matching and WME creation.

*If violated:* Unknown function names fail to load; computation attempted in conditions (L1-003).

*Example:*

```
(<s> ^sum (+ <a> <b>))
(write (crlf) |Done|)
(halt)
```

*Source:* Soar manual (online, soargroup.github.io, 6 Oct 2026): 3.3.7.6 Right-hand side Functions

### State representation

**L0-022** (Definition, library: architecture, status: Accepted, formerly STA-001) — The top state has ^superstate nil and ^io with ^input-link and ^output-link; it is the only state with ^superstate nil.

*Rationale:* Architecture-created.

*See:* related L0-058 (overlap)

*Source:* Manual §3.1, §3.5

**L0-023** (Definition, library: architecture, status: Accepted, formerly STA-002) — Working memory is a set: no two WMEs share the same identifier-attribute-value triple, but one identifier and attribute may have several values (a multi-valued attribute).

*Rationale:* The architecture prevents duplicate triples.

*If violated:* Expecting duplicate WMEs to count separately.

*Example:*

```
(<s> ^thing <b1> ^thing <b2>)
```

*Source:* Manual §2.2, p.14-15; §3.1.2, p.45

**L0-024** (Definition, library: architecture, status: Accepted, formerly STA-003) — Every WME must be linked directly or indirectly to a state; when a WME is removed, all structure that thereby becomes unlinked is removed automatically and recursively.

*Rationale:* Working memory is a graph rooted in the states.

*If violated:* Structures vanish when their link to a state is removed.

*Source:* Manual §2.2, p.14-15; §3.1.5, p.46-47; Manual §3.3.6.3, p.69

### Operator WM representation

**L0-025** (Definition, library: architecture, status: Accepted, formerly OPR-001) — An operator is an identifier that is the value of ^operator on a state. Only the decision procedure creates the selected-operator WME (&lt;s&gt; ^operator &lt;o&gt;); a rule action written (&lt;s&gt; ^operator &lt;o&gt;) with no preference creates an acceptable preference.

*Rationale:* Only the decision procedure selects operators.

*If violated:* Rule cannot create (&lt;s&gt; ^operator &lt;o&gt;) directly

*Source:* Manual §2.4, §3.2; Tutorial Part 1, 1.3.2 Hello-World Operator: Soar Version

**L0-026** (Definition, library: architecture, status: Accepted, formerly OPR-002) — A state has at most one selected operator. It may have any number of proposed (acceptable) operators.

*Rationale:* The decision procedure selects a single value for each state's operator slot.

*If violated:* Rules confuse candidates with the selected operator.

*Source:* Manual §2.1.4, p.8; §2.4.1, p.19; Manual §2.4

**L0-027** (Definition, library: architecture, status: Accepted, formerly OPR-003) — Testing (&lt;s&gt; ^operator &lt;o&gt; +) matches a candidate operator, whereas (&lt;s&gt; ^operator &lt;o&gt;) matches only the selected operator; selection rules test the former and application rules the latter.

*Rationale:* Acceptable preferences and the selected-operator WME are distinct WMEs.

*If violated:* Comparison rules that fire only after selection, or application rules that fire on mere candidates.

*Source:* Manual §3.3.5.9, p.59-60

### Rule: state elaboration

**L0-028** (Definition, library: architecture, status: Accepted, formerly ELB-001) — A state elaboration tests state structure only (no selected operator, no acceptable preference) and adds structure to that state. Its WMEs are i-supported: they are removed when the rule no longer matches and no other instantiation (of the same or a different rule) supports them. A rule flagged :i-support is i-supported whatever its conditions test.

*Rationale:* Definition; elaborations compute entailments of the current state.

*If violated:* If it tests ^operator it is not an elaboration

*Source:* Manual §2.3, §3.3; Manual §2.1.1, p.6; §2.1.9, p.12; §2.3.3, p.18; Tutorial Part 1, 1.4.5 Water Jug State Elaboration; Tutorial Part 1, 1.4.4 Persistence of Working Memory Elements; Manual §2.7.4, p.31 (fn. 4)

### Rule: operator proposal

**L0-029** (Definition, library: architecture, status: Accepted, formerly PRO-001) — An operator proposal tests a state (not its selected operator) and creates an acceptable preference (^operator &lt;o&gt; +) for a new operator object, and may add attributes to that object. The preference and the attributes are i-supported: they are removed when the proposal no longer matches. That an operator has a ^name is a practice (L2-006), not part of the definition.

*Rationale:* Definition of proposal.

*Example:*

```
(state <s> ^name blocks)
--> (<s> ^operator <o> +)
(<o> ^name move-block)
```

*See:* related L2-006 (name is practice)

*Source:* Manual §2.4, §3.3; Manual §2.1.5, p.9; §2.3.3, p.18; Tutorial Part 1, 1.3.2 Hello-World Operator: Soar Version

### Rule: operator elaboration

**L0-030** (Definition, library: architecture, status: Accepted, formerly OEL-001) — An operator elaboration tests an operator (proposed or selected) and adds attributes to that operator object only. Its WMEs are i-supported, also when it tests the selected operator (L0-042).

*Rationale:* Definition; computes derived features of operators used by evaluation or application.

*Example:*

```
(state <s> ^operator <o> +)
(<o> ^name move ^to <t>)
(<t> ^clear yes)
--> (<o> ^target-clear yes)
```

*See:* related L1-011 (overlap); L0-042

*Source:* Manual §3.3; Tutorial Part 2, 2.3.2 Operator Application: Persistence; Tutorial Part 2, 2.8.5 Jump and Move Operator Selection

### Rule: operator evaluation/selection

**L0-031** (Definition, library: architecture, status: Accepted, formerly EVA-001) — An operator evaluation (selection) rule tests a state and the acceptable preferences of proposed operators, and creates only preferences (=, &gt;, &lt;, !, ~, -, numeric) for those operators. It creates no operator and no other structure. Its preferences are i-supported. Preferences are not created by rules that test the selected operator: such a rule's preferences are o-supported and persist.

*Rationale:* Definition of selection knowledge.

*Example:*

```
(state <s> ^operator <o1> + <o2> +)
(<o1> ^name pour)
--> (<s> ^operator <o1> > <o2>)
```

*See:* related L0-029; L0-042

*Source:* Manual §2.4, §3.3.6; Manual §2.1.6, p.9; §2.3.3, p.18; Tutorial Part 1, 1.4.11 Search Control; Tutorial Part 2, 2.6.3 Move Operator Selection; Manual §3.3.6.4, p.69

**L0-032** (Definition, library: architecture, status: Accepted, formerly EVA-002) — Of all preferences, only acceptable operator preferences appear in working memory, so they are the only preferences that conditions can test (written (&lt;s&gt; ^operator &lt;o&gt; +)).

*Rationale:* Preference memory is separate and not matchable except for acceptable operator preferences.

*If violated:* Conditions testing other preference types are invalid or never match.

*Example:*

```
(state <s> ^operator <o1> + <o2> +)
```

*Source:* Manual §2.2, p.16; §3.1.4, p.46; §3.3.5.9, p.59

**L0-033** (Definition, library: architecture, status: Accepted, formerly EVA-003) — An operator is selectable only if it has an acceptable (+) or require (!) preference.

*Rationale:* AcceptableCollect builds candidates from acceptable preferences; require short-circuits.

*If violated:* Preferences for an unproposed operator have no effect.

*Source:* Manual §2.4, p.19; §2.4.1, p.20

**L0-034** (Definition, library: architecture, status: Accepted, formerly EVA-004) — Preferences are not transitive: indifference or betterness between A-B and B-C implies nothing about A-C unless stated.

*Rationale:* Preference semantics evaluate only the preferences that exist.

*If violated:* Unexpected tie or conflict impasses.

*Source:* Manual §2.4.1, p.20

**L0-035** (Definition, library: architecture, status: Accepted, formerly EVA-005) — When every remaining candidate is indifferent to every other (unary =, numeric =, or pairwise binary =), the indifferent-selection policy chooses one. If any pair of candidates is not indifferent, a tie impasse results.

*Rationale:* IndifferentFilter is the last step of preference resolution.

*If violated:* Unintended tie impasses.

*Example:*

```
(<s> ^operator <o> =)
```

*Source:* Manual §2.4.1, p.20; §2.4.2, p.24

**L0-036** (Definition, library: architecture, status: Accepted, formerly EVA-006) — Numeric-indifferent preferences (= number) bias selection among indifferent candidates via the exploration policy; multiple numeric values for one operator are summed or averaged per numeric-indifferent-mode.

*Rationale:* Numeric values are combined before the exploration policy is applied.

*Example:*

```
(<s> ^operator <o> = 0.5)
```

*Source:* Manual §2.4.1, p.20-21

**L0-037** (Definition, library: architecture, status: Accepted, formerly EVA-007) — Two candidates that both have best (or both worst) preferences tie unless further preferences distinguish them.

*Rationale:* BestFilter leaves all best candidates in the set.

*If violated:* Tie impasse among best operators.

*Source:* Manual §2.4.1, p.20; §2.7.1, p.28

**L0-038** (Definition, library: architecture, status: Accepted, formerly EVA-008) — Preferences are resolved in this order: require, acceptable, prohibit, reject, better/worse, best, worst, indifferent.

*Rationale:* Fixed decision procedure; later filters see only survivors of earlier ones.

*Source:* Manual §2.4.2, p.21-24, Fig. 2.8

**L0-039** (Definition, library: architecture, status: Accepted, formerly EVA-009) — Preference memory is not a set: several instantiations may create identical preferences, which coexist.

*Rationale:* Each preference is tied to its creating instantiation.

*Source:* Manual §3.2, p.48

**L0-040** (Definition, library: architecture, status: Accepted, formerly EVA-010) — Only acceptable and reject preferences have meaning for non-operator attributes; all other preference types apply only to ^operator.

*Rationale:* Definition of preference semantics.

*If violated:* Preference ignored

*Source:* Consolidation review (gap); Manual §2.4

### Rule: operator application

**L0-041** (Definition, library: architecture, status: Accepted, formerly APP-001) — An operator application rule tests a state and that state's selected operator (^operator &lt;o&gt;, without +), normally by ^name, and changes that state or structure linked to it, but not the operator object (L0-042). Its changes are o-supported: they persist after the rule or the operator is removed.

*Rationale:* Definition of operator application.

*If violated:* Not an application rule (changes get i-support)

*Example:*

```
(state <s> ^operator <o>)
(<o> ^name move)
--> (<s> ^done yes)
```

*See:* related L0-042 (overlap)

*Source:* Manual §2.3, §3.3.x (o-support); Manual §2.1.8, p.11; §2.3.3, p.18-19; Tutorial Part 1, 1.3.2 Hello-World Operator: Soar Version; Tutorial Part 1, 1.4.4 Persistence of Working Memory Elements; Tutorial Part 2, 2.3.2 Operator Application: Persistence

**L0-042** (Definition, library: architecture, status: Accepted, formerly APP-002) — A rule's actions are o-supported if and only if its RHS proposes no operator, its LHS tests the selected operator of the most recent (deepest) state the rule matches, and no action adds to that operator object; otherwise they are i-supported. A rule that tests the selected operator and adds to the operator object is an operator elaboration (L0-030): all of its actions are i-supported, including any that change the state. A :o-support or :i-support flag on the rule overrides this test. Persistent changes to a state are therefore made only by operator application rules or by rules that carry the flag.

*Rationale:* Since 9.6 the single support mode is computed per instantiation from rule structure. In Soar 9.6, o-support comes only from testing the selected operator unless the rule carries :o-support; other rules' results retract.

*If violated:* Intended persistent changes silently get i-support, or vice versa; structure disappears unexpectedly.

*Example:*

```
(state <s> ^operator <o>) --> (<s> ^count 2)
```

*See:* related L0-041 (overlap); L0-043 (overlap); L0-046 (overlap); L10-008 (overlap); L12-003 (overlap); L12-004 (overlap); L0-030; L1-011

*Source:* Manual §2.7.6, p.32-33; Manual §3.3.x (o-support)

**L0-043** (Definition, library: architecture, status: Accepted, formerly APP-003) — All actions of one rule instantiation receive the same support; a rule cannot give o-support to some actions and i-support to others.

*Rationale:* Support is assigned per instantiation, not per action.

*See:* related L0-042 (overlap)

*Source:* Manual §2.7.6, p.33

**L0-044** (Definition, library: architecture, status: Accepted, formerly APP-004) — O-supported WMEs remain until removed explicitly by a reject action in an operator application rule, or until they become unlinked or their state is removed.

*Rationale:* Persistence means the architecture never retracts them on its own.

*If violated:* Stale persistent structures accumulate unless explicitly removed.

*Example:*

```
(<s> ^ontop <old> -)
```

*Source:* Manual §2.2, p.15; §2.3.3, p.19

**L0-045** (Definition, library: architecture, status: Accepted, formerly APP-005) — When the preferences that selected the current operator change so that it would no longer be chosen (for example its proposal retracts), the selected-operator WME is removed at once and the application phase ends. The next operator is chosen at the next decision.

*Rationale:* Selection is continuously monitored against current preferences.

*If violated:* Application rules that expect to keep firing after the operator's proposal is falsified.

*Source:* Manual §2.5, p.25

**L0-046** (Definition, library: architecture, status: Accepted, formerly APP-006) — A decision cycle runs five phases in order: input, proposal, decision, application, output. Within a phase, rules fire in waves; all instantiations in one wave fire in parallel. The proposal phase fires only i-supported instantiations and retractions, wave after wave, until quiescence; o-supported matches wait for the application phase. The application phase alternates two kinds of wave and never mixes them: i-waves (i-supported instantiations plus all retractions) repeat until minor quiescence (none of these left), then one o-wave fires the o-supported instantiations (operator application rules); this repeats until neither kind is ready. With substates, each wave is at the highest goal with activity. Monitor rules (rules that test the selected operator and whose actions are only RHS functions such as write, with no WME actions) are classed with i-supported rules, so they fire in i-waves, in the first wave after the operator is selected and before any application rule, not in waves of their own.

*Rationale:* Fixed architectural cycle.

*See:* related L0-042 (overlap)

*Source:* Manual §2.5, p.24-25; Fig. 2.10, p.27; Soar kernel: rete.cpp p_node_left_addition (IE_PRODS/PE_PRODS classification), consistency.cpp active_production_type_at_goal and minor_quiescence_at_goal, run_soar.cpp apply loop

### Rule: monitoring/output

**L0-047** (Definition, library: architecture, status: Accepted, formerly MON-001) — A monitoring rule tests the state, the selected operator, or both, and has only printing actions (write, crlf, log). It changes no working memory.

*Rationale:* Monitoring must not affect behaviour.

*If violated:* Hidden behavioural effects

*Example:*

```
sp {blocks-world*monitor*move-block ... --> (write ...)}
```

*Source:* Tutorial Part 1; Manual §3.3.5.11, p.62

### Rule: impasse/substate handling

**L0-048** (Definition, library: architecture, status: Accepted, formerly IMP-001) — A substate rule that tests the superstate's selected operator but writes only to the substate gets i-support, because the operator tested is not on the deepest matched state.

*Rationale:* O-support requires testing the operator of the lowest state matched.

*If violated:* Expecting persistent substate WMEs from rules that elaborate from the superoperator.

*Example:*

```
(state <s> ^superstate <ss>) (<ss> ^operator <o>)
--> (<s> ^name <n>)
```

*See:* related L0-061 (overlap)

*Source:* Manual §2.7.6, p.33

**L0-049** (Definition, library: architecture, status: Accepted, formerly IMP-002) — A tie impasse arises when acceptable candidates are not distinguished by preferences; it is resolved by preferences that pick one (better, best, require), eliminate others (worse, worst, reject, prohibit), or make all indifferent. It can also be resolved when the substate creates an acceptable preference for a new candidate together with other preferences that make the new candidate the choice (for example best, or better than each tied candidate).

*Rationale:* Defined by the preference scheme.

*Source:* Manual §2.7.1, p.28; §2.7.7, p.34

**L0-050** (Definition, library: architecture, status: Accepted, formerly IMP-003) — A conflict impasse arises from contradictory better/worse preferences (A&gt;B and B&gt;A). Among the existing candidates it can be resolved only by require, reject or prohibit preferences. It can also be resolved when the substate creates an acceptable preference for a new candidate together with other preferences that make the new candidate the choice (for example better than each conflicting candidate).

*Rationale:* Additional better/worse preferences cannot undo a cycle.

*If violated:* Trying to resolve a conflict with more better/worse preferences among the existing candidates.

*Source:* Manual §2.7.1, p.28; §2.7.7, p.34

**L0-051** (Definition, library: architecture, status: Accepted, formerly IMP-004) — A state no-change impasse arises when a state has no selectable operator: none is proposed, or every proposed operator is rejected or prohibited. It is resolved when a rule creates an acceptable or require preference for an operator that is not rejected or prohibited, or when a reject or prohibit preference on a proposed operator retracts.

*Rationale:* Defined by the decision procedure.

*Source:* Manual §2.7.1, p.28; §2.7.7, p.35

**L0-052** (Definition, library: architecture, status: Accepted, formerly IMP-005) — An operator no-change impasse arises when the selected operator stays selected across a decision: no rule changed the state so that its proposal retracts, and no other operator displaced it. It is resolved by applying the operator, by changing the state so that the proposal retracts, or by preferences that select another operator.

*Rationale:* Defined by the decision procedure; substate processing is how complex operators are implemented.

*Source:* Manual §2.7.1, p.28; §2.7.7, p.35

**L0-053** (Definition, library: architecture, status: Accepted, formerly IMP-006) — Rules can match at every level of the goal stack, but they fire one level at a time: within each phase, each wave fires at the oldest (highest) state with activity before any newer state, so higher-level changes may remove lower states before their rules fire.

*Rationale:* Ensures lower-level activity is consistent with higher levels.

*If violated:* Substate rules that assume they fire before superstate changes.

*See:* related L0-046

*Source:* Manual §2.7.2, p.29; §2.7.8, p.36

**L0-054** (Definition, library: architecture, status: Accepted, formerly IMP-007) — If a superstate WME that was tested (directly or via local i-supported WMEs) in creating a local o-supported substate WME changes, the substate is regenerated (removed and recreated) by the goal dependency set.

*Rationale:* GDS keeps persistent substate structures consistent with their context.

*If violated:* Unexpected substate removal and restarts.

*See:* related L0-055 (overlap)

*Source:* Manual §2.7.7, p.35-36; §2.7.9.2, p.38-40

**L0-055** (Definition, library: architecture, status: Accepted, formerly IMP-008) — Only local o-supported WMEs add to the goal dependency set; local i-supported WMEs and o-supported results do not.

*Rationale:* GDS tracks only dependencies of persistent local structures.

*See:* related L0-054 (overlap)

*Source:* Manual §2.7.7, p.36; §2.7.9.2, p.39-40

**L0-056** (Definition, library: architecture, status: Accepted, formerly IMP-022) — An impasse can be eliminated without being resolved: its substate is removed when a higher-level impasse is resolved, eliminated or regenerated, or when input changes working memory so that an operator can be selected. A regenerated substate (L0-054) is likewise removed and recreated. Elimination and regeneration produce no results, so nothing is learned from them; only results created before the substate was removed are learned from (L0-085).

*Rationale:* Substate processing becomes irrelevant when the situation above it changes.

*If violated:* Expecting results or learning from substate work that was abandoned.

*Source:* Soar manual (online, soargroup.github.io, 6 Oct 2026): 2.7.7 Removal of Substates: Impasse Resolution (Eliminating Impasses; Regenerating Impasses)

### Substate representation

**L0-057** (Definition, library: architecture, status: Accepted, formerly SUB-001) — Only one impasse can exist at a given level; when a tie or conflict coexists with a constraint failure, only the constraint-failure impasse is created.

*Rationale:* Architectural precedence.

*Source:* Manual §2.7.1, p.28

**L0-058** (Definition, library: architecture, status: Accepted, formerly SUB-002) — Each state has exactly one superstate (the top state has ^superstate nil) and at most one substate, forming a goal stack.

*Rationale:* Impasses create substates one level at a time.

*Example:*

```
(state <s> ^superstate nil)  # top state
```

*See:* related L0-022 (overlap)

*Source:* Manual §2.7.2, p.29

**L0-059** (Definition, library: architecture, status: Accepted, formerly SUB-003) — When a substate is removed, all WMEs and preferences in it are removed. Results are not removed with it: they are WMEs of a superstate and persist according to their own support.

*Rationale:* They are no longer linked to the goal stack.

*If violated:* Relying on substate structures after the impasse resolves.

*Source:* Manual §2.7.7, p.36

**L0-060** (Definition, library: architecture, status: Accepted, formerly SUB-004) — Only an impasse creates a substate. Each substate has ^type state, ^superstate, ^impasse (tie, conflict, constraint-failure, no-change), ^choices (multiple, constraint-failure, none), ^attribute (operator or state) and ^quiescence t. Tie, conflict and constraint-failure substates also have ^item and ^item-count; tie substates also have ^non-numeric and ^non-numeric-count. Every state has ^reward-link, ^smem and ^epmem. The kind of impasse is identified by ^impasse together with ^attribute (operator no-change: ^impasse no-change ^attribute operator; state no-change: ^impasse no-change ^attribute state).

*Rationale:* Created by the architecture to describe the impasse.

*If violated:* Rules testing non-existent impasse attributes.

*Example:*

```
(state <s> ^impasse tie ^attribute operator ^item <o>)
```

*Source:* Manual §3.4.1, p.84-86; Manual §2.7, §3.4; Tutorial Part 3, 4.9 Wait Operator; Tutorial Part 5, 1. The Water Jug Problem

### Rule: results

**L0-061** (Definition, library: architecture, status: Accepted, formerly RES-001) — A result's lasting support is set by its justification, not by how the substate rule created it: the result is o-supported if the justification tests the superstate and the superstate's selected operator (for example through the substate's ^name), and i-supported otherwise.

*Rationale:* The rule is an operator application in the substate whose actions are linked to the superstate.

*Example:*

```
(state <s> ^superstate <ss> ^operator <o>)
--> (<ss> ^sub-operator-name <n>)
```

*See:* related L0-048 (overlap); L0-063 (overlap)

*Source:* Manual §2.7.6, p.33

**L0-062** (Definition, library: architecture, status: Accepted, formerly RES-002) — A result is a WME or preference created in a substate that is linked, directly or indirectly, to a superstate (rules reach the superstate through ^superstate); a WME counts as created in the most recent (lowest) state that its rule tested.

*Rationale:* Results survive substate removal because they remain linked to a superstate.

*If violated:* Intended results lost when substate is removed, or unintended results leaking upward.

*Example:*

```
(state <s> ^superstate <ss>) ... --> (<ss> ^answer <a>)
```

*Source:* Manual §2.7.3, p.29; Tutorial Part 3, 3.2 Impasses and State Creation; Tutorial Part 3, 5.2 Remove-sound Operator

**L0-063** (Definition, library: architecture, status: Accepted, formerly RES-003) — A justification's conditions are the superstate WMEs tested, through the chain of substate firings, in producing the result; an i-supported result retracts when those conditions no longer match and no other support exists.

*Rationale:* Justifications are the instantiated summaries of substate reasoning.

*If violated:* i-supported results disappearing unexpectedly when tested superstate structure changes.

*See:* related L0-061 (overlap)

*Source:* Manual §2.7.4, p.31-32

**L0-064** (Definition, library: architecture, status: Accepted, formerly RES-004) — If substate reasoning tests no superstate knowledge, no chunk or justification is built, and the results lose all support and are removed when the substate is removed.

*Rationale:* No rule exists in the superstate to support the results.

*If violated:* Results disappear after the substate goes away.

*Example:*

```
sp {sub*mark-superstate
   (state <s> ^superstate <ss>)
-->
   (<ss> ^done true)}
(^superstate is a substate WME, so no superstate WME is tested)
```

*Source:* Manual §4.6.17, p.118

**L0-065** (Definition, library: architecture, status: Accepted, formerly RES-005) — A justification is built for a result whenever no chunk is learned for it: when learning is off, and also when learning is on but a chunk is not learned (for example, the reasoning tested ^quiescence t). Justifications contain only literal values and no value constraints, and are removed as soon as their conditions stop matching; they exist to determine result support.

*Rationale:* They are a limited form of chunking used for support calculation.

*Source:* Manual §4.6.1, p.108

### Semantic memory

**L0-066** (Definition, library: architecture, status: Accepted, formerly SMM-001) — Every state receives architecture-created ^smem structures (&lt;s&gt; ^smem &lt;m&gt;) (&lt;m&gt; ^command &lt;c&gt; ^result &lt;r&gt;); semantic memory commands are written under ^smem.command of a state and results appear under that state's ^smem.result.

*Rationale:* Created by the architecture for each new state.

*If violated:* Commands placed elsewhere are ignored.

*Example:*

```
(state <s> ^smem.command <cmd>) --> (<cmd> ^query <q>)
```

*See:* related L0-076 (overlap)

*Source:* Manual §6.1, p.143

**L0-067** (Definition, library: architecture, status: Accepted, formerly SMM-002) — Store a WM object in semantic memory with (&lt;cmd&gt; ^store &lt;id&gt;); only the object's direct attributes are stored, so deeper substructure needs further store commands, and success is reported as ^result.success &lt;id&gt;.

*Rationale:* Agent storage is not recursive.

*If violated:* Only the top level of a structure saved.

*Example:*

```
(<s> ^smem.command.store <id>)
```

*Source:* Manual §6.3.1, p.145-146; Tutorial Part 7, 3. Agent Storage and Modification

**L0-068** (Definition, library: architecture, status: Accepted, formerly SMM-003) — Storing an identifier already linked to an LTI overwrites that LTI's attributes with the current ones; use ^store-new to always create a new LTI.

*Rationale:* Defined store semantics.

*If violated:* Loss of previously stored augmentations.

*Example:*

```
(<cmd> ^store-new <id>)
```

*Source:* Manual §6.3.1-6.3.2, p.146

**L0-069** (Definition, library: architecture, status: Accepted, formerly SMM-004) — LTIs never appear in working memory; each retrieval creates a new short-term identifier linked to the LTI, and changes to it do not affect semantic memory until stored.

*Rationale:* Since 9.6, LTIs exist only in semantic memory.

*If violated:* Expecting WM edits to update long-term knowledge.

*Source:* Manual §6.2, p.144; §6.2.1.1, p.145

**L0-070** (Definition, library: architecture, status: Accepted, formerly SMM-005) — Semantic memory supports only constant attributes; do not store objects whose attributes are identifiers.

*Rationale:* Representation restriction.

*If violated:* Unsupported storage.

*Source:* Manual §6.2, p.144

**L0-071** (Definition, library: architecture, status: Accepted, formerly SMM-006) — A state issues at most one semantic-memory retrieval (^retrieve or ^query, with optional modifiers) per decision cycle; retrievals are processed in the output phase. A malformed command, or more than one retrieval, gives ^result.bad-cmd. Any number of ^store commands may be issued together. The limit is per memory: an episodic-memory retrieval can be issued on the same state in the same decision cycle.

*Rationale:* Defined command processing.

*If violated:* bad-cmd error.

*Source:* Manual §6.4, p.147-148; Tutorial Part 7, 4. Non-Cue-Based Retrieval; Tutorial Part 7, 5. Cue-Based Retrieval

**L0-072** (Definition, library: architecture, status: Accepted, formerly SMM-007) — A non-cue-based retrieval uses ^retrieve &lt;lti-linked-id&gt; and yields ^result.success and ^result.retrieved; a non-LTI value yields ^result.failure.

*Rationale:* Defined command format.

*If violated:* failure result.

*Example:*

```
(<cmd> ^retrieve <id>)
```

*Source:* Manual §6.4.1, p.148

**L0-073** (Definition, library: architecture, status: Accepted, formerly SMM-008) — A cue-based query uses ^query &lt;cue&gt;: constant values must match exactly, LTI-linked identifier values must match that LTI, and short-term identifier values match any value; results appear as ^result.success &lt;cue&gt; and ^result.retrieved &lt;new-sti&gt;, or ^result.failure &lt;cue&gt;. When several LTIs match, the one with the highest activation is retrieved; by default activation is recency (the most recently stored or retrieved).

*Rationale:* Defined query semantics.

*If violated:* Unexpected failures from over-specified cues.

*Example:*

```
(<cmd> ^query <q>) (<q> ^name <any> ^age 25)
```

*Source:* Manual §6.4.2, p.148-149; Soar manual (online, soargroup.github.io, 6 Oct 2026): 6.4.2.1 Activation

**L0-074** (Definition, library: architecture, status: Accepted, formerly SMM-009) — A processed smem or epmem command is ignored until its command structure changes. A new retrieval is issued by changing or replacing the command WMEs, which also clears the result.

*Rationale:* Commands are processed only on change.

*If violated:* Repeated queries silently not re-executed.

*Source:* Manual §6.4, p.148; §7.3, p.157

**L0-075** (Definition, library: architecture, status: Accepted, formerly SMM-010) — In a cue, a value that must match exactly is a constant or a long-term identifier; a value that only requires the attribute to be present is a new short-term identifier.

*Rationale:* Cue values are hard constraints, except short-term identifiers, which match any value.

*If violated:* Over- or under-constrained queries

*Example:*

```
(<cue> ^name <any-name> ^friend <lti>)
```

*Source:* Tutorial Part 7, 5. Cue-Based Retrieval

### Episodic memory

**L0-076** (Definition, library: architecture, status: Accepted, formerly EPM-001) — Every state receives architecture-created ^epmem structures with ^command, ^result and ^present-id; episodic commands go under the state's ^epmem.command and results appear under ^epmem.result.

*Rationale:* Created by the architecture for each new state.

*If violated:* Commands placed elsewhere are ignored.

*Example:*

```
(state <s> ^epmem.command <ec>)
```

*See:* related L0-066 (overlap)

*Source:* Manual §7.1, p.155

**L0-077** (Definition, library: architecture, status: Accepted, formerly EPM-002) — By default an episode is recorded when a new attribute is added to the output-link; set the epmem trigger to dc to record every decision.

*Rationale:* Default trigger is output.

*If violated:* Agents without output record no episodes.

*Example:* epmem --set trigger dc

*Source:* Manual §7.2, p.156

**L0-078** (Definition, library: architecture, status: Accepted, formerly EPM-003) — An episode captures the whole top state except structure under excluded attributes; ^epmem and ^smem are excluded by default. What is stored is controlled by excluding specific attributes (epmem --set exclusions &lt;attribute&gt;): keep information that should be recorded episodically on the top state, and exclude attributes not worth recording. WMEs with identifier attributes are not supported.

*Rationale:* Episodic storage captures only the top state, minus excluded attributes.

*If violated:* Needed information missing from episodes; bloated episodes; undefined behaviour for identifier attributes.

*Example:* epmem --set exclusions &lt;attribute&gt;

*Source:* Manual §7.2.1, p.156; Tutorial Part 8, 2. Episodic Storage

**L0-079** (Definition, library: architecture, status: Accepted, formerly EPM-004) — A cue-based episodic retrieval requires exactly one ^query cue and optionally one ^neg-query cue, with optional ^before, ^after and repeatable ^prohibit time modifiers; only one retrieval type per state per decision.

*Rationale:* Defined command format.

*If violated:* ^result.status bad-cmd.

*Example:*

```
(<ec> ^query <q>) (<q> ^io.input-link.foo <bar>)
```

*Source:* Manual §7.3, p.157; §7.3.1, p.158-159

**L0-080** (Definition, library: architecture, status: Accepted, formerly EPM-005) — Absolute retrieval uses ^retrieve &lt;time&gt;; relative retrieval uses ^next or ^previous with an arbitrary identifier value.

*Rationale:* Defined command format.

*If violated:* Error result.

*Example:*

```
(<ec> ^next <n>)
```

*Source:* Manual §7.3.2-7.3.3, p.159-160

**L0-081** (Definition, library: architecture, status: Accepted, formerly EPM-006) — Retrieved episodes are recreated under ^result.retrieved, with acceptable operator preferences renamed ^operator\*; rules must test ^operator\* to see past candidate operators.

*Rationale:* Avoids creating real acceptable preferences from memories.

*If violated:* Rules that never match retrieved operators.

*Example:*

```
(<r> ^operator* <o>)
```

*Source:* Manual §7.3, p.157; §7.3.4, p.160

**L0-082** (Definition, library: architecture, status: Accepted, formerly EPM-007) — In episodic cues, short-term identifiers match any structurally consistent identifier, while LTI-linked identifiers are treated as constants matching only the same LTI.

*Rationale:* Defined cue semantics.

*If violated:* Unexpected match failures.

*Source:* Manual §7.3.1, p.159

**L0-083** (Definition, library: architecture, status: Accepted, formerly EPM-008) — Episodic-memory commands (^query, ^retrieve, ^next, ^previous) are created under the state's ^epmem.command, at most one per state per decision; results are read under ^epmem.result.

*Rationale:* The architecture processes one command per state per decision, in the output phase by default.

*If violated:* Commands ignored or errors

*Example:*

```
(<cmd> ^query <n1>) (<n1> ^feature value ^id <n2>)
```

*Source:* Tutorial Part 8, 3. Agent Interaction; Tutorial Part 8, 4. Cue-Based Retrieval; Tutorial Part 8, 5. Temporal Progression

**L0-084** (Definition, library: architecture, status: Accepted, formerly EPM-012) — A cue-based retrieval returns the episode that best matches the cue: the most recent episode with the greatest match score (by default the number of cue leaf elements matched, the cardinality; with graph-match on, an episode whose identifiers bind consistently is preferred). The result carries metadata such as ^match-score, ^normalized-match-score, ^match-cardinality, ^memory-id and, with graph-match, ^graph-match.

*Rationale:* Retrieval is a partial match: the best match may not contain every cue element.

*If violated:* Rules that assume a retrieved episode matches the whole cue.

*Source:* Soar manual (online, soargroup.github.io, 6 Oct 2026): 7.3.1 Cue-Based Retrievals; 7.3.4 Retrieval Metadata

### Learning: chunking

**L0-085** (Definition, library: architecture, status: Accepted, formerly CHK-001) — A chunk or justification is built at the moment a substate rule creates a result, whether or not the result resolves the impasse (L0-065). Its conditions are the superstate-linked WMEs tested on the path to the result; its actions are the results. A substate that is removed or regenerated before it creates a result produces no chunk or justification.

*Rationale:* Chunks and justifications summarise the substate processing that produced each result.

*If violated:* Expecting chunks or justifications from substates that were removed before creating a result.

*See:* related L0-065

*Source:* Manual §2.7.7, p.34-35

**L0-086** (Definition, library: architecture, status: Accepted, formerly CHK-002) — The dont-learn and force-learn RHS actions are development tools that work only with chunk except or chunk only respectively (dont-learn in except mode, force-learn in only mode); they control chunking for a given state.

*Rationale:* Each action only has effect under the matching chunk setting.

*If violated:* Action silently has no effect.

*Example:*

```
(dont-learn <s>)
```

*Source:* Manual §3.3.6.7, p.82

**L0-087** (Definition, library: architecture, status: Accepted, formerly CHK-003) — Some elements of a chunk stay constants instead of becoming variables: (1) a constant that a substate rule tests in its conditions; (2) a value that one substate rule creates as a constant in its actions and a later substate rule tests; (3) a value that a substate rule creates from a variable in its actions when a later substate rule tests it against a specific constant.

*Rationale:* Explanation-based chunking variablizes an element only when the substate rules that tested or created it matched it with variables throughout; if any rule in that chain fixes it as a constant, it gets the NULL identity and the chunk keeps it as a constant.

*If violated:* Chunks are more specific than expected.

*Source:* Manual §4.3.1, p.96-97; §4.5.2.2, p.104-105

**L0-088** (Definition, library: architecture, status: Accepted, formerly CHK-004) — Conditions that test the same superstate WME are merged into one chunk condition when that WME matches a singleton pattern: an architectural singleton (such as ^superstate), a user singleton (chunk singleton &lt;type&gt; &lt;attribute&gt; &lt;type&gt;), or one Soar creates automatically for string attributes (chunk automatically-create-singletons, on by default). A pattern stops applying when it is removed (chunk singleton -r), when automatic singletons are turned off (automatically-create-singletons off), or when user singletons are turned off (user-singletons off). Conditions on a WME that matches no singleton pattern each become their own chunk condition.

*Rationale:* A singleton WME can have only one value in a state, so conditions that match it are given the same identity and merge; otherwise EBC keeps the reasoning of each original condition.

*If violated:* Chunks with seemingly duplicate conditions.

*See:* related L0-089 (overlap)

*Source:* Manual §4.4.1, p.100; §4.5.2.1, p.103-104; §4.7.3.2, p.120; Soar CLI reference: chunk command (singleton, automatically-create-singletons, user-singletons)

**L0-089** (Definition, library: architecture, status: Accepted, formerly CHK-005) — The local ^superstate WME is an architectural singleton: all conditions testing (&lt;s&gt; ^superstate &lt;ss&gt;) share one identity during chunking.

*Rationale:* A state can have only one superstate.

*See:* related L0-088 (overlap)

*Source:* Manual §4.4.1, p.100

**L0-090** (Definition, library: architecture, status: Accepted, formerly CHK-006) — Architectural WMEs such as a tie impasse's ^item are explained by architectural instantiations: each ^item &lt;o&gt; is backtraced to the superstate's acceptable preference for that operator, (&lt;ss&gt; ^operator &lt;o&gt; +), so a chunk whose reasoning tests ^item has a condition on that acceptable preference.

*Rationale:* The architecture creates ^item &lt;o&gt; because the superstate has an acceptable preference for &lt;o&gt;; that preference is what the item depends on.

*Source:* Manual §4.2, p.93

**L0-091** (Definition, library: architecture, status: Accepted, formerly CHK-007) — Negated conditions are included in a chunk only when they test the absence of WMEs on superstate-linked identifiers; negations of local substate structures are dropped.

*Rationale:* Chunking cannot describe why a local WME was not produced.

*If violated:* Over-general chunk.

*Source:* Manual §4.5.2.1, p.104; §4.6.10, p.112

**L0-092** (Definition, library: architecture, status: Accepted, formerly CHK-008) — Constraints (e.g. &lt;&gt; &lt;x&gt;, &gt;= 0) that a condition on local substate structure places on a value that came from the superstate are carried into the chunk as tests on that superstate value.

*Rationale:* Constraint tracking prevents over-generality.

*Example:*

```
Rule 1: (state <s> ^superstate <ss>) (<ss> ^count <c>) --> (<s> ^copy <c>)
Rule 2: (state <s> ^copy {<c> > 0} ^superstate <ss>) --> (<ss> ^positive true)
Chunk condition: (<ss> ^count {<c> > 0})
```

*Source:* Manual §4.5.2.3, p.105; §4.5.3.2, p.106

**L0-093** (Definition, library: architecture, status: Accepted, formerly CHK-009) — Intermediate RHS functions (math etc.) used in substate reasoning cause their argument identities and any tests of their outputs to be literalized in the chunk; only a RHS function in the result-creating rule is generalised.

*Rationale:* Constraints on intermediate RHS outputs cannot be expressed in a single rule's conditions.

*If violated:* Over-specialised chunks.

*Example:*

```
(<s> ^sum (+ <x> <y>))
```

*Source:* Manual §4.6.16, p.116

**L0-094** (Definition, library: architecture, status: Accepted, formerly CHK-010) — No chunk is learned when any of these holds: chunking is off for the state; the chunk duplicates an existing rule; a correctness filter rejects it; bottom-only is on and a lower chunk exists; the reasoning tested ^quiescence t; the reasoning tested the absence of local substate structure (a negated condition on a substate WME) and chunk allow-local-negations is off; no superstate WME was tested.

*Rationale:* Enumerated architectural conditions.

*If violated:* Expected chunk missing.

*See:* related L0-091; L3-062

*Source:* Manual §4.6.17, p.117-118

**L0-095** (Definition, library: architecture, status: Accepted, formerly CHK-011) — A newly learned chunk is inhibited from firing on the exact WMEs that created it, but it may fire immediately on other matching WMEs.

*Rationale:* Prevents duplication of the original result.

*Source:* Manual §4.6.2, p.108-109

**L0-096** (Definition, library: architecture, status: Accepted, formerly CHK-012) — With multi-level substates a single result can yield bottom-up chunks at each level until a chunk creates WMEs only in the state it matches; bottom-only restricts learning to the lowest level.

*Rationale:* Chunks in higher spaces are learned from implicit matches of lower chunks.

*Example:* chunk bottom-only on

*Source:* Manual §4.6.3, p.109; §4.6.17, p.117

**L0-097** (Definition, library: architecture, status: Accepted, formerly CHK-023) — chunk add-osk is off by default. When it is on, the operator selection knowledge relevant to choosing the substate operators that led to a result (the preferences that selected them) is backtraced, and its conditions are added to the chunk.

*Rationale:* Without it, a chunk can leave out conditions that the substate's choice of operators depended on.

*If violated:* Over-general chunks when the substate's operator choices mattered.

*Source:* Soar manual (online, soargroup.github.io, 6 Oct 2026): 4.4.1 Operator Selection Knowledge Analysis; 4.6.8 Missing Operator Selection Knowledge

**L0-098** (Definition, library: architecture, status: Accepted, formerly CHK-024) — A previous result is a WME created locally in a substate that later became a result. When substate rules then test or add to it through a path from the local substate, the chunk has unconnected conditions; chunking repairs it by adding grounding conditions along the shortest path it finds in working memory, which can make the chunk over-specialized. chunk stats reports repaired rules (L3-063).

*Rationale:* The explanation does not say where in the superstate the previous result lies.

*If violated:* Chunks that match only when the previous result is found on the same path.

*Source:* Soar manual (online, soargroup.github.io, 6 Oct 2026): 4.5.3.6 Rule Validation and Repair; 4.6.7 Previous Results and Rule Repair

**L0-099** (Definition, library: architecture, status: Accepted, formerly CHK-025) — When several substate rule instantiations that test different superstate structures create the same substate WME, the WME exists once and a result that tests it is created once; but the chunk learned from that result matches once for each of those superstate structures and creates a separate result for each (disjunctive context conflation), so it does not reproduce the substate's behaviour.

*Rationale:* A chunk cannot express a disjunction of the superstate conditions that each produced the collapsed WME.

*If violated:* Chunks that create several results where the substate created one.

*Source:* Soar manual (online, soargroup.github.io, 6 Oct 2026): 4.6.12 Disjunctive Context Conflation

### Learning: RL

**L0-100** (Definition, library: architecture, status: Accepted, formerly RL-001) — A rule is an RL rule if and only if its LHS tests a proposed operator (^operator &lt;o&gt; +), it is not a :template rule, and its RHS has exactly one action: a numeric-indifferent preference with a constant value for that operator, (&lt;s&gt; ^operator &lt;o&gt; = &lt;number&gt;). Any other action (another preference, an RHS function, a variable value) makes the rule a non-RL rule; put such actions in separate rules.

*Rationale:* RL rules are identified purely by syntax; the format permits exactly one constant numeric-indifferent action.

*If violated:* Intended RL rule silently not updated by RL.

*Example:*

```
sp {rl*3*12*left (state <s> ^x 3 ^operator <o> +) (<o> ^name move)
--> (<s> ^operator <o> = 1.5)}
```

*Source:* Manual §5.1, p.131-132; Tutorial Part 6, 2.1 RL Rules

**L0-101** (Definition, library: architecture, status: Accepted, formerly RL-002) — Reward is given via the state's architecture-created ^reward-link as (&lt;rl&gt; ^reward &lt;r&gt;) (&lt;r&gt; ^value number); structures not matching this pattern are ignored, and multiple valid rewards are summed.

*Rationale:* Defined reward representation; the intermediate identifier allows equal-valued rewards and annotations.

*If violated:* Reward never seen by RL.

*Example:*

```
(<rl> ^reward <r>) (<r> ^value 1.0 ^source env)
```

*Source:* Manual §5.2, p.133-134

**L0-102** (Definition, library: architecture, status: Accepted, formerly RL-003) — Every state (including substates) has its own reward-link; rewards for an operator are read only from the reward-link of the state where it was selected.

*Rationale:* RL treats each state independently.

*If violated:* Rewards placed on the wrong state's link.

*Source:* Manual §5.2, p.133; §5.3.2, p.137

**L0-103** (Definition, library: architecture, status: Accepted, formerly RL-004) — RL updates occur when an RL operator is selected, using the reward collected and the next RL operator's Q-value (Sarsa) or the maximum over proposed RL operators (Q-learning), per rl learning-policy.

*Rationale:* Defined temporal-difference update.

*Example:* rl --set learning-policy q-learning

*Source:* Manual §5.3, p.134-135

**L0-104** (Definition, library: architecture, status: Accepted, formerly RL-005) — Decisions in which no RL operator is selected (e.g. maintenance operators such as cleaning output-link) form gaps that are bridged by temporal-extension; disabling it updates pre-gap rules with zero future value.

*Rationale:* Defined gap-propagation behaviour.

*If violated:* Value of operators before maintenance steps under-estimated if temporal-extension is off.

*Example:* rl --set temporal-extension off

*Source:* Manual §5.3.1, p.136

**L0-105** (Definition, library: architecture, status: Accepted, formerly RL-006) — An RL operator that leads to an operator no-change impasse remains selected while its substate works; its update discounts superstate rewards over that period only when hrl-discount is on (default off).

*Rationale:* Defined hierarchical RL behaviour.

*Source:* Manual §5.3.2, p.137; Manual rl parameter table (hrl-discount default off)

**L0-106** (Definition, library: architecture, status: Accepted, formerly RL-007) — A rule template is marked :template and otherwise follows the RL rule format, except that its numeric value may be a variable; it generates rules named rl\*&lt;template&gt;\*&lt;n&gt; for each novel combination of matched constants.

*Rationale:* Defined template mechanism.

*If violated:* Template not recognised.

*Example:*

```
sp {t :template (state <s> ^operator <o> + ^value <v>) --> (<s> ^operator <o> = <v>)}
```

*Source:* Manual §5.4.2, p.140-141

**L0-107** (Definition, library: architecture, status: Accepted, formerly RL-022) — The default indifferent-selection policy is softmax. epsilon-greedy and boltzmann are the policies designed for RL; one of them is set when RL is enabled (L3-088).

*Rationale:* The default is kept for backward compatibility, not for RL.

*If violated:* RL exploration that does not follow the intended policy.

*Source:* Soar manual (online, soargroup.github.io, 6 Oct 2026): 5.3.3.1 Exploration

**L0-108** (Definition, library: architecture, status: Accepted, formerly RL-023) — Eligibility traces are off by default (rl eligibility-trace-decay-rate 0). With a positive decay rate, Sarsa becomes Sarsa(lambda) and Q-learning becomes Watkins Q(lambda); eligibility-trace-tolerance is the smallest trace value not treated as 0.

*Rationale:* Traces update RL rules across several sequential steps, speeding credit assignment.

*If violated:* Expecting multi-step credit assignment without enabling traces.

*Source:* Soar manual (online, soargroup.github.io, 6 Oct 2026): 5.3.3 Eligibility Traces

**L0-114** (Definition, library: architecture, status: Accepted) — Soar makes the last reinforcement-learning update of an episode when the agent halts: the operator selected last is updated with the reward it received, with no next operator. A run stopped by (interrupt) or by the run limit makes no such update.

*Rationale:* With an interrupt the operator that ends an episode is never credited with the terminal reward.

*If violated:* RL agents do not learn the terminal reward (World-Conventions L8-031: mac-rl world version ended with interrupt, no learned value below -0.003 in 3,000 episodes).

*See:* related L8-031

*Source:* JL, 29 Nov 2026 (World-Conventions review, Part 2): general form of L8-031

### Input/output link

**L0-109** (Definition, library: architecture, status: Accepted, formerly IO-001) — Input functions add and remove WMEs at the start of each decision cycle, and output functions process the output-link commands at the end of each cycle. The environment may apply the action then or together with the next input (as in a gym step).

*Rationale:* I/O is synchronised with the decision cycle.

*If violated:* Expecting environment feedback within the same cycle the command was issued.

*Source:* Manual §2.6, p.26; §2.5, p.25

**L0-110** (Definition, library: architecture, status: Accepted, formerly IO-002) — Input and output through the I/O system is represented as substructure of the top state's ^io attribute: ^io.input-link for perception and ^io.output-link for motor commands, both created by the architecture. Input can also come through SVS (the spatial visual system), whose scene graph the environment updates and the agent reaches through the state's ^svs structure.

*Rationale:* Apart from SVS, I/O occurs only through the top state's io attribute.

*If violated:* Commands placed elsewhere are never seen by output functions.

*Example:*

```
(state <s> ^io.output-link <out>)
```

*Source:* Manual §3.5.1-3.5.2, p.87-89

**L0-111** (Definition, library: architecture, status: Accepted, formerly IO-003) — A WME on the input-link stays until the input function removes it and supports matching rules meanwhile; a rule does not refire on unchanged input, only when the input is removed and re-added.

*Rationale:* Instantiations are tied to WME timetags.

*If violated:* Expecting repeated firing on persistent input.

*Source:* Manual §3.5.2, p.89-90

**L0-112** (Definition, library: architecture, status: Accepted, formerly IO-004) — Rules that interpret input test attributes and values under ^io.input-link; rules that produce output create structure under ^io.output-link.

*Rationale:* I/O rule roles as defined.

*Example:*

```
sp {blocks-world*elaborate*input (state <s> ^io.input-link <in>) ...}
```

*Source:* Manual §3.5.3, p.90

### Settings/commands

**L0-113** (Definition, library: architecture, status: Accepted, formerly SET-001) — Chunking is off by default. It is enabled with chunk always, or selectively with chunk only (plus force-learn) or chunk except (plus dont-learn).

*Rationale:* Default chunk setting is never.

*If violated:* Expecting chunks with learning disabled.

*Example:* chunk always

*Source:* Manual §4.1, p.91; §4.7.2, p.119

## L1 Architectural

Tells the programmer what to do or avoid, where the architecture makes a violation fail.

### Rule syntax/naming

**L1-001** (Definition, library: architecture, status: Accepted, formerly SYN-022) — Different variables may bind to the same symbol; when two conditions must bind distinct objects or values (e.g. two jugs, two values of a multi-valued attribute), add an explicit test that excludes equality: not-equal (&lt;j2&gt; &lt;&gt; &lt;j1&gt;), or &gt; or &lt; ({&lt;j2&gt; &gt; &lt;j1&gt;}). &gt; and &lt; work on numbers, strings and identifiers and give a canonical ordering, so the rule matches each pair only once instead of in both orders.

*Rationale:* Variable bindings are not unique unless forced.

*If violated:* Rule matches the same object twice.

*Example:*

```
(<p> ^child <c1> {<> <c1> <c2>})
```

*Source:* Manual §3.3.5.2, p.53; §3.3.5.8, p.59; Tutorial Part 1, 1.4.7 Water Jug Operator Proposals

**L1-002** (Definition, library: architecture, status: Accepted, formerly SYN-023) — In rule conditions, attribute-path notation (^a.b.c) introduces a new variable for each step. Two paths through a multi-valued attribute therefore need not bind the same intermediate object; where the same object is meant, bind it with an explicit variable.

*Rationale:* In conditions, each dotted path expands into its own conditions with new variables.

*If violated:* Conditions match different ontop relations than intended.

*Example:* ^ontop.top-block &lt;b1&gt; ^ontop.bottom-block &lt;b2&gt; # two different ontops

*Source:* Manual §3.3.5.11, p.62-64

**L1-003** (Definition, library: architecture, status: Accepted, formerly SYN-024) — Conditions contain no arithmetic. A derived value is computed in the action of an elaboration, and conditions test the elaborated attribute.

*Rationale:* Soar allows math functions only in actions.

*If violated:* Rule cannot be written / syntax error

*Example:*

```
(<j> ^empty (- <v> <c>))
```

*Source:* Tutorial Part 1, 1.4.7 Water Jug Operator Proposals; Tutorial Part 1, 1.4.5 Water Jug State Elaboration

**L1-004** (Definition, library: architecture, status: Accepted, formerly SYN-050) — An attribute or constant written unquoted as a letter followed by digits (d1, c11) is read as the upper-case symbol (D1, C11). Where it must match smem, epmem or input content stored in lower case, write it between vertical bars: ^|d1|, |c11|. Check every such attribute in conditions, in actions and in the text of smem --add commands.

*Rationale:* Soar upper-cases an unquoted symbol that is a letter followed by digits, so ^d1 never equals the string |d1| stored in smem. Nothing is reported.

*If violated:* Silent mismatch: the smem or epmem query returns nothing or fails and the rule never fires (^d1 against facts stored as |d1|).

*Example:*

```
(<s> ^|d1| <d1>)   # matches the attribute stored as |d1|
(<s> ^d1 <d1>)    # reads ^D1
```

*See:* related L0-008

*Source:* Found 17 Nov 2026 in arithmetic-smem world-v6 (Tasks/Families README-v6.md)

**L1-025** (Requirement, library: architecture, status: Accepted) — In a rule whose state condition refers to the state twice, such as (state &lt;s&gt; ^top-state &lt;s&gt; ...), a negated test of the state (-^name find-object) can be moved by the reorderer ahead of the positive condition it was meant to follow, and then it is false whenever any WME matches it. Write the positive form (^name &lt;&gt; find-object) instead.

*Rationale:* The reorderer places a negated condition after the conditions that bind its variables; with a self-referencing state condition that can be earlier than intended.

*If violated:* The rule never fires: in Thor-Soar the stove knob was never accessible and make-toast-cook-potato failed (3 Dec 2026).

*Example:*

```
(state <s> ^top-state <s> ^name <> find-object ^world <w>)
```

*Library rules:* thor-soar/elaborations/accessible.soar (three rules)

*See:* related L0-003; L0-019; L3-005

*Source:* JL, 3 Dec 2026 (Thor-Soar debugging); JL, 4 Dec 2026 (Thor-Soar conventions analysis; project doc claude/thor-soar-conventions-analysis-2026-12-04.md)

### State representation

**L1-005** (Definition, library: architecture, status: Accepted, formerly STA-004) — An object is defined by its attributes and values, not by its identifier; programs must not depend on particular identifier names, which differ between runs.

*Rationale:* Identifiers are runtime-generated labels.

*If violated:* Behaviour that depends on identifier spelling is not reproducible.

*Source:* Manual §2.2, p.15; §3.1.1, p.44

**L1-006** (Definition, library: architecture, status: Accepted, formerly STA-005) — Rules must not create, remove or change the state attributes the architecture creates (^type, ^superstate, ^impasse, ^attribute, ^choices, ^item, ^item-count, ^quiescence, ^io, ^reward-link, ^smem, ^epmem) or the selected-operator WME. Exception: ^quiescence t on the top state, where the architecture makes none, is made by agent-world (L7-002).

*Rationale:* These WMEs are owned by the decision procedure.

*If violated:* Rule is rejected or architecture state is corrupted.

*See:* related L7-002

*Source:* Manual §2.2, p.16; §3.4, p.84

### Operator WM representation

**L1-007** (Definition, library: architecture, status: Accepted, formerly OPR-004) — An operator proposal must not test the acceptable preference of the operator it proposes.

*Rationale:* A proposal that tests its own preference never fires.

*If violated:* Operator never proposed

*Source:* Manual §2.4

### Rule: state elaboration

**L1-008** (Definition, library: architecture, status: Accepted, formerly ELB-002) — Elaboration, proposal and comparison rules must reach quiescence before the decision phase: no cycle of rules that keeps adding and retracting (e.g. a rule that tests the absence of what it creates).

*Rationale:* Elaboration runs to quiescence before each decision.

*If violated:* max-elaborations reached; oscillation

*Source:* Manual §2.5, p.24-25

**L1-009** (Definition, library: architecture, status: Accepted, formerly ELB-003) — Within one elaboration cycle all matched rules fire and all unmatched instantiations retract in parallel. A rule's correctness must not depend on the order of firing.

*Rationale:* Soar has no conflict resolution among matched rules; order is functionally parallel.

*If violated:* Order-dependent behaviour that differs between runs or versions.

*Source:* Manual §2.3.3, p.19; §2.5, p.25

**L1-010** (Definition, library: architecture, status: Accepted, formerly ELB-004) — An i-supported rule must not test the absence of the WME it creates: the rule would fire and retract without end.

*Rationale:* The action falsifies the rule's own condition, which retracts the action, which re-enables the rule.

*If violated:* Infinite fire/retract loop; no quiescence.

*Example:*

```
(state <s> ^car <c> -^road)
--> (<s> ^road route-66)  # loops
```

*Source:* Manual §3.3.5.6, p.57; Manual §2.5

### Rule: operator elaboration

**L1-011** (Definition, library: architecture, status: Accepted, formerly OEL-002) — Operator attributes are i-supported. A rule that tests the selected operator does not add both operator attributes and state attributes: every action of such a rule is i-supported (L0-042), so the state change would not persist. Exception: a rule flagged :o-support may add a persistent bookkeeping link to an operator (for example ^evaluation on evaluate-operator, L14-020).

*Rationale:* Operator augmentations define the operator and must track it; mixing them with state changes defeats o-support, and o-supported operator elaborations would add GDS dependencies.

*If violated:* State change unexpectedly i-supported; runtime warning.

*Example:*

```
(<o> ^new aug) (<s> ^new aug)  # bad: same rule
```

*See:* related L0-030 (overlap); L14-020 (overlap)

*Source:* Manual §2.7.6, p.33-34; §2.7.9.2, p.40

### Rule: operator application

**L1-012** (Definition, library: architecture, status: Accepted, formerly APP-007) — A reject action (^attr value -) that is meant to remove a WME permanently must be in an o-supported rule; with i-support the WME returns when the rejecting instantiation retracts.

*Rationale:* Removal under i-support is not persistent.

*If violated:* Removed WME reappears.

*Example:*

```
(state <s> ^operator <o>) ... --> (<s> ^block <b> -)
```

*See:* related L8-021 (overlap)

*Source:* Manual §3.3.6.3, p.68-69; Tutorial Part 2, 2.3.2 Operator Application: Persistence

**L1-013** (Definition, library: architecture, status: Accepted, formerly APP-027) — Operator preferences are created only by rules whose actions are i-supported (proposal and evaluation rules), never by operator application rules. Preferences are never removed by rules: they retract when the rule that created them no longer matches.

*Rationale:* A rule that creates an operator preference while testing the selected operator gets i-support for all its actions (L0-042), so a state change in the same rule does not persist; preferences are meant to track the current situation.

*If violated:* State changes made in the same rule disappear; preferences that do not track the situation.

*Source:* Soar manual (online, soargroup.github.io, 6 Oct 2026): 3.3.7.4 The syntax of preferences

### Rule: impasse/substate handling

**L1-014** (Definition, library: architecture, status: Accepted, formerly IMP-009) — The ^item set of a tie or conflict substate can change during the impasse without ending it. Substate rules must not assume that the set of candidates is fixed.

*Rationale:* The architecture adds and removes ^item WMEs in place.

*If violated:* Stale evaluations of candidates that have left the tie.

*Source:* Manual §3.4.1, p.85

**L1-015** (Definition, library: architecture, status: Accepted, formerly IMP-010) — At most one operator has a require (!) preference at a time, and no operator has both require and prohibit. Otherwise a constraint-failure impasse results, which no further preference resolves; one of the conflicting preferences must retract.

*Rationale:* Require and prohibit are hard constraints.

*If violated:* Unresolvable impasse.

*Source:* Manual §2.7.1, p.28; §2.7.7, p.34; Manual §2.4.1, p.21; §2.7.1, p.28

### Semantic memory

**L1-016** (Definition, library: architecture, status: Accepted, formerly SMM-012) — Rules must not remove attributes of the ^smem.result (or ^epmem.result) structure; the memory system maintains them.

*Rationale:* The memory module adds and clears result WMEs itself.

*If violated:* Inconsistent result structure.

*Source:* Manual §6.1, p.143; §7.1, p.155

**L1-017** (Definition, library: architecture, status: Accepted, formerly SMM-019) — Semantic-memory commands are created under the state's ^smem.command by operator application rules, and at most one retrieval command (^retrieve or ^query) is on the command link at a time; any number of ^store commands may be with it (L0-071). The agent removes the previous retrieval command before it issues the next (for example ^retrieve replaced by ^query).

*Rationale:* smem reads the command link and does not clear it; an operator application rule (o-support) keeps the command in place until the agent removes it, so the agent is responsible for maintaining the command link.

*If violated:* smem finds more than one retrieval command and returns an error status instead of running the new command.

*Example:*

```
(<cmd> ^retrieve <lti> - ^query <cue>)
```

*See:* related L0-071

*Source:* Tutorial Part 7, 3. Agent Storage and Modification; Tutorial Part 7, 5. Cue-Based Retrieval

### Learning: RL

**L1-018** (Definition, library: architecture, status: Accepted, formerly RL-008) — A reward WME exists for exactly the decision cycles it applies to: make reward rules i-supported, or remove the reward after it is collected. Soar never clears the reward-link, and a reward that persists is counted again in every cycle.

*Rationale:* Reward collection scans the link every decision phase without bookkeeping.

*If violated:* Reward counted multiple times.

*Example:*

```
sp {elaborate*reward (state <s> ^name left-right ^reward-link <r> ...) --> (<r> ^reward.value <d-reward>)}
```

*See:* related L0-101

*Source:* Manual §5.2, p.134; Tutorial Part 6, 2.2 Reward Rules

### Input/output link

**L1-019** (Definition, library: architecture, status: Accepted, formerly IO-005) — Rules must reach the io, input-link and output-link objects through variables bound by ^io.input-link and ^io.output-link; their identifiers are assigned at run time.

*Rationale:* Identifiers differ across runs.

*Example:*

```
(state <s> ^io.input-link <in>)
```

*Source:* Manual §3.5.2, p.87; Tutorial Part 2, 2.3.3 Running and Tracing

**L1-020** (Definition, library: architecture, status: Accepted, formerly IO-006) — Rules never create, remove or change structure under ^io.input-link; the environment owns it.

*Rationale:* Input changes are made by the I/O system each input phase.

*If violated:* Input overwritten or inconsistent

*Source:* Manual §3.5

**L1-021** (Definition, library: architecture, status: Accepted, formerly IO-007) — A rule that copies an input-link object onto the state uses a new variable for the copy on the RHS, so that a new identifier is created. Reusing the input-link variable links the state to the input structure and copies nothing: when the environment changes or removes that structure on the input-link, what the state reaches through the link changes or is removed with it.

*Rationale:* Unbound RHS variables create new objects; bound ones create links.

*If violated:* State structure aliases input that the environment may remove.

*Example:*

```
(<in> ^block <ib>) --> (<s> ^block <b>) (<b> ^x <x>)
```

*Source:* Manual §3.5.3, p.90

**L1-022** (Definition, library: architecture, status: Accepted, formerly IO-008) — Every external action is issued as a command structure under ^io.output-link. The attribute used for the command is set by the environment interface: the tutorial environments use the command name itself (^move.direction north), many systems use ^command, and Thor-Soar (agent-world) uses ^perform-action with ^name &lt;action-handle&gt; and ^argument1, ^argument2, on which the environment reports ^status success, error or failure.

*Rationale:* The output-link is the only channel for motor commands.

*If violated:* Environment never sees the action

*Example:*

```
(state <s> ^io.output-link <out>) --> (<out> ^move.direction north)
(<out> ^perform-action <p>) (<p> ^name <action-handle> ^argument1 <handle>)   # Thor-Soar
```

*See:* related L10-018

*Source:* Tutorial Part 2, 2.2.1 English Version; Tutorial Part 2, 2.2.2 Soar Version; agent-world/elaborations/external-operator-application.soar; thor-soar/external-operator-application.soar

### Settings/commands

**L1-023** (Definition, library: architecture, status: Accepted, formerly SET-003) — Semantic memory is enabled (smem --enable) before an agent uses it.

*Rationale:* Memory mechanisms are disabled by default.

*If violated:* Commands silently not processed

*Example:* smem --enable

*Source:* Tutorial Part 7, 2. Agent Interaction

**L1-024** (Definition, library: architecture, status: Accepted, formerly SET-004) — Episodic memory is enabled (epmem --set learning on) and its storage trigger chosen (output, the default, or dc for every decision) before an agent depends on it.

*Rationale:* Episodic memory is disabled by default; the trigger determines which moments are recorded.

*If violated:* No episodes recorded

*Example:*

```
epmem --set learning on
epmem --set trigger dc
```

*Source:* Tutorial Part 8, 2. Episodic Storage

## L2 Universal practice

Adopted in essentially every Soar program.

### Project/file organization

**L2-001** (Requirement, library: all programs, status: Accepted, formerly ORG-001) — Files follow the operator hierarchy (the VisualSoar layout): one file per operator, named after it, holding its proposal and application rules; general rules under elaborations/; operators usable in any substate under all/; a substate that implements an operator is a folder with the operator's name that holds its suboperators.

*Rationale:* VisualSoar organization; the layout mirrors the problem-space hierarchy.

*Source:* VisualSoar templates; Tutorial Part 3, 3. Wander Operator - Subgoals; Tutorial Part 3, 3.4 General Rule Summary; Tutorial Part 3, 4.9 Wait Operator; Tutorial Part 3, 5. Improving Sound Detection

**L2-002** (Requirement, library: all programs, status: Accepted, formerly ORG-002) — A project uses one copy of the shared library, loaded from its shared folder (Soar/soar-library); it does not keep edited local copies. Exception (temporary): THOR-Soar keeps its own edited copy until its changes are ported to the shared library.

*Rationale:* The corpus has at least five versions (default-1-24-17, default-2019, default-2019-x, default with Impasse__ folders, plus astar/iterative-deepening/epmem/RL variants), and local copies with changed rules.

*If violated:* Silent behavioural differences between agents

*Source:* Corpus survey (6 Nov 2026)

**L2-015** (Requirement, library: all programs, status: Accepted) — When two rows of the conventions disagree, the more specific row wins. A row is more specific when it applies to fewer cases: a row for one library, capacity, task or named structure is more specific than a row for all programs. The specific row must name the row it overrides ("overrides L8-003"), and says what it changes; everything else in the general row still holds.

*Rationale:* General rows are written for the usual case, and some libraries and tasks need an exception. Without the reference a reader who finds only the general row follows the wrong one, and cannot tell an intended exception from a mistake.

*If violated:* Two programs that both follow the conventions behave differently, or a correct exception is "fixed" to match the general row.

*Example:* L14-067 (the desired added after a failed grounding is not in ^desired-count) overrides L8-003 (every desireds structure has ^desired-count equal to its number of ^desired).

*See:* related L8-003, L14-067

*Source:* JL, 28 Dec 2026 (analysis of the conventions for contradictions and gaps)

### Rule syntax/naming

**L2-003** (Requirement, library: all programs, status: Accepted, formerly SYN-025) — A rule name has asterisk-separated fields: &lt;task-or-state&gt;\*&lt;function&gt;\*&lt;operator-or-feature&gt;[\*detail]. The function is one of propose, apply, elaborate, compare (or select), monitor, detect, evaluate. Library rules follow L6-006.

*Rationale:* Readable traces; VisualSoar and tools rely on it; a checker can compare the declared type with the classified type.

*Example:* water-jug\*apply\*pour\*case1

*Source:* Tutorial Part 1; Manual §3.3.1, p.50; Tutorial Part 1, 1.4.3 Initial State Creation: The initialize-water-jug Operator; Tutorial Part 1, 1.4.9 State and Operator Monitoring; Tutorial Part 1, 1.4.10 Desired State Recognition; Tutorial Part 1, 1.4.11 Search Control

**L2-004** (Requirement, library: all programs, status: Accepted, formerly SYN-026) — The state variable is &lt;s&gt; and the operator variable is &lt;o&gt; (or &lt;op&gt;); other variable names say what they bind.

*Rationale:* Uniform variable names make rules quicker to read.

*If violated:* Reduced readability only

*Example:*

```
(state <s> ^operator <o>)
```

*Source:* Tutorial Part 1, 1.3.2 Hello-World Operator: Soar Version; Tutorial Part 1, 1.2.6 Hello-World Rule: Soar Details

### State representation

**L2-005** (Requirement, library: all programs, status: Accepted, formerly STA-006) — Every state that rules reason about has ^name. The top state gets the task name from its initialization operator; a substate gets the name of the superstate's selected operator from the default elaboration (L4-008) or from a rule specific to that substate.

*Rationale:* Every rule then tests (state &lt;s&gt; ^name X), which scopes it to one problem space.

*If violated:* Rules fire in unintended states

*Example:*

```
(<s> ^name water-jug)
```

*Source:* Tutorial Part 1, Part 3; Tutorial Part 1, 1.4.2 State Representation; Tutorial Part 3, 2. Simple Wandering Tank

### Operator WM representation

**L2-006** (Requirement, library: all programs, status: Accepted, formerly OPR-005) — Every operator has exactly one ^name, set by its proposal rule; every proposal, evaluation and application rule for the operator tests that name.

*Rationale:* Universal; default rules (substate naming, selection space) depend on it.

*If violated:* Default rules do not work

*Example:*

```
(<o> ^name pour)
```

*See:* related L0-029 (name is practice)

*Source:* Tutorial Part 1; default soar-base\*elaborate\*state\*name; Tutorial Part 1, 1.3 Building a Simple Hello-World Agent Using an Operator; Tutorial Part 1, 1.3.2 Hello-World Operator: Soar Version

**L2-007** (Requirement, library: all programs, status: Accepted, formerly OPR-006) — Operator parameters are attributes of the operator object, created by the proposal rule; their values are the objects or constants the operator acts on. Parameters are not encoded in the operator's name. Exception: Thor-Soar's turn-90, turn-180, turn-270 and turn-360 (L20-012), which name the angle.

*Rationale:* Applications and evaluations bind the objects through the operator.

*Example:*

```
(<o> ^name pour ^from <j1> ^to <j2>)
```

*See:* related L20-012 (overrides this row)

*Source:* Tutorial Part 1; Tutorial Part 1, 1.4.7 Water Jug Operator Proposals

### Rule: operator proposal

**L2-008** (Requirement, library: all programs, status: Accepted, formerly PRO-002) — Every proposed operator needs an acceptable preference, including when the same rule also creates other preferences for it (indifferent, best).

*Rationale:* Operators without an acceptable preference are never selected.

*If violated:* Operator never selected

*Example:*

```
(<s> ^operator <o> + =)
```

*Source:* Tutorial Part 1, 1.4.7 Water Jug Operator Proposals; Tutorial Part 2, 2.4.1 English Version

**L2-009** (Requirement, library: all programs, status: Accepted, formerly PRO-003) — Every operator that can be proposed has an implementation: application rules that test its ^name in the state where it is proposed, or rules that apply it in its operator no-change substate. Exception: a simple composite task operator (L9-016), which other operators carry out.

*Rationale:* Otherwise selecting it produces an unintended operator no-change impasse.

*If violated:* Operator no-change impasse; agent stalls

*See:* related L9-016 (overrides this row)

*Source:* Consolidation review (gap)

### Rule: operator application

**L2-010** (Requirement, library: all programs, status: Accepted, formerly APP-008) — An application rule that changes the value of a single-valued attribute adds the new value and removes the old one in the same rule (^attr &lt;new&gt; ^attr &lt;old&gt; -). A WME cannot be changed in place.

*Rationale:* Otherwise the attribute becomes multi-valued.

*If violated:* Attribute has two values

*Example:*

```
(<j> ^contents <new> ^contents <old> -)
```

*Source:* Tutorial Part 1; Tutorial Part 1, 1.4.8 Operator Application; Tutorial Part 4, 5. Operator Application

**L2-011** (Requirement, library: all programs, status: Accepted, formerly APP-009) — An operator that acts on an external environment changes the state indirectly: it issues a motor command and the state changes through perception. If the agent keeps an internal model of the world, the operator also updates the model.

*Rationale:* External changes arrive only via input; an internal model diverges unless updated by the operator.

*If violated:* Internal model inconsistent with the world.

*Source:* Manual §2.1.8, p.11

**L2-012** (Requirement, library: all programs, status: Accepted, formerly APP-010) — Structure that must outlive a substate (a remembered situation, a cached computation, a task memory) is created on a superstate that persists as long as it is needed (the top state when it must last for the whole run), not in the substate.

*Rationale:* Local o-supported memories would be removed whenever the substate is regenerated.

*If violated:* Remembered information lost on substate regeneration.

*Example:*

```
(<ss> ^remembered <x>)
```

*Source:* Manual §2.7.9.2, p.40-41; Tutorial Part 3, 5.1 Record-sound Operator; Tutorial Part 3, 6.1 The Map Data Structure and Initialization

### Learning: RL

**L2-013** (Requirement, library: all programs, status: Accepted, formerly RL-009) — An RL rule tests the proposed operator (^operator &lt;op&gt; +) together with the state features that define the state-action pair whose value is learned.

*Rationale:* Each RL rule stands for one state-action value.

*If violated:* Values shared across distinct situations

*Example:*

```
(state <s> ^name water-jug ^operator <op> + ^jug <j1> <j2>) (<op> ^name empty ^empty-jug.volume 3) ...
```

*Source:* Tutorial Part 6, 2.1 RL Rules

### Input/output link

**L2-014** (Requirement, library: all programs, status: Accepted, formerly IO-010) — An output command is one attribute under the output-link that names the command; its value is an identifier that carries the command's parameters.

*Rationale:* The environment defines its commands this way and adds feedback such as ^status to the command object.

*If violated:* Malformed command ignored by the environment

*Example:*

```
(<out> ^move <m>) (<m> ^direction north)
```

*Source:* Tutorial Part 2, 2.2.1 English Version; Tutorial Part 2, 2.10. Top-state Structure; Tutorial Part 3, 1.7 Summary of Input-link and Output-link

## L3 Guidance

Guidance from the Soar manual and tutorial that the library material supports.

### Project/file organization

**L3-001** (Requirement, library: all programs, status: Accepted, formerly ORG-004) — Use VisualSoar (or another syntax-checking editor) and its datamap to check rules for syntax errors and misspelled attributes before loading them.

*Rationale:* Typos in attribute names (e.g. contant for content) produce rules that load but never match.

*If violated:* Silent non-matching rules

*Source:* Tutorial Part 1, 1.2.5 Working Memory; Tutorial Part 2, 2.5.1 Syntax Errors; Tutorial Part 2, 2.5.4 Semantic Errors

**L3-002** (Requirement, library: all programs, status: Accepted, formerly ORG-006) — Formulate each task by writing, in order: state representation, initial-state creation, state elaborations, operator proposals, operator applications, monitoring rules, desired-state recognition, failure recognition (if any) and search control.

*Rationale:* A systematic formulation covers every kind of knowledge the problem needs.

*If violated:* Missing knowledge (e.g. no goal test)

*Source:* Tutorial Part 1, 1.4.13 Summary of Problem Formulation in Soar; Tutorial Part 4, 1. Missionaries and Cannibals Definition; Tutorial Part 5, 1. The Water Jug Problem

**L3-114** (Requirement, library: all programs, status: Accepted) — In a VisualSoar datamap, attributes with the same name link to one shared structure. A copy is rare, and is used only to initialize an attribute that is later renamed. Attributes with different names may also link to one shared structure; the name of that structure is then the last part of the attribute, after the last "-" (closest-object and furthest-object link to the structure of object).

*Rationale:* One structure is maintained in one place, so a rule is checked against the same attributes whichever path it uses to reach the object.

*If violated:* The copies drift apart: an attribute added to one copy is reported as an error, or a wrong one is missed, in rules that reach the object by another path.

*Example:* ^object, ^closest-object and ^furthest-object all link to the one object structure.

*See:* related L3-001

*Source:* THOR-Soar docs/Soar Conventions-1-20-2024.docx (Laird & Jones), section on Visual Soar datamap organization; JL, 31 Dec 2026

### Rule syntax/naming

**L3-003** (Requirement, library: all programs, status: Accepted, formerly SYN-001) — Every production plays exactly one role, fixed by what it tests and what it creates: state elaboration, operator proposal, operator evaluation, operator elaboration, operator application, or monitoring. One combination is allowed: a proposal rule may also create unary preferences (best, worst, indifferent) for the operator it proposes. Soar warns about one mix of roles: when a rule that tests the selected operator both elaborates the operator and changes the state, it prints "Operator elaborations mixed with operator applications" when the rule fires and gives all its actions i-support (L0-042, L1-011).

*Rationale:* The rule types are what the other conventions are stated over; a checker classifies every rule first.

*If violated:* Rule cannot be classified; conventions cannot be checked

*See:* related L0-042; L1-011

*Source:* Manual §3.3; Tutorial Part 1; Manual §2.1.1, p.6; §2.3.2, p.18

**L3-004** (Requirement, library: all programs, status: Accepted, formerly SYN-030) — An action must not use dot notation to create several attributes of one new object: each dotted path creates a separate object. Create the object with a variable and add the attributes to that variable.

*Rationale:* Each dotted action path makes a new identifier.

*If violated:* Multiple command objects each with one attribute (e.g. two ^move commands)

*Example:*

```
(<out> ^move <m>)
(<m> ^direction north ^speed fast)
```

*Source:* Tutorial Part 2, 2.2.3 Shortcuts

**L3-005** (Requirement, library: all programs, status: Accepted, formerly SYN-033) — Every non-default rule tests, in its first condition, the name of the state it matches or of the problem space that state belongs to. This includes rules that fire in every state that holds a world (world and desired elaborations, internal operator applications). The exceptions are the rules that create a state's name or problem space: initialization (which tests ^superstate nil or the initialization operator) and the elaborations that give an operator no-change substate its problem space (which test the superstate's problem space).

*Rationale:* Scopes rules to their problem space; prevents firing in look-ahead copies or unrelated substates by accident.

*If violated:* Rules fire in the wrong states

*Example:*

```
(state <s> ^name water-jug ...)
```

*Source:* Tutorial Part 1; Tutorial Part 1, 1.4.5 Water Jug State Elaboration; Tutorial Part 3, 2.1 Move Operator

**L3-006** (Requirement, library: all programs, status: Accepted, formerly SYN-040) — Format productions with the name right after sp {, conditions aligned under it, an object's attributes aligned, the arrow aligned with conditions, and the closing brace after the last action.

*Rationale:* Improves readability; not required by syntax.

*Source:* Manual §3.3, p.49-50

**L3-007** (Requirement, library: all programs, status: Accepted, formerly SYN-041) — Avoid the production type flags :o-support, :i-support, :default and :chunk in user rules. Get persistence by testing a selected operator rather than with :o-support; use any of these flags only with caution. Exception: a rule that records the effect of an external action once the environment reports the output command complete (an environment-effect rule) tests no selected operator and may be flagged :o-support. It may be better to make such rules part of the operator's application.

*Rationale:* Support and rule origin should follow from rule structure and source; the flags are easy to overuse and hide the real source of persistence.

*If violated:* Support that contradicts rule structure; unexpected persistent structures; confusing traces.

*Example:*

```
sp {map*record-object :o-support ...}
```

*Source:* Manual §3.3.3, p.50; Tutorial Part 3, 6.2 Updating the Map

**L3-008** (Requirement, library: all programs, status: Accepted, formerly SYN-042) — Use attribute-path notation to avoid intermediate linking variables where the path is single-valued.

*Rationale:* Shorter rules that are easier to read and less error prone.

*Example:* ^moving-block.name &lt;n&gt;

*Source:* Manual §3.3.5.11, p.62

**L3-009** (Requirement, library: all programs, status: Accepted, formerly SYN-043) — Do not combine negation, attribute-path notation and multi-valued attributes in one test; write one negated path per value instead.

*Rationale:* The expansion tests a single object with all values, which is rarely intended.

*If violated:* Negation tests the wrong condition.

*Example:*

```
-^ontop.bottom-object.name table
-^ontop.bottom-object.name A
```

*Source:* Manual §3.3.5.11, p.64-65

**L3-010** (Requirement, library: all programs, status: Accepted, formerly SYN-044) — Soar symbols are case sensitive (red, Red and RED differ); write all constants in a single case. Use lower case, for consistency across projects; use another case only where needed to match an environment, smem, epmem or input, quoting such names as in L1-004.

*Rationale:* Mixed case leads to silent mismatches.

*If violated:* Rules that never match because of case differences.

*Source:* Manual §3.3.6.2, p.68

**L3-011** (Requirement, library: all programs, status: Accepted, formerly SYN-047) — For rules that implement an operator in a substate, use the substate's name (the superoperator name) as the first field of the rule name.

*Rationale:* Keeps track of which substate a rule belongs to.

*If violated:* Rules from different substates indistinguishable by name

*Example:*

```
sp {wander*propose*move ...}
```

*Source:* Tutorial Part 3, 3.3 Wander Operator Suboperators

**L3-012** (Requirement, library: all programs, status: Accepted, formerly SYN-048) — Precede each rule, or each group of rules for the same operator or purpose, with a #-comment giving an English version of its conditions and actions, written before the Soar version.

*Rationale:* The English version is documentation and helps design the rule.

*If violated:* Undocumented rules; harder debugging

*Example:*

```
# water-jug*propose*fill
# If the task is water-jug and there is a jug that is not full, propose filling it.
```

*Source:* Tutorial Part 1, 1.4.3 Initial State Creation: The initialize-water-jug Operator; Tutorial Part 3, 2.1 Move Operator

**L3-013** (Requirement, library: all programs, status: Accepted, formerly SYN-049) — A variable in attribute position is usually restricted with a disjunction of the attributes it may match.

*Rationale:* An unrestricted attribute variable can bind to any attribute of the object, including unrelated ones.

*If violated:* Spurious matches (e.g. matching ^boat or ^other-bank)

*Example:*

```
(<bank> ^{ << cannibals missionaries >> <type> } > 0)
```

*Source:* Tutorial Part 4, 4. Operator Proposal

**L3-115** (Requirement, library: all programs, status: Accepted) — A rule does not test independent states. When a rule tests more than one state, its conditions link them by an attribute from one to the other, such as ^superstate or ^top-state.

*Rationale:* Matching states that are not linked is very expensive, because every combination of states is tried, and it leads to unpredictable chunks. Soar gives a warning but loads the rule.

*If violated:* Slow matching; unpredictable learned rules.

*Example:*

```
(state <ss> ^superstate <s>)
(<s> ^operator <o>)
# not: (state <s1> ^name a) (state <s2> ^name b)
```

*See:* related L0-002; L0-098; L6-014; L6-015

*Source:* THOR-Soar docs/Soar Conventions-1-20-2024.docx (Laird & Jones), section 4.9; JL, 31 Dec 2026

**L3-116** (Requirement, library: all programs, status: Accepted) — A negation is placed as far along the attribute path as possible: bind the part of the path that is known to exist, and negate only the rest. The scope of the negation matters. -^io.input-link.self.carry.id is true when any part of the path is missing; with ^io.input-link.self &lt;self&gt; bound first, (&lt;self&gt; -^carry.id) requires that self exists and that it has no carry.id. Choose the scope that is meant.

*Rationale:* A shorter negation gives some increase in match efficiency, and the rule states which part is expected to exist.

*If violated:* The rule can also match when an earlier part of the path is missing, where that is not meant; matching is somewhat less efficient.

*Example:*

```
(<s> ^io.input-link.self <self>)
(<self> -^carry.id)
# different scope, also true when there is no self:
(<s> -^io.input-link.self.carry.id)
```

*See:* related L1-002; L3-008; L3-009; L6-020

*Source:* THOR-Soar docs/Soar Conventions-1-20-2024.docx (Laird & Jones), section 4.5; JL, 31 Dec 2026

### State representation

**L3-014** (Requirement, library: all programs, status: Accepted, formerly STA-016) — Attribute and value names have no meaning to the architecture (apart from architecture-created WMEs); choose task labels deliberately and use them consistently across all rules.

*Rationale:* Matching is purely symbolic, so a misspelled or inconsistent label silently fails to match.

*If violated:* Rules that never fire because of inconsistent attribute names.

*Source:* Manual §2.2, p.15

**L3-015** (Requirement, library: all programs, status: Accepted, formerly STA-017) — A domain entity is an object (an identifier with attributes such as ^volume and ^contents). Entity and property are not packed into one attribute name such as ^five-gallon-jug-contents.

*Rationale:* Rules cannot match parts of an attribute name, so structured objects allow general rules with variables.

*If violated:* Separate rules needed for each entity

*Example:*

```
(<s> ^jug <j1>)
(<j1> ^volume 5 ^contents 0)
```

*Source:* Tutorial Part 1, 1.4.2 State Representation; Tutorial Part 4, 2. State Representation

**L3-016** (Requirement, library: all programs, status: Accepted, formerly STA-018) — A set of similar objects is a multi-valued attribute (^jug &lt;j1&gt; ^jug &lt;j2&gt;).

*Rationale:* One set of rules can then process every member of the set.

*If violated:* Member-specific rules

*Example:*

```
(<s> ^jug <j1> <j2>)
```

*Source:* Tutorial Part 1, 1.4.2 State Representation

**L3-017** (Requirement, library: all programs, status: Accepted, formerly STA-020) — A fixed lookup table (for example each direction and its opposite) is working-memory structure created either by an elaboration that tests only that the state exists, or by the initialize-&lt;task-name&gt; operator and then copied into substates.

*Rationale:* General rules can then match relations directly instead of having one rule per case.

*If violated:* Proliferation of case-specific rules

*Example:*

```
(<ss> ^directions <n>)
(<n> ^value north ^opposite south)
```

*Source:* Tutorial Part 2, 2.7.1 Initialization: Opposite Directions; Tutorial Part 3, 5.1 Record-sound Operator

**L3-018** (Requirement, library: all programs, status: Accepted, formerly STA-021) — Encode a decision-relevant classification (e.g. low missiles or energy) once as an abstract state elaboration and have proposals test that elaboration, rather than repeating thresholds in each proposal.

*Rationale:* The threshold lives in one place and multiple rules creating the same WME collapse to one element.

*If violated:* Inconsistent thresholds across operators

*Example:*

```
(<s> ^missiles-energy low)
```

*Source:* Tutorial Part 3, 4.1 Chase Operator Proposal

**L3-019** (Requirement, library: all programs, status: Accepted, formerly STA-022) — Where ^io is copied into substates, a rule meant only for the top state tests ^superstate nil, not just the presence of ^io.

*Rationale:* Otherwise the elaboration fires again in every new substate.

*If violated:* Duplicate elaborations in every substate

*Example:*

```
(state <s> ^name tanksoar ^io.input-link.missiles 0)
```

*Source:* Tutorial Part 3, 4.1 Chase Operator Proposal; default soar-base/simple.soar soar-base\*elaborate\*default\*state\*io

**L3-020** (Requirement, library: all programs, status: Accepted, formerly STA-023) — A substate that needs something sensed reads it from the world or scene, or from an elaboration derived from them (L7-045), never from input copied onto the substate. Derive such a value with one elaboration (e.g. ^sound-direction), so that only the elaboration changes if its source changes.

*Rationale:* If the source of the value later changes (e.g. to a remembered value), only the elaboration has to change.

*If violated:* Many rules to edit when the representation changes

*Example:*

```
sp {chase*elaborate*state*sound-direction (state <s> ^name chase ^io.input-link.sound <d>) --> (<s> ^sound-direction <d>)}
```

*See:* related L7-045

*Source:* Tutorial Part 3, 4.2 Chase Operator Application; Tutorial Part 3, 5.1 Record-sound Operator

**L3-021** (Requirement, library: all programs, status: Accepted, formerly STA-025) — To remember the previous operator, an application rule records what later rules need (its name and the handles of its arguments, e.g. ^name pour ^argument1 jug3 ^argument2 jug5) on an anchored memory object in the world, rather than on the state or as a pointer to the operator identifier. Look-ahead copies it with the world, so every look-ahead state sees the operator applied just before it on its own path. No rule of the problem itself (achievement, legality, the goal) reads it, and repeated-state tests (L14-068) ignore it. Maintenance is L4-005; uses are L3-047 and L3-048.

*Rationale:* The selected operator and its substructure go away once its proposal retracts, so a pointer to it ends up empty. The parameters are needed to tell what the operator did, not just its name; handles, because each look-ahead copy gives the objects new identifiers. Look-ahead copies the world, not the state: a record on the state is not seen by the first operator of each look-ahead, nor in nested look-ahead.

*If violated:* Record vanishes or becomes empty; an undo cannot be identified from the name alone; on the state, look-ahead does not see the operator applied just before it

*Example:*

```
(<objs> ^object <m>)
(<m> ^object-handle memory ^anchored true ^type memory ^last-operator <lo>)
(<lo> ^name pour ^argument1 jug3 ^argument2 jug5)
```

*See:* related L7-016 (this row overrides it)

*Source:* Tutorial Part 1, 1.4.11 Search Control

**L3-022** (Requirement, library: all programs, status: Accepted, formerly STA-026) — Exception to L2-010: remove an incorrect value in its own application rule only when the current value is known to be incorrect but a correct value is not yet available; add the correct value later when it is.

*Rationale:* A single rule cannot handle both the initial case (no old value) and the update case.

*If violated:* Accumulating stale values, or missing initial value

*Example:*

```
(<s> ^last-direction <d> -)
```

*Source:* Tutorial Part 2, 2.7.2 Advanced Move Operator Application; Tutorial Part 1, 1.4.11 Search Control

**L3-023** (Requirement, library: all programs, status: Accepted, formerly STA-029) — Attributes that link task objects to each other and never change (for example ^other-bank) are left out of duplicate-state tests and RL templates.

*Rationale:* Identifiers differ between a state and its look-ahead copies, so comparing links never matches.

*If violated:* Duplicates never detected; RL features never match

*Source:* Missionaries & Cannibals family (agentgen, 6 Nov 2026)

**L3-109** (Requirement, library: all programs, status: Accepted) — Objects that nothing in the task tells apart are represented by counts. Objects are interchangeable when they have the same attributes, take part only in the same kinds of relations and only with objects that are not themselves interchangeable (on a bank, in a container), and no statement of the task refers to one of them alone. The state then keeps one count per kind on each place, and operators take a kind and change the counts.

*Rationale:* Individuals that are always treated alike multiply the operators and the states (every permutation), and every learned rule tests each of them. World-Conventions L7-027: missionaries and cannibals, 5 crossings instead of 21 and 529-576 decisions instead of 1,680-2,081.

*If violated:* Search over permutations of identical objects; large learned rules; slow or no solution.

*Example:*

```
(<bank> ^missionary-count 3 ^cannibal-count 3)
```

*See:* related L7-027

*Source:* JL, 29 Nov 2026 (World-Conventions review, Part 2): general form of L7-027

**L3-113** (Requirement, library: all programs, status: Accepted) — A set that augments another structure has a plural name, and its elements have the singular of that name: (&lt;s&gt; ^agents.agent &lt;a&gt;). When one element of the set is special, a separate attribute of the set points to it (^agents.self); it is not marked by a flag on the element.

*Rationale:* The names show what is a set and what is an element. A pointer to the special element is more efficient to match than a flag, which has to be tested on the elements of the set.

*If violated:* Readers and generators cannot tell a set from an element; rules that need the special element match every element of the set.

*Example:*

```
(<s> ^agents <as>)
(<as> ^agent <a1> <a2> ^self <a1>)
# not: (<a1> ^is-self true)
```

*See:* related L7-029; L7-030 (overrides this row)

*Source:* THOR-Soar docs/Soar Conventions-1-20-2024.docx (Laird & Jones), section 2.3 (Sets); JL, 31 Dec 2026

### Goal/desired representation

**L3-024** (Requirement, library: all programs, status: Accepted, formerly GOL-012) — The goal is a structure on the state, created at initialization, and success is recognized by comparing it with the current state; the goal is not hard-coded in a rule.

*Rationale:* New problems can be posed by changing working memory, and the desired state can guide search.

*If violated:* Goal changes require editing rules

*Example:*

```
(<s> ^desired.jug <k>)
(<k> ^volume 3 ^contents 1)
```

*Source:* Tutorial Part 1, 1.4.10 Desired State Recognition; Tutorial Part 4, 3. Initial State Creation: Initialize-mac

**L3-025** (Requirement, library: all programs, status: Accepted, formerly GOL-015) — A losing or failure state is recognized by a separate i-supported rule that marks the state (^failure &lt;desireds&gt;). Operator proposals may also encode failure avoidance when that knowledge is available, but it rarely is, so the failure mark is the general mechanism.

*Rationale:* An i-supported mark retracts automatically when the state is no longer a failure. Failure knowledge in a proposal is correct only where it is known in advance, and it moves problem knowledge into the problem space.

*If violated:* Failures that are not recognized, or problem-space legality mixed with failure knowledge

*Example:*

```
(<bank> ^missionaries { <n> > 0 } ^cannibals > <n>) --> (<s> ^failure <d>)
```

*Source:* Tutorial Part 4, 1. Missionaries and Cannibals Definition; Tutorial Part 4, 9. Search Control: Undoing the Last Operator

**L3-110** (Requirement, library: all programs, status: Accepted) — A goal over several objects is given as one part per object, and a rule recognizes each part that is met with a positive structure (an elaborated attribute on the object, such as ^placed true). Unmet parts are also tested by a positive structure, not as the absence of a met one. Where the situation has a different value, the positive structure is a test of that value. Exceptions for marks made by a library are in L8-035.

*Rationale:* Progress can then be counted part by part, which search control and evaluation can use; a single goal test is 0 or 1. Positive tests keep their reasons in learned rules, where a negated test is dropped (L3-100).

*If violated:* Uninformed search to the full solution depth; over-general learned rules from negated goal tests.

*Example:*

```
(<d> ^object <o>) (<o> ^object-handle b4 ^sorted true)
```

*See:* related L8-032; L8-020; L8-035

*Source:* JL, 29 Nov 2026 (World-Conventions review, Part 2): general form of L8-032, L8-020

### Operator WM representation

**L3-026** (Requirement, library: all programs, status: Accepted, formerly OPR-012) — Put on the operator any information that later selection rules need to compare it (e.g. the content of the target cell), so search control need not re-derive it.

*Rationale:* Simpler selection rules that test only the proposed operators.

*If violated:* Complex selection rules that rematch the state

*Example:*

```
(<o> ^name move ^direction <dir> ^content <content>)
```

*Source:* Tutorial Part 2, 2.6.1 Move Operator Proposal

**L3-027** (Requirement, library: all programs, status: Accepted, formerly OPR-013) — Where practical, make the operator representation describe the change it makes (for example entity type as attribute and count as value), so that a general application rule can apply all instances. The operator carries every count, zeros included, and the application rule tests them all (L3-075). Correctness comes before fewer rules: when one general rule would leave untested something that distinguishes two instances, write more rules.

*Rationale:* General application rules replace many operator-specific ones, but a count that is missing from the operator, or that no rule tests, is missing from the chunks too, and an over-general chunk can reject a correct operator (L3-075).

*If violated:* Many near-duplicate application rules; or, with a count left out, an over-general chunk rejects an operator on the solution path

*Example:*

```
(<o> ^name move-mac-boat ^bank <b> ^missionaries 0 ^cannibals 1 ^boat 1)
```

*See:* related L3-075; L3-030

*Source:* Tutorial Part 1, 1.3 Building a Simple Hello-World Agent Using an Operator; Tutorial Part 4, 4. Operator Proposal; Tutorial Part 4, 5. Operator Application

**L3-028** (Requirement, library: all programs, status: Accepted, formerly OPR-014) — In programs that do not use agent-world (agent-world writes commands from its output map, L10-018), for operators that perform external actions, place the output commands on the operator under an ^actions object (^actions.&lt;command&gt;.&lt;param&gt; &lt;value&gt;), so generic rules can copy them to the output-link.

*Rationale:* A single generic rule then performs output for every operator without copying unrelated operator augmentations.

*If violated:* Need for per-operator output rules

*Example:*

```
(<o> ^name jump ^actions.jump.direction <dir>)
```

*See:* related L10-018

*Source:* Tutorial Part 2, 2.8.3 Simplified Operators; Tutorial Part 3, 2. Simple Wandering Tank

**L3-029** (Requirement, library: all programs, status: Accepted, formerly OPR-015) — Each action in the world is performed by a new operator instance. One selected operator must not be expected to perform repeated actions.

*Rationale:* Each instance is selected and applied once; repetition comes from re-proposal.

*If violated:* Agent acts once and then reaches an impasse

*Source:* Tutorial Part 2, 2.3.1 Operator Selection: Multiple Instances

**L3-030** (Requirement, library: all programs, status: Accepted, formerly OPR-016) — A parameter that ranges over a small set of constants (for example move 1 or 2 missionaries) gives one operator per value, with the value as a constant on the operator. Write one proposal rule per value, or one rule that proposes the fixed set when the operators differ only in that constant and have the same conditions (L3-040). When the values need different conditions (moving 2 needs at least 2 there), write one rule per value. Application rules read the value from the operator and test every parameter, zero values included (L3-075).

*Rationale:* Operator instances are distinguishable for preferences, chunking and RL.

*If violated:* Instances indistinguishable; or, with one rule for values that need different conditions, illegal operators are proposed

*See:* related L3-075; L3-040; L3-027

*Source:* Missionaries & Cannibals family (agentgen, 6 Nov 2026)

### Rule: state elaboration

**L3-031** (Requirement, library: all programs, status: Accepted, formerly ELB-011) — A feature that is entailed by core state features (a jug's free space) may be an i-supported elaboration, so that operator applications change only the core features, provided that both its presence and its absence are computed by rules and those rules use no local negations (negations over structure in a substate such as a look-ahead state). A feature that cannot be computed that way is maintained by the operator applications that change it.

*Rationale:* Elaborations retract and re-derive automatically, which simplifies operator encoding. A rule that tests the absence of structure leaves a local negation out of any chunk built from it, so the chunk is over-general.

*If violated:* Application rules that must maintain every derived feature by hand; or chunks that are over-general because a derived feature is computed with a local negation.

*See:* related L3-100

*Source:* Manual §2.1.9, p.12; Tutorial Part 1, 1.4.5 Water Jug State Elaboration; Tutorial Part 1, 1.4.13 Summary of Problem Formulation in Soar; JL review 18 Nov 2026

### Rule: operator proposal

**L3-032** (Requirement, library: all programs, status: Accepted, formerly OPR-017) — An operator that is carried out by suboperators which change what its proposal tests is proposed through a relevance elaboration (^&lt;op&gt;-relevant), so that the same operator stays selected while its substate works. The relevance elaboration is an i-supported rule on the state that tests the situations in which the operator is relevant, including the intermediate situations its suboperators create (for example, the jug is not full, or is full and still held), and creates ^&lt;op&gt;-relevant with the object the operator applies to; the proposal rule tests ^&lt;op&gt;-relevant in place of the conditions the suboperators change.

*Rationale:* Otherwise each result retracts the proposal, a new operator is made, and the substate ends and is rebuilt.

*If violated:* Hierarchical operator re-proposed after every sub-operator result

*Source:* Small families (agentgen, 6 Nov 2026)

**L3-033** (Requirement, library: all programs, status: Accepted, formerly PRO-004) — An operator proposal should test WMEs that the operator's application (or its effect on input) changes, so that the proposal retracts after the application and a new decision follows.

*Rationale:* An operator stays selected while its acceptable preference remains and no better candidate appears.

*If violated:* Operator no-change impasse after the operator has effectively applied.

*Example:*

```
(state <s> ^io.input-link.eater <e>) (<e> ^x <x> ^y <y>)
```

*Source:* Manual §2.5, p.25; §2.7.1, p.28; §2.7.7, p.35; Tutorial Part 1, 1.4.8 Operator Application; Tutorial Part 2, 2.3.1 Operator Selection: Multiple Instances; Tutorial Part 4, 5. Operator Application

**L3-034** (Requirement, library: all programs, status: Accepted, formerly PRO-007) — An operator whose application would leave the state unchanged (for example filling a full jug) must not be proposed.

*Rationale:* If application changes nothing, the proposal never retracts and the operator never terminates.

*If violated:* Operator no-change impasse / stuck operator

*Example:*

```
(<j> ^empty > 0)
```

*Source:* Tutorial Part 1, 1.4.7 Water Jug Operator Proposals

**L3-035** (Requirement, library: all programs, status: Accepted, formerly PRO-010) — To exclude an option, a proposal does not test the absence of a record (-^last-direction &lt;dir&gt;): the negated test is dropped from chunks learned in a substate, such as a look-ahead, and the chunk is over-general (L3-062). The record always exists (it is initialized, for example ^last-direction none) and the proposal tests the presence of a record with a different value (^last-direction &lt;&gt; &lt;dir&gt;).

*Rationale:* A negated test on state structure is a local negation in a substate and is left out of the chunk. A presence test is a positive condition that chunking keeps, but it fails when no record exists yet, so the record must exist from the first decision.

*If violated:* Over-general chunks from look-ahead; or, if the record is not initialized, the operator is never proposed in the initial situation.

*Example:*

```
(state <s> ^directions <d> ^last-direction <> <o-dir>) (<d> ^value <dir> ^opposite <o-dir>)
# initialization: (<s> ^last-direction none)
```

*Source:* Tutorial Part 2, 2.7.3 Advanced Move Operator Proposal

**L3-036** (Requirement, library: all programs, status: Accepted, formerly PRO-015) — A proposal's conditions state when the operator is relevant to the situation. Relevance is a design decision and may come from the goal, so an operator can be proposed before its preconditions hold.

*Rationale:* Soar programs are organised implicitly by problem spaces via proposal conditions.

*If violated:* Irrelevant operators proposed, causing ties.

*Example:*

```
(state <s> ^problem-space blocks)
```

*Source:* Manual §2.1.10, p.12

**L3-037** (Requirement, library: all programs, status: Accepted, formerly PRO-016) — Always write the + for acceptable preferences in actions, even though it is implicit when no other preference is given for that operator.

*Rationale:* Makes the semantics explicit; a non-acceptable preference alone does not imply acceptable.

*If violated:* An operator given only (&gt; ) is never selected.

*Example:*

```
(<s> ^operator <o> + >)
```

*Source:* Manual §3.3.6.4-3.3.6.5, p.69-70

**L3-038** (Requirement, library: all programs, status: Accepted, formerly PRO-017) — Precondition style: an operator is proposed if and only if its preconditions are satisfied; whether it should be chosen is left to selection knowledge. This is not the means-ends analysis (MEA) style, in which an operator is proposed when it is relevant to the goal even if its preconditions are not satisfied, and an operator no-change impasse sets up subgoals to achieve them.

*Rationale:* Separating problem-space knowledge from search control is a design goal of Soar.

*If violated:* Proposal rules tangled with heuristics

*Source:* Tutorial Part 1, 1.4.1. Water Jug; Tutorial Part 1, 1.4.7 Water Jug Operator Proposals

**L3-039** (Requirement, library: all programs, status: Accepted, formerly PRO-019) — Add an indifferent preference (+ =) to proposals only when the order in which the competing operators are chosen does not matter, for example when the operators are monotonic (each only adds to the state and none blocks or undoes another, so every order reaches the same result); not as a default way to avoid ties. Agents converted to RL leave it out (L3-083). Monotonic operators (L15-027) are such a case; the library makes them indifferent.

*Rationale:* Indifference asserts knowledge that the options are equivalent; ties are the signal that more problem solving (e.g. look-ahead) is needed.

*If violated:* Random choices where deliberation was needed; planning never invoked

*Example:*

```
(<s> ^operator <o> + =)
```

*See:* related L15-027

*Source:* Tutorial Part 5, 1. The Water Jug Problem; Tutorial Part 1, 1.4.7 Water Jug Operator Proposals; Tutorial Part 2, 2.4 Move-To-Food Operator

**L3-040** (Requirement, library: all programs, status: Accepted, formerly PRO-020) — Do not propose two operators in a single rule. Exception: one rule may propose a fixed set of operators that differ only in a constant parameter (for example move with direction -1 and move with direction 1).

*Rationale:* One operator per proposal rule keeps rules separate and easy to debug.

*If violated:* Coupled operators; hard debugging

*Source:* Tutorial Part 3, 7.2 Final Thoughts

**L3-041** (Requirement, library: all programs, status: Accepted, formerly PRO-023) — Means-ends style: an operator is proposed when it can achieve part of the desired state, whether or not its preconditions hold. Unmet preconditions are achieved in its operator no-change substate before it applies.

*Rationale:* Means-ends analysis: the goal, not the current state alone, determines relevance.

*Source:* Decided 6 Nov 2026 (JL)

**L3-042** (Requirement, library: all programs, status: Accepted, formerly PRO-024) — In either style, proposals may be further restricted by heuristic conditions that exclude operators that are applicable or goal-relevant but not useful in the situation.

*Rationale:* Efficiency; heuristic knowledge in proposals.

*Source:* Decided 6 Nov 2026 (JL)

**L3-106** (Requirement, library: all programs, status: Accepted) — A proposal rule has exactly one instantiation per operator it proposes. When it tests several values of one multi-valued attribute in the same role, it orders them by a value that differs between them (^value &gt; &lt;v1&gt;, or a numeric index); &lt;&gt; alone gives one instantiation for each ordering. If the values have nothing that tells them apart, the program supplies something.

*Rationale:* Each instantiation creates a new operator: k symmetric bindings give k! duplicates, every pairwise preference rule multiplies the cost, and in look-ahead this repeats in every evaluated state.

*If violated:* Duplicate operators; preference rules fire combinatorially (World-Conventions L9-026: KenKen 6-2, about 10,000 firings of one rule).

*Example:*

```
(<s> ^cand <x1> ^cand { <x2> <> <x1> }) (<x1> ^value <v1>) (<x2> ^value > <v1>)
```

*See:* related L9-026

*Source:* JL, 29 Nov 2026 (World-Conventions review, Part 2): general form of L9-026

**L3-107** (Requirement, library: all programs, status: Accepted) — Two proposal rules do not propose the same operator with the same parameters in the same state: combine them into one proposal, or give such duplicates an indifferent preference.

*Rationale:* Duplicates across rules inflate the operator set as duplicates within one rule do (L3-106).

*If violated:* Duplicate operators; preference and look-ahead costs multiply.

*See:* related L3-106; L9-027

*Source:* JL, 29 Nov 2026 (World-Conventions review, Part 2): general form of L9-027

**L3-111** (Requirement, library: all programs, status: Accepted) — When a task is a set of slots that are each filled once and whose fills commute (every order reaches the same states, each fill is legal when made, and no state on the way loses), the fill operators are proposed only for the first unfilled slot, in one fixed order.

*Rationale:* Search over every order of k commuting fills repeats the same work up to k! times. A fixed order removes the duplicate orderings and loses no solution; it is not a preference among fills and changes no evaluation.

*If violated:* World-Conventions L21-001: KenKen 459-473 decisions on seeds 1-3 without the order, 73-81 with it.

*See:* related L21-001

*Source:* JL, 29 Nov 2026 (World-Conventions review, Part 2): general form of L21-001

### Rule: operator elaboration

**L3-043** (Requirement, library: all programs, status: Accepted, formerly OEL-004) — In programs that do not use agent-world (agent-world writes commands from its output map, L10-018), issue reflex-like commands (e.g. shields on/off) by adding them to the ^actions of whatever operator is selected, not by writing directly to the output-link from a non-operator rule.

*Rationale:* Direct writes produce output early and can preempt other output in environments that run the agent until output appears.

*If violated:* Output generated before the real action is ready

*Example:*

```
sp {elaborate*shields-on (state <s> ^operator.actions <a> ^io.input-link <il>) (<il> ^incoming.<dir> yes ^shield-status off) --> (<a> ^shields.switch on)}
```

*See:* related L10-018

*Source:* Tutorial Part 3, 4.8 Shield Control Rules

### Rule: operator evaluation/selection

**L3-044** (Requirement, library: all programs, status: Accepted, formerly EVA-016) — Use require (!) rather than best (&gt;) when an operator must be selected, because a candidate that is better than a best candidate wins over it.

*Rationale:* BetterWorseFilter runs before BestFilter.

*If violated:* A best operator unexpectedly loses to a better preference.

*Source:* Manual §2.4.1, p.20

**L3-045** (Requirement, library: all programs, status: Accepted, formerly EVA-017) — Use a worst (&lt;) preference as a default: a worst operator is chosen only when there are no non-worst alternatives.

*Rationale:* WorstFilter removes worst candidates unless all are worst.

*Example:*

```
(<s> ^operator <o> <)
```

*Source:* Manual §2.4.1, p.20

**L3-046** (Requirement, library: all programs, status: Accepted, formerly EVA-018) — Use a reject preference when an operator must not be selected in the current situation even if nothing else is available; use a worst preference when it may be selected but only if nothing better exists.

*Rationale:* Reject removes the option entirely, while worst only orders it last.

*If violated:* Agent stuck (reject) or does pointless actions (worst)

*Example:*

```
(<s> ^operator <o> -)  vs  (<s> ^operator <o> <)
```

*Source:* Tutorial Part 2, 2.7.4 Advanced Move Operator Selection; Tutorial Part 2, 2.6.4 Summary of Preferences

**L3-047** (Requirement, library: all programs, status: Accepted, formerly EVA-019) — Use a worst preference to avoid immediately undoing the previous operator (matching the proposed operator against the ^last-operator record on the world's memory object, L3-021).

*Rationale:* A cheap heuristic that shortens undirected search.

*If violated:* Wasted inverse operator applications

*Example:*

```
(<o> ^name fill ^fill-jug <i>) (<lo> ^name empty ^empty-jug <i>) --> (<s> ^operator <o> <)
```

*Source:* Tutorial Part 1, 1.4.11 Search Control; Tutorial Part 4, 9. Search Control: Undoing the Last Operator

**L3-048** (Requirement, library: all programs, status: Accepted, formerly EVA-021) — In look-ahead, reject an operator that undoes the previous operator (matching the proposed operator against the ^last-operator record on the world's memory object, L3-021).

*Rationale:* An operator that undoes the previous one returns to the previous state, so evaluating it adds nothing; a reject removes it from the look-ahead search.

*If violated:* Look-ahead spends decisions evaluating operators that return to the previous state

*Source:* Tutorial Part 5, 2.1.6 Remove last-operator rules; Tutorial Part 5, 1.4.4 Evaluating the result

**L3-102** (Choice, library: all programs, status: Accepted) — Set the policy for choosing among indifferent operators explicitly with decide indifferent-selection and the policy's name (--epsilon-greedy, --boltzmann, --softmax, --first, --last); the default is softmax. A one-letter option with no value only reports a setting: decide indifferent-selection -e prints epsilon and leaves the policy unchanged. Use epsilon-greedy or Boltzmann with a low temperature when numeric preferences (expected values, RL values) should steer the choice.

*Rationale:* Under softmax, numeric preferences that differ by small amounts give nearly equal probabilities, so learned or estimated values hardly change the choice.

*If violated:* The agent chooses almost at random among operators whose values differ (eight-puzzle-expected-value solved only by luck until library v2.45).

*Example:* decide indifferent-selection --epsilon-greedy (epsilon 0.1 by default; decide indifferent-selection --epsilon 0.05 changes it)

*See:* related L6-009, L14-035

*Source:* Soar 9.6 decide command; Soar-library CHANGES.md v2.45; to-do row 2 (20 Nov 2026)

### Rule: operator application

**L3-049** (Requirement, library: all programs, status: Accepted, formerly APP-021) — Prefer modifying the attributes of existing state objects in application rules over deleting and recreating whole objects.

*Rationale:* Fewer working-memory changes and a more natural model (the jug is the same jug); two-level state copying supports look-ahead.

*If violated:* More WM churn; unnatural representation

*Source:* Tutorial Part 1, 1.4.8 Operator Application; Tutorial Part 5, 1.4.1 Creating the Initial State

**L3-050** (Requirement, library: all programs, status: Accepted, formerly APP-022) — When several application rules are needed for one operator (e.g. different situations for pour), make their conditions mutually exclusive.

*Rationale:* Only the rule matching the situation should fire.

*If violated:* Conflicting changes applied together

*Example:* ^contents { &lt;= &lt;jempty&gt; &lt;icon&gt; } vs ^contents { &lt;icon&gt; &gt; &lt;jempty&gt; }

*Source:* Tutorial Part 1, 1.4.8 Operator Application

**L3-051** (Requirement, library: all programs, status: Accepted, formerly APP-025) — An attribute should be maintained either by elaborations (i-support) or by operator applications (o-support), not both.

*Rationale:* Mixed support makes values reappear or vanish unexpectedly.

*If violated:* Values reappear after removal, or disappear

*See:* related L3-031; L1-012; L14-043

*Source:* Consolidation review (gap); Manual §2.3.3

**L3-052** (Requirement, library: all programs, status: Accepted, formerly APP-026) — Every attribute that an operator changes gets a value when its object is created, wherever possible (for example none, 0 or false), so that the rule of L2-010 always has a value to replace. When an attribute can't be given a starting value, a separate application rule adds the value when none exists (it tests -^attr). Use such a rule only where nothing is learned through it, for example a rule that fires only in the real world: in a substate such as look-ahead, chunking drops the -^attr test and the chunk is over-general (L3-062).

*Rationale:* L2-010's rule needs an old value to match; without one it does not fire. A starting value removes the need to test for absence, which chunks do not keep (L3-035).

*If violated:* An attribute that starts with no value is never set; or, with a -^attr rule in look-ahead, over-general chunks.

*Example:*

```
# when the object is created: (<s> ^attr none)
# only where nothing is learned through it:
(state <s> ^operator <o>) (<o> ^name set ^value <v>)
-(<s> ^attr)
--> (<s> ^attr <v>)
```

*See:* related L2-010; L3-035; L3-062

*Source:* Decided 6 Nov 2026 (JL)

### Rule: monitoring/output

**L3-053** (Requirement, library: all programs, status: Accepted, formerly MON-002) — (halt) is used only when the run must end for good. (interrupt) stops the run so that it can be examined and resumed: for debugging, and in the library when an error is detected (more than 10 desireds, L8-004; an operator-conflict impasse; an external action that reports an error, L10-016). From v2.50 an external action error without ^events interrupts only with ^flags.output-error interrupt (L10-019).

*Rationale:* Halt terminates the run irreversibly.

*If violated:* Agent cannot be continued.

*See:* related L10-019

*Source:* Manual §3.3.6.6, p.71

**L3-054** (Requirement, library: all programs, status: Accepted, formerly MON-003) — Avoid the (wait) RHS function.

*Rationale:* The manual discourages it; it sleeps the Soar thread.

*If violated:* Slow or stalled agent.

*Source:* Manual §3.3.6.6, p.72

**L3-055** (Requirement, library: all programs, status: Accepted, formerly MON-004) — write, crlf and log are for simple text output; extensive text input and output goes through SML.

*Rationale:* RHS text functions are minimal debugging output.

*Example:*

```
(write (crlf) |Moving | <n>)
```

*Source:* Manual §3.3.6.6, p.72

**L3-056** (Requirement, library: all programs, status: Accepted, formerly MON-006) — Monitoring rules are separate from problem-solving rules: they test the state or the selected operator and only print. They fire in parallel with application and do not affect it.

*Rationale:* Printing the operator and state makes problem solving easy to follow without interfering with it.

*If violated:* Monitoring mixed into functional rules

*Example:*

```
sp {water-jug*monitor*operator-application*fill (state <s> ^name water-jug ^operator <o>) (<o> ^name fill ^fill-jug.volume <v>) --> (write | FILL(| <v> |)|)}
```

*Source:* Tutorial Part 1, 1.4.9 State and Operator Monitoring; Tutorial Part 2, 2.4.3 Shortcuts and Extensions

### Rule: impasse/substate handling

**L3-057** (Requirement, library: all programs, status: Accepted, formerly IMP-013) — An operator whose substate creates local o-supported structure should be implemented so that it is re-entrant: it resumes correctly after the goal dependency set regenerates its substate (L0-054). Soar does not guarantee this; it depends on how the substate is written.

*Rationale:* The GDS may remove and recreate the substate at any time.

*If violated:* Partial work repeated or corrupted after regeneration.

*Source:* Manual §2.7.9.2, p.40

**L3-058** (Requirement, library: all programs, status: Accepted, formerly IMP-020) — Impasses are a normal way to decompose problems and deliberate about selection, not necessarily a program error; impasses are required for chunking to learn.

*Rationale:* Substates are Soar's mechanism for hierarchical decomposition and learning.

*Source:* Manual §2.7.7, p.34

**L3-059** (Requirement, library: all programs, status: Accepted, formerly IMP-021) — Use (or adapt) the default productions for handling impasses rather than writing ad-hoc impasse handling from scratch.

*Rationale:* The default rules provide standard ways of resolving common impasses.

*Source:* Manual §3.4.1, p.85

**L3-060** (Requirement, library: all programs, status: Accepted, formerly SET-014) — In a program that does not use the library, when a state no-change should mean waiting rather than impassing (e.g. expert models waiting on the world), enable soar wait-snc so no substate is created. The library leaves wait-snc off: it has its own wait operator (L4-006) and stuck detection (L19-007).

*Rationale:* A wait state repeats the decision cycle without creating a substate.

*If violated:* Spurious substates while waiting.

*Example:* soar wait-snc on

*See:* related L4-006; L19-007

*Source:* Manual §9.1.1 soar wait-snc, p.190

### Substate representation

**L3-061** (Requirement, library: all programs, status: Accepted, formerly SUB-012) — Store features locally in the substate for local non-monotonic reasoning about the context (e.g. counting, projection/planning), accepting that the substate is removed when its context changes.

*Rationale:* Such reasoning is only valid relative to the current context.

*Source:* Manual §2.7.9.2, p.41

### Rule: results

**L3-062** (Requirement, library: all programs, status: Accepted, formerly RES-011) — A rule on the path to a result should not test the absence of local substate structure: the negation is dropped from the chunk or justification, which is then over-general (L0-091). Remedies: hold the tested data in the superstate, make it a result, or set chunk allow-local-negations off to reject such chunks. A result that depends on a rule not firing is the same case: an effect skipped for a zero parameter, or a depth-exceeded evaluation that rests on there being no failure or success. Remedies: a rule that tests the value (L3-075), or a ^quiescence t test on the rule that reports the result, so that no chunk is built (L0-094). A result that depends on a selection having been the only option is another such absence; the task makes the forced choice explicit with a count (L9-028).

*Rationale:* Only negated conditions on superstate WMEs are carried into justifications.

*If violated:* Over-general justification or chunk.

*Example:* -(&lt;s&gt; ^tried &lt;x&gt;) # local negation, dropped

*See:* related L3-075; L0-094; L16-043

*Source:* Manual §2.7.4, p.32; §4.5.2.1, p.104; §4.6.10, p.112; Manual §4 (EBC: local negations)

**L3-063** (Requirement, library: all programs, status: Accepted, formerly RES-012) — A previous result is tested or changed through a path from the superstate, not through a path local to the substate. Otherwise explanation-based chunking repairs the chunk with grounding conditions that can over-specialize it.

*Rationale:* EBC cannot know where in the superstate a result lives when it is reached via a local path.

*If violated:* Repaired, over-specialised chunks (shown in chunk stats).

*Source:* Manual §4.6.7, p.110-111; §4.5.3.6, p.107

**L3-064** (Requirement, library: all programs, status: Accepted, formerly RES-013) — When a result depends on the impasse itself, that is, on there being nothing more to come (for example a state no-change after every operator is exhausted), the rule that creates it tests ^quiescence t. The test signals that what is computed depends on the impasse having occurred; as a consequence no chunk is learned for that result (L0-094).

*Rationale:* Without the test, the chunk would leave out its dependence on the impasse and could fire where no impasse would have occurred.

*If violated:* Over-general chunk that fires in situations without the impasse.

*Example:*

```
(state <s> ^quiescence t)
```

*See:* related L0-094

*Source:* Manual §4.6.11, p.112-113; §4.6.17, p.118; Manual §3.4.1, p.85; §4.6.11, p.112

**L3-065** (Requirement, library: all programs, status: Accepted, formerly RES-015) — Semantic or episodic knowledge needed for a result should be retrieved in a higher state, not in the substate where learning occurs. When a rule is learned over a retrieval made in the substate, Soar traces back through the retrieval to its cue, for semantic and for episodic memory, so the learned rule tests the superstate knowledge that the cue was built from. It does not test what was recalled: the recalled structure is local to the substate, and a recalled value appears in the learned rule as a constant. Exceptions: L3-108 and L11-008 override this row. A result computed from what a retrieval in the substate returned (an action model, a stored value) is learned as usual; a result that stands for nothing having been found is not learned.

*Rationale:* The learned rule has no condition for the content of memory. It stays correct only as long as the same cue would recall the same answer. Semantic knowledge can be changed, new episodes can match the cue better, and activation can change which item is recalled. When the knowledge is retrieved in a higher state, the learned rule tests the recalled structure itself.

*If violated:* A learned rule keeps giving an answer after memory has changed.

*See:* related L3-108; L11-008 (these rows override this one)

*Source:* Manual §4.6.13, p.113-114; Soar kernel, instantiation.cpp (make_architectural_instantiation_for_memory_system)

**L3-066** (Requirement, library: all programs, status: Accepted, formerly RES-018) — Substate structures become results indirectly when their identifier becomes linked to a superstate through another result. This gives an approach for creating all of a result at once instead of incrementally: build the structure locally in the substate, then link it to the superstate last (e.g., build an operator's structure locally, then create its acceptable preference in the superstate).

*Rationale:* Linking makes the entire substructure results at once.

*If violated:* Superstate sees a partially constructed operator.

*Example:*

```
(<ss> ^operator <o> +)  # after <o> is complete
```

*Source:* Manual §2.7.3, p.31

### Semantic memory

**L3-067** (Requirement, library: all programs, status: Accepted, formerly SET-010) — Keep the semantic store in memory for most runs; if using a file database, leave lazy-commit on and set path and append before initialisation (changes take effect after --init).

*Rationale:* Disk-based stores are costly; storage parameters apply only after init.

*If violated:* Slow runs, or settings with no effect.

*Example:* smem --set database memory

*Source:* Manual §6.3.4, p.147; §6.5.2, p.153

**L3-068** (Requirement, library: all programs, status: Accepted, formerly SMM-011) — A rule that uses a semantic-memory retrieval tests ^result.success or ^result.failure, and the retrieved structure, before it acts on ^result.retrieved.

*Rationale:* Retrieval may fail and results arrive only after the command is processed.

*If violated:* Rules acting on missing or stale results.

*Example:*

```
(<s> ^smem.result.retrieved <r>)
```

*Source:* Manual §6.4.1-6.4.2, p.148-149; Tutorial Part 7, 4. Non-Cue-Based Retrieval; Tutorial Part 7, 5. Cue-Based Retrieval

**L3-069** (Requirement, library: all programs, status: Accepted, formerly SMM-017) — Use ^prohibit &lt;lti&gt; modifiers (repeatable) to exclude already-retrieved LTIs and iterate over all matches; use ^neg-query and ^math-query to constrain the cue.

*Rationale:* Ties among matching LTIs go to the most activated LTI.

*If violated:* Repeated retrieval of the same LTI.

*Example:*

```
(<cmd> ^query <q> ^prohibit <old>)
```

*Source:* Manual §6.4.2, p.149-150

**L3-070** (Requirement, library: all programs, status: Accepted, formerly SMM-018) — Use ^depth &lt;n&gt; with a retrieval only when necessary, since deep retrievals can be costly.

*Rationale:* Retrieves children recursively.

*If violated:* Slow retrievals.

*Example:*

```
(<cmd> ^query <q> ^depth 2)
```

*Source:* Manual §6.4.3, p.152-153

### Episodic memory

**L3-071** (Requirement, library: all programs, status: Accepted, formerly EPM-010) — Keep episodic cues small and avoid cues that relate to every episode or include multi-valued identifiers needing graph matching, since retrieval can be linear in episodes or combinatorial in literals.

*Rationale:* Cue-based search and graph match are the unbounded costs.

*If violated:* Very slow retrievals.

*Source:* Manual §7.4, p.161-162

**L3-072** (Requirement, library: all programs, status: Accepted, formerly EPM-011) — Propose an episodic query operator only when the command link is empty (-^epmem.command.&lt;cmd&gt;), and replace the previous command when issuing the next one (e.g. ^query with ^next).

*Rationale:* One command at a time; the agent maintains the command link.

*If violated:* Repeated or conflicting commands

*Example:*

```
(state <s> ^name epmem -^epmem.command.<cmd>)
```

*Source:* Tutorial Part 8, 4. Cue-Based Retrieval; Tutorial Part 8, 5. Temporal Progression

### Learning: chunking

**L3-073** (Requirement, library: all programs, status: Accepted, formerly CHK-018) — Learning should be off in a substate whose result depends on a probabilistic choice among numeric-indifferent operators, or on a random choice made because the agent had no knowledge to choose: no chunk summarizes that reasoning correctly. A random choice among operators that are indifferent without a value does not prevent learning: the preference says that any of them will do (L3-039). In look-ahead the library does this (selection-world): once a look-ahead state applies an operator picked in one of the first two ways, it has ^random-pick true, and nothing is learned from the results it returns; they are still used for the current decision. This covers a random continuation (L4-004) and a pick among operators marked (&lt;s&gt; ^numeric-indifferent-operator &lt;op&gt;). A rule cannot test a preference's value, so each library rule that gives tied operators a numeric-indifferent preference in look-ahead also marks them, and so does a task's rule in a task with look-ahead (in a rule of its own if the preference rule is an RL rule, which has the preference as its only action). Plain indifferent operators need no mark. If the rule that gives the plain preference tests ^quiescence t, because the operators are only equal in what the search could not find out (exhaustion-failure, no-evaluation; L5-024), nothing is learned after the pick either, since add-osk (L5-022) makes the preference part of what the result depends on. Not covered: a pick in a substate below the look-ahead state, such as one that achieves an operator's preconditions.

*Rationale:* A different random choice could produce a different result.

*If violated:* Incorrect chunks.

*Example:*

```
(dont-learn <s>) with chunk except
```

*Library rules:* selection-world\*apply\*look-ahead\*random-pick, \*random-continuation, selection-world\*elaborate\*look-ahead\*random-continuation\*initial; selection-world\*elaborate\*look-ahead\*chosen-by-knowledge\*no-operator, \*operator

*See:* related L4-004; L14-058; L22-003; L5-021; L15-027; L3-039; L5-022; L5-024

*Source:* Manual §4.6.9, p.111

**L3-074** (Requirement, library: all programs, status: Accepted, formerly CHK-019) — Substate rules should test only what is needed to produce the result: a chunk's conditions are exactly what the substate rules tested.

*Rationale:* Unneeded tests carry over into the learned rule.

*If violated:* Overly specific chunks

*Source:* Tutorial Part 5, 1.4.5 Chunking

**L3-075** (Requirement, library: all programs, status: Accepted, formerly CHK-021) — Application rules test every operator attribute that distinguishes one operator instance from another, including attributes whose value leaves the world unchanged (0, none, false). Apply a multi-part effect with one rule that tests all the parts and applies each, even when a part changes nothing (adding 0), not with one rule per part guarded by a test that the part is nonzero ({&lt;n&gt; &gt; 0}): a part that fires no rule is tested by nothing, so chunks learned from evaluations omit it.

*Rationale:* Chunking picks up only what the rules tested; untested distinguishing features yield overgeneral rejections. An effect that comes from a rule not firing is an absence, which chunking drops as it drops local negations (L3-062). gen3 missionaries-cannibals, 22 Nov 2026: the failure chunk for 'row 1 cannibal' carried no test of the missionary load and rejected 'row 1 missionary and 1 cannibal', which had never been evaluated; with one rule applying both loads the agent solves with chunk always in 418-443 decisions (11 moves).

*If violated:* Overgeneral chunk rejects an operator on the solution path

*Example:*

```
sp {missionaries-cannibals*apply*move-boat*people (state <s> ^operator <o> ^world.objects.object <from> <to>) (<o> ^name move-boat ^argument1.object-handle <fh> ^argument2.object-handle <th> ^missionaries <nm> ^cannibals <nc>) (<from> ^object-handle <fh> ^missionaries <fm> ^cannibals <fc>) (<to> ^object-handle <th> ^missionaries <tm> ^cannibals <tc>) --> (<from> ^missionaries <fm> - (- <fm> <nm>) ^cannibals <fc> - (- <fc> <nc>)) (<to> ^missionaries <tm> - (+ <tm> <nm>) ^cannibals <tc> - (+ <tc> <nc>))}. Not: one rule matching ^{<< missionaries cannibals >> <type>} {<n> > 0}, which tests nothing when a load is 0.
```

*See:* related L3-062; L3-030

*Source:* Tutorial Part 5, 2.2 Subtle chunking problem; gen3 experiment (22 Nov 2026)

**L3-076** (Requirement, library: all programs, status: Accepted, formerly CHK-022) — With chunking, exact evaluations (success, failure) are preferred to heuristic numeric evaluations that are only partly correct: a chunk captures the heuristic's errors too.

*Rationale:* Chunking is only as good as the problem solving it summarizes.

*If violated:* Learned rules embody heuristic mistakes; worse performance

*Source:* Tutorial Part 5, 2.3 Numeric Evaluations

**L3-077** (Requirement, library: all programs, status: Accepted, formerly CHK-026) — When several superstate structures can each produce the same local substate WME that a result depends on, put that WME on the superstate (make it a result) instead of in the substate, so that the learned rule creates one result (L0-099).

*Rationale:* The rule learned then produces one result regardless of how many rules create the WME.

*If violated:* Incorrect chunks from disjunctive context conflation.

*Source:* Soar manual (online, soargroup.github.io, 6 Oct 2026): 4.6.12 Disjunctive Context Conflation

**L3-078** (Requirement, library: all programs, status: Accepted, formerly SET-005) — Do not declare chunking singletons by hand: Soar 9.6.5 creates them automatically for string attributes (chunk automatically-create-singletons, on by default). Declare one with chunk singleton only where the automatic ones do not apply.

*Rationale:* Removes unnecessary generality and redundant conditions in chunks.

*If violated:* Redundant, over-general conditions in learned rules.

*Example:* chunk singleton state gripper identifier

*Source:* Manual §4.4.1, p.100; §4.7.3.2, p.120; §9.4.1, p.232; Soar online CLI reference, chunk (automatically-create-singletons); Soar 9.6.5 build 9.6.50

**L3-079** (Requirement, library: all programs, status: Accepted, formerly SET-007) — Use chunk stats and the explain mechanism (rather than backtracing traces) to diagnose repaired rules, local negations, and LTM-dependent chunks.

*Rationale:* Stats report potential generality and correctness issues directly.

*Example:* chunk stats

*Source:* Manual §4.7.3.1, p.120; §4.7.4, p.120-122

**L3-080** (Requirement, library: all programs, status: Accepted, formerly SET-015) — If chunking hits max-chunks, stop execution and investigate rather than continuing.

*Rationale:* The manual warns Soar cannot then guarantee consistency of its internal structures.

*If violated:* Inconsistent agent state.

*Source:* Manual §9.4.1.4 chunk max-chunks, p.235

**L3-099** (Requirement, library: all programs, status: Accepted) — A rule whose result can reach a chunk tests with $ (^attr $ &lt;v&gt;) a value that must stay a constant in the chunk, such as an object's name or handle, so that the chunk does not transfer to other objects. Until the Soar 9.6.50 defects are fixed: no $ inside a negated condition, and none inside a { } test that also holds a relational test.

*Rationale:* Chunking turns such values into variables and adds no inequality between them, so a chunk learned for one object can fire for another. Cost: chunks transfer only to the same named objects.

*If violated:* Over-general chunks. With $ in the excepted places, Soar reports "bad test type in hash_test ... cannot recover" (negated condition) or crashes when the rule loads ({ &lt;&gt; &lt;x&gt; $ &lt;h&gt; }).

*Example:*

```
(<b> ^object-handle $ <bh>) (<d> ^object-handle { <> <bh> <dh> })
```

*See:* related L11-005

*Source:* Generalized from World-Conventions L11-005 (20 Nov 2026); FINDING-chunking-overgeneral.md; soar-dollar-bugs.zip

**L3-100** (Requirement, library: all programs, status: Accepted) — A concept defined by the absence of structure (a block is clear, a container is empty) that a rule on the path to a chunk tests is kept as a maintained attribute or relation: created and removed by the operator applications that change it, and tested with positive conditions.

*Rationale:* A negation over substate structure is left out of the chunk (L0-091, L3-062), so the chunk is over-general; a maintained positive structure is kept.

*If violated:* Over-general chunks: with chunking on, look-ahead prefers longer or blocked paths.

*Example:*

```
(<w> ^clear <cd> - <nc>) in the move application, instead of an elaboration that tests -{(<w> ^on <r>) (<r> ^argument2 <o>)}
```

*See:* related L11-003

*Source:* Generalized from World-Conventions L11-003 (20 Nov 2026); FINDING-chunking-overgeneral.md

**L3-103** (Requirement, library: all programs, status: Accepted) — A state evaluation computed in look-ahead (an expected value, a numeric or symbolic value of the look-ahead state) whose result can be chunked tests structure that the evaluated operator creates or changes, not only structure the operator leaves as it was. Testing the whole relevant situation (for example where every block is) does this.

*Rationale:* Structure the operator leaves unchanged is copied from the state where the tie arose, so a chunk built only on it tests nothing about the operator and gives the same value to every tied operator; that the operator did not change the structure is not in the chunk.

*If violated:* Over-general chunks give unevaluated operators a value, the tie dissolves before they are evaluated, and the agent picks poor moves (blocks-world-look-ahead-state-eval world version: 25, 21 and 109 moves instead of 3, until 21 Nov 2026).

*Example:* Blocks world: 'C is not on the table, value 0' is true after B -&gt; C only because C was already on A; the chunk fired for C -&gt; table too. With tests of where A, B and C are, the moved block's new ^on is in the chunk.

*See:* related L3-100, L14-035

*Source:* blocks-world-look-ahead-state-eval (world-lean), 21 Nov 2026; Soar – To-do row 4

**L3-108** (Requirement, library: all programs, status: Accepted) — When a substate result stands for an unknown outcome because a semantic or episodic retrieval found nothing (for example a default evaluation), the rule that writes it tests ^quiescence t, so no chunk is learned from it (L0-094). Results computed from what a retrieval returned are learned as usual.

*Rationale:* What such a result depends on is the absence of a matching memory, which is not in working memory and can change as memory grows; a chunk would turn a one-time guess into a permanent evaluation. Testing the cue does not make the chunk correct.

*If violated:* World-Conventions L11-008: blocks-world-epmem with chunk always learns a default evaluation as a best preference and alternates two moves until the decision cap.

*Example:*

```
sp {task*model*unknown (state <s> ^operator <m> ^quiescence t) (<m> ^name model-unknown) ... --> (<ev> ^symbolic-value partial-success)}
```

*See:* related L3-064; L11-008; L3-065 (this row overrides it)

*Source:* JL, 29 Nov 2026 (World-Conventions review, Part 2): general form of L11-008

**L3-112** (Requirement, library: all programs, status: Accepted) — Known Soar kernel defects (Soar 9.6.50) that make learned rules wrong, each with a test case in Soar/bugs: (1) after init-soar, RL template instances bind one variable to two identifiers and never match (rl-template); (2) a learned rule is explained by the support a WME had when a rule matched it, though that support has since retracted and another instantiation now holds the WME (ebc-stale-support); (3) a rule learned through the firing of a rule learned just before it loses the inequality tests that reached the earlier rule from substate conditions (ebc-lost-constraints). Until they are fixed, an over-general or unusable learned rule is checked against them before the program's rules are rewritten.

*Rationale:* These are faults of the architecture, not of the program: rewriting the program does not remove them, and they can make correct rules look wrong.

*If violated:* Time spent rewriting correct rules; tasks recorded as learning failures for the wrong reason.

*See:* related L0-087; L11-010

*Source:* JL, 29 Nov 2026 (World-Conventions review, Part 2): general form of L11-010

### Learning: RL

**L3-081** (Requirement, library: all programs, status: Accepted, formerly RL-015) — For table-based RL write one RL rule per state-operator pair; more generally RL rules act as binary features of a linear Q-function approximation (e.g. tile coding), with the update divided equally among contributing rules.

*Rationale:* Rules matching an operator jointly define its Q-value.

*Source:* Manual §5.1, p.132-133; §5.3, p.135

**L3-082** (Requirement, library: all programs, status: Accepted, formerly RL-018) — RL rules can also be learned by chunking when the state is relational and cannot be enumerated; a chunk is an RL rule when it has RL rule form.

*Rationale:* RL rules are ordinary productions.

*Source:* Manual §5.4.3, p.141

**L3-083** (Requirement, library: all programs, status: Accepted, formerly RL-019) — When converting an agent to RL, take the indifferent preference out of the proposal rules, leaving only the acceptable preference, and supply values through separate RL rules.

*Rationale:* Keeps proposal (legality) separate from learned value.

*If violated:* Static indifference competes with learned values

*Example:*

```
(<s> ^operator <o> +)
```

*Source:* Tutorial Part 6, 2.1 RL Rules

**L3-084** (Requirement, library: all programs, status: Accepted, formerly RL-020) — Generate RL rules for an enumerable state-action space with gp (or scripting) rather than by hand or with rule templates; use rule templates only when rules cannot be enumerated in advance, since template-instance checking can become expensive in long runs.

*Rationale:* Full state-action coverage can require many rules.

*If violated:* Incomplete or error-prone hand enumeration

*Example:* gp {rl\*water-jug\*empty ... (&lt;op&gt; ^name empty ^empty-jug.volume [3 5]) ... --&gt; (&lt;s&gt; ^operator &lt;op&gt; = 0)}

*Source:* Tutorial Part 6, 2.1 RL Rules; Manual §5.4.1, p.139; Manual §5.4.2, p.141

**L3-085** (Requirement, library: all programs, status: Accepted, formerly RL-021) — Numeric-indifferent preferences from non-RL rules (rules outside the L0-100 format, such as a proposal that also creates = 0.5, or a rule with a computed value) should not be mixed with RL rules for the same operators unless that is intended: all numeric-indifferent values for an operator are combined, and only RL rules are updated.

*Rationale:* Fixed values bias or mask learned ones.

*If violated:* Learning appears not to work

*See:* related L0-100

*Source:* Consolidation review (gap); Manual §5.1

**L3-086** (Requirement, library: all programs, status: Accepted, formerly SET-002) — With RL, numeric-indifferent-mode should be left at sum (the default): an operator's Q-value is then the sum of the numeric-indifferent values of all RL rules that match it. Soar does not enforce this.

*Rationale:* RL updates assume the summed value.

*If violated:* Incorrect Q-values and updates.

*Example:* decide numeric-indifferent-mode --sum

*Source:* Manual §5.1, p.133 (fn. 2); §2.4.1, p.21

**L3-087** (Requirement, library: all programs, status: Accepted, formerly SET-009) — With GQ(lambda) learning policies, set the rl step-size-parameter small (e.g. 0.01).

*Rationale:* Secondary weights must change slowly to converge.

*If violated:* Poor convergence.

*Example:* rl --set step-size-parameter 0.01

*Source:* Manual §5.3.4, p.139

**L3-088** (Requirement, library: all programs, status: Accepted, formerly SET-017) — Enable RL with rl --set learning on and choose an exploration policy (e.g. indifferent-selection --epsilon-greedy), for instance in the project's load file.

*Rationale:* RL is off by default.

*If violated:* No learning

*Example:*

```
rl --set learning on
indifferent-selection --epsilon-greedy
```

*Source:* Tutorial Part 6, 1.2 Running the Left-Right Agent; Tutorial Part 6, 3. Further Exploration

**L3-101** (Choice, library: all programs, status: Accepted) — Use reinforcement learning only for tasks run over repeated episodes, where values learned in one episode help the next.

*Rationale:* RL learns across episodes; within a single problem it only adds rules and updates.

*If violated:* Extra cost with no benefit.

*See:* related L11-007

*Source:* Generalized from World-Conventions L11-007 (20 Nov 2026)

**L3-105** (Requirement, library: all programs, status: Accepted) — An episodic RL task ends each episode with (halt) in an operator application, not with (interrupt), so that the last operator of the episode receives the terminal reward (L0-114). Stops for errors may still interrupt (L3-053).

*Rationale:* Only halt makes the final RL update.

*If violated:* The move that ends the episode never learns the terminal reward.

*Example:*

```
sp {task*apply*goal-reached (state <s> ^operator.name goal-reached) --> (halt)}
```

*See:* related L0-114; L8-031

*Source:* JL, 29 Nov 2026 (World-Conventions review, Part 2): general form of L8-031

### Input/output link

**L3-089** (Requirement, library: all programs, status: Accepted, formerly IO-009) — Copy environment reward from the input-link to the reward-link with rules; the reward-link is not part of io and is not written by the environment.

*Rationale:* The environment writes only to the input-link.

*If violated:* No reward reaches RL.

*Example:*

```
(state <s> ^io.input-link.reward <v> ^reward-link <rl>) --> (<rl> ^reward.value <v>)
```

*Source:* Manual §5.2, p.134

**L3-090** (Requirement, library: all programs, status: Accepted, formerly IO-012) — Output commands are created by operator application rules, so that each command is an o-supported, deliberate action. Output functions run at the end of a cycle only if structure under the output-link changed.

*Rationale:* Actions are deliberate commitments made by operators.

*If violated:* Commands issued without deliberation, or retracted early

*Example:*

```
sp {apply*move-north (state <s> ^operator.name move-north ^io.output-link <out>) --> (<out> ^move.direction north)}
```

*Source:* Tutorial Part 2, 2.2.2 Soar Version; Tutorial Part 2, 2.3.2 Operator Application: Persistence; Manual §3.5.1, p.87; §3.5.2, p.88-89; §3.5.3, p.90

**L3-091** (Requirement, library: all programs, status: Accepted, formerly IO-016) — In programs that do not use agent-world (agent-world writes commands from its output map, L10-018), one generic application rule copies the selected operator's command to the output-link and another removes each command, by rejecting its link on the output-link, after the environment marks it ^status complete, so that an operator with an external action needs only a proposal rule.

*Rationale:* Removes duplicated per-operator output rules.

*If violated:* Many duplicated output rules

*Example:*

```
sp {io*elaborate*operator*remove-command (state <s> ^operator.actions ^io.output-link <out>) (<out> ^<att> <v>) (<v> ^status complete) --> (<out> ^<att> <v> -)}
```

*See:* related L10-018

*Source:* Tutorial Part 2, 2.8.3 Simplified Operators; Tutorial Part 3, 3.4 General Rule Summary

**L3-092** (Requirement, library: all programs, status: Accepted, formerly IO-019) — Interpreted input lands on the task state: elaborations that test ^io.input-link copy what the task needs onto the state (constants as they are, objects with fresh identifiers, L1-021). All other task rules test the state, never the input-link.

*Rationale:* One place holds the mapping; look-ahead and chunking see state structure, not the environment's.

*If violated:* Task rules tied to the environment's names; input aliasing; the task cannot be simulated in look-ahead.

*Example:*

```
(state <s> ^name io-guess ^io.input-link.turn <t>) --> (<s> ^turn <t>)
```

*Source:* Soar-Lean-Agents issue 5; Tasks/Reference/io-guess (15 Nov 2026)

**L3-093** (Requirement, library: all programs, status: Accepted, formerly IO-022) — In an environment that signals on the input-link that the task instance has ended (for example ^game-over true), an agent halts on that signal, by an operator application, and not on reaching its own goal. An agent that uses agent-world sets ^flag-override.run-mode environment-end and makes ^environment-ended true from the signal; the library then does this (L8-031). In an environment that sends no such signal, this row does not apply: L8-031 says how the run ends (by default, when the agent's goal is completed). The halting operator is proposed (with agent-world: ^environment-ended is made true) only once the agent's world holds every effect it has been told of: each opponent move reported, and the effect of each of its own commands that the environment has completed (no completed command without ^effect-applied), since the environment may report the end in the same input as the completion of the last move.

*Rationale:* The environment owns the task instance. In the task language Goal is terminal, so a goal reached before the environment's signal stops the agent too early.

*If violated:* The agent halts while the environment is mid-task-instance, or runs on after it ended.

*Example:*

```
(state <s> ^operator <o>) (<o> ^name stop) --> (halt)   with stop proposed on ^game-over true
```

*See:* related L8-031; L8-031

*Source:* Soar-Lean-Agents issue 5; Tasks/Reference/io-guess (15 Nov 2026)

### Settings/commands

**L3-094** (Requirement, library: all programs, status: Accepted, formerly SET-008) — With RL, the exploration policy is set explicitly (indifferent-selection: epsilon-greedy or boltzmann) and not left at the default softmax.

*Rationale:* Those policies are designed for RL; softmax is default only for backward compatibility.

*If violated:* Unsuitable exploration.

*Example:* decide indifferent-selection --epsilon-greedy

*Source:* Manual §5.3.3.1, p.138-139

**L3-095** (Requirement, library: all programs, status: Accepted, formerly SET-011) — An attribute that usually has many values at once is declared with production optimize-attribute, sized by its usual number of values (at least 2), before the productions that test it are loaded and before any chunk is learned, to help condition ordering. The declaration orders the conditions of rules loaded after it, chunks included; it never changes what a rule matches.

*Rationale:* Gives the reorderer hints about multi-attributes; has no effect on rules loaded before it. Chunks learned in look-ahead often test several values of one attribute at once; without a hint the reorderer assumes one value and can join those conditions before the tests that narrow them.

*If violated:* Slower matching in problematic cases; with learning, the partial matches of one chunk can exhaust memory (World-Conventions L11-009: Instant Insanity past 5.5 GB without the declarations, about 225 MB with them).

*Example:* production optimize-attribute thing 20

*See:* related L11-009 (generated declarations)

*Source:* Manual §9.2.3.8, p.213; L11-009 (JL, 29 Nov 2026)

**L3-096** (Requirement, library: all programs, status: Accepted, formerly SET-012) — A max-elaborations warning is treated as a sign of a fire-and-retract loop. The limit is raised only for a program that really needs that many elaboration cycles.

*Rationale:* When the limit is hit, Soar moves to the next phase without quiescence.

*If violated:* Decisions made before quiescence.

*Example:* soar max-elaborations 200

*Source:* Manual §9.1.1 soar max-elaborations, p.188

**L3-097** (Requirement, library: all programs, status: Accepted, formerly SET-013) — Substate depth is bounded with soar max-goal-depth. Unbounded depth usually comes from a defect that repeats state no-change impasses.

*Rationale:* Prevents infinite recursive subgoaling.

*If violated:* Runaway goal stack.

*Example:* soar max-goal-depth 100

*Source:* Manual §9.1.1 soar max-goal-depth, p.188

**L3-098** (Requirement, library: all programs, status: Accepted, formerly SET-018) — Debug with trace and inspection commands: run a full trace (watch 5) viewed collapsed, and use matches, preferences --names/--wmes, print --depth and print-stack to find why rules did or did not fire.

*Rationale:* These commands show what is about to fire, what created a preference, and why a condition failed.

*If violated:* Slow, guess-based debugging

*Example:*

```
matches propose*move-to-food
preferences I3 move --names
```

*Source:* Tutorial Part 1, 1.3.1 Hello World Operator: English Version; Tutorial Part 2, 2.5.3 Runtime Debugging Commands; Tutorial Part 3, 3.2 Impasses and State Creation

### Rule form

**L3-104** (Requirement, library: all programs, status: Accepted Evening 25 Nov 2026: in all generators (JL: release and regenerate everything). Rosie: 20 object tests left out in 8 logic puzzles (kakuro, color-ken-ken, ken-ken, killer-sudoku, shuffle, sujiko, suko, survo); WorldSpec: the three color-ken-ken group-sum rules; families: 87 rule files (relation tests with several values on one attribute now count too).) — A rule that binds an object as an argument of a relation it tests on the world, (&lt;w&gt; ^rel &lt;r&gt;) (&lt;r&gt; ^argument1 &lt;x&gt;), does not also test (&lt;w&gt; ^objects.&lt;type&gt; &lt;x&gt;) or (&lt;w&gt; ^objects.object &lt;x&gt;). The object test adds nothing to what the rule matches and only offers Soar's reorderer a join of the world's objects with one another. The generators leave such tests out: familygen (Prod.dropRedundantObjectTests), wg.py (drop_redundant_object_tests, used by worldgen, the Rosie generators and, through wg.finish, the English-world generators) and WorldSpec (the group-sum rules, paths A and B).

*Rationale:* The library copies relations into look-ahead worlds through the copy map (selection-world\*elaborate\*evaluate-operator\*default-state-copy-relation\*declared), so a relation's arguments are always objects of the world that holds the relation. The redundant test makes the rule's cost depend on condition order: in kenken drop-tuple, ^objects.object &lt;t&gt; &lt;x&gt; joined before ^in-tuple ranges over 392 x 392 objects.

*If violated:* KenKen families (kenken-6-1, 25 Nov 2026, chunk only): with the L11-009 declarations and the redundant tests, 18-20 s CPU per seed (1-2 s without the declarations) and kenken-6-4 not finishing in 300 s; with the tests left out, 4.0 s and every variant solves. Leaving the tests out alone changes no decision in any of the 67 family variants.

*Example:*

```
(<w> ^in-tuple <it>)
(<it> ^argument1 <x> ^argument2 <t>)
(<t> ^type tuple ^alive 1)
not: (<w> ^objects.object <t> <x> ^in-tuple <it>)
```

*Task supplies:* nothing (generated)

*Library rules:* None

*See:* related L3-095; L11-009; L7-010

*Source:* JL decision, 25 Nov 2026 (To-do row 44)

## L4 Default rules

Conventions set by the default rules of soar-base (loaded with the shared library).

### Naming and files

**L4-001** (Requirement, library: soar-base, status: Accepted, formerly L6-002; W-NAM-002; SYN-027) — Library (default) rules carry the :default flag; task rules do not.

*Rationale:* Distinguishes library from task knowledge (chunking treats :default rules specially, and traces can hide library rules).

*If violated:* library/task boundary unclear

*Source:* Default rules (all files); agent-world/elaborations/\*.soar (all rules flagged :default except three)

### Rule syntax/naming

**L4-002** (Requirement, library: soar-base, status: Accepted, formerly SYN-028) — Task rules do not reuse the names the default rules rely on: the operator name wait, the state attribute ^top-state, and the assignment of a substate's ^name from the superoperator.

*Rationale:* Collisions change default behaviour.

*If violated:* Default rules misfire

*Source:* Consolidation review (gap); default soar-base/simple.soar, elaborations/_all.soar

### State representation

**L4-003** (Requirement, library: soar-base, status: Accepted, formerly STA-007) — Every state has ^top-state, which points to the top state. Rules reach top-level structure through ^top-state, not through a chain of ^superstate. In a look-ahead state ^top-state is the look-ahead state itself (L7-009). In a program that uses agent-world, anything kept only on the real top state is reached through ^external-top-state (L6-014).

*Rationale:* Uniform access from any depth.

*If violated:* Long ^superstate chains

*Example:*

```
(state <s> ^top-state <ts>)
```

*See:* related L6-014; L7-009

*Source:* Default: elaborations/top-state.soar; selection/elaborations/top-state.soar

### Rule: operator evaluation/selection

**L4-005** (Choice, library: soar-base, status: Accepted, formerly EVA-012) — ^last-operator is not always maintained; this applies if an agent uses it. It is used most often to avoid undoing the last operator (L3-047, L3-048). When it is used, the memory object of L3-021 is created with the world and holds a record with ^name none, so that rules testing it match from the first decision (L3-035). One application rule per way an operator is applied replaces the record whenever an operator is applied (L2-010): the internal application (look-ahead, or a task with ^environment none) and the external one (when the environment reports the action complete).

*Rationale:* Without removal the memory object accumulates several records and comparisons match stale ones; without initialization rules that test it cannot match on the first decision. Each copied look-ahead world updates its own copy of the record.

*If violated:* Several ^last-operator values at once; rules that test it do not fire at the start; the real world's record is not updated when an action is applied by the environment

*See:* related L3-021; L3-047; L3-048

*Source:* Missionaries & Cannibals family (agentgen, 6 Nov 2026)

### Impasses

**L4-007** (Library definition, library: soar-base, status: Accepted, formerly IMP-012) — With the default rules (simple.soar), a constraint failure directly under the top state halts the agent.

*Rationale:* An unresolvable conflict at the top is fatal.

*Library rules:* soar-base\*apply\*default\*top-goal\*halt\*operator\*failure

*Source:* soar-base/simple.soar

### Rule: impasse/substate handling

**L4-006** (Library definition, library: soar-base, agent-world, status: Accepted, formerly IMP-011) — A wait operator is proposed with a worst preference in a state no-change substate (^attribute state ^choices none) when no wait is already selected, so that an idle agent waits in one substate and does not stack impasses. soar-base provides it (since 4 Dec 2026 the only proposal; agent-world's was removed, L9-025); it is not made in the first state no-change directly below an evaluate-operator state. agent-world adds its preferences (every other operator is better than wait; two waits are indifferent).

*Rationale:* Prevents runaway substate creation.

*Example:*

```
sp {top-state*propose*wait (state <s> ^attribute state ^choices none -^operator.name wait) --> (<s> ^operator <o> +) (<o> ^name wait)}
```

*Library rules:* soar-base\*propose\*top-ps\*wait; agent-world\*compare\*prefer\*other\*over\*wait, agent-world\*compare\*state-no-change\*wait\*indifferent

*Source:* Default: soar-base/simple.soar soar-base\*propose\*top-ps\*wait; Tutorial Part 3, 4.9 Wait Operator

### Substate representation

**L4-008** (Library definition, library: soar-base, status: Accepted, formerly SUB-005) — A substate created by an operator no-change impasse gets ^name equal to the ^name of the superstate's selected operator.

*Rationale:* Lets the operator's implementation be written as rules testing (state &lt;s&gt; ^name &lt;operator-name&gt;).

*If violated:* Rules for the operator's implementation never match

*Example:*

```
(state <s> ^superstate.operator.name <n>) --> (<s> ^name <n>)
```

*Source:* Default: elaborations/_all.soar soar-base\*elaborate\*state\*name; Tutorial Part 3, 3.3 Wander Operator Suboperators; Tutorial Part 3, 3.4 General Rule Summary

### Selection space

**L4-004** (Library definition, library: soar-base, selection-world, status: Accepted, formerly EVA-011) — With the default rules (simple.soar), an operator whose tie substate reaches a state no-change with nothing proposed gets indifferent and worst preferences; one whose conflict substate does gets rejected. In the world library the tie rule applies in real states (^real true) and, in look-ahead states (^real false), only when the task has no cost metric and does not optimize (^flags.cost-metric none, ^flags.optimize false): there the look-ahead goes on past the depth limit with a random choice. With a cost metric or optimize true, a look-ahead tie that cannot be resolved returns depth-exhaustion instead (iterative deepening). A look-ahead state that continues at random is marked (^random-continuation true); a failure found in it afterwards (partial-failure, exhaustion-failure, failure, prohibit-failure, constraint-failure) is passed back as random-path-failure (L16-047), since it shows only that one random path failed; a success (also partial-success, required-success, indifferent, and a numeric or expected value) is passed back and used for the current decision, but nothing is learned from it (L3-073): every rule that returns a result tests ^random-pick, which becomes true when the random operator is applied, by a rule that tests ^quiescence t. Both marks are false until then. The mark is kept on the look-ahead state itself (v2.49: the substate marks the tied operators as candidates, and the state records the random continuation when it applies one, with o-support; before, the mark was a justification and was lost), and a dead end reached after it (a state no-change with nothing proposed) is likewise random-path-failure, not failure (a preference against such evaluations was tried and dropped, 28 Nov 2026). The look-ahead state that continued at random and every no-change substate below it are marked ^random-path true (soar-base, v2.50), and a dead end or a failure in a means-ends substate below a random choice is treated like one in that state: random-path-failure, not a failure.

*Rationale:* Breaks ties and conflicts the agent has no knowledge for. In look-ahead, random continuation finds some plan quickly where any plan is acceptable; where cost matters it would charge a random path to the evaluated operator.

*Library rules:* soar-base\*compare\*default\*select\*indifferent-and-worst\*tied; selection-world\*compare\*default\*select\*indifferent-and-worst\*tied\*look-ahead\*no-cost; selection-world\*compare\*default\*select\*reject\*conflict (L14-025); selection-world\*elaborate\*look-ahead\*random-path, \*random-path\*substate; selection-world\*apply\*look-ahead\*random-continuation, selection-world\*elaborate\*look-ahead\*random-continuation\*initial

*See:* related L14-025; L3-073

*Source:* soar-base/simple.soar; selection-world/Impasse__Operator_Tie/Impasse__State_No-Change/elaborations.soar

### Input/output link

**L4-009** (Library definition, library: soar-base, status: Accepted, formerly IO-011) — A substate that issues input or output needs ^io. soar-base copies the superstate's ^io into no-change substates; agent-world copies it into every substate except selection states and states under evaluate-operator (L15-007).

*Rationale:* Operator implementations in substates can act directly.

*Example:*

```
sp {elaborate*state*io (state <s> ^superstate.io <io>) --> (<s> ^io <io>)}
```

*Source:* Default: soar-base/simple.soar soar-base\*elaborate\*default\*state\*io; Tutorial Part 3, 3.3 Wander Operator Suboperators; Tutorial Part 3, 3.4 General Rule Summary

## L5 Selection space (classic)

Conventions of the classic selection space that selection-world keeps.

### State representation

**L5-004** (Library definition, library: selection-world, status: Accepted, formerly STA-009) — A derived (i-supported) attribute is excluded from state copying, so that the copy derives it again and does not hold a stale value. Nothing in working memory identifies an attribute as i-supported to the rules, so the copy rules cannot find derived attributes themselves: the task must list them. Under the world conventions the exclusion list is ^dont-copy-object-attribute on the problem space (L14-026). A derived i-supported structure is avoided when testing for its absence would require local negated tests in the substate (L3-031, L3-035, L3-062).

*Rationale:* Copied derived values would be o-supported-like stale facts in the copy.

*If violated:* Stale derived values in look-ahead

*Example:*

```
(<p> ^dont-copy free)
```

*See:* related L3-031; L3-035; L3-062; L14-026

*Source:* Water Jug originals; default selection copy rules

**L5-025** (Requirement, library: selection-world, status: Accepted) — In look-ahead, state structure that no operator changes is shared with the original state, not copied: it is declared with ^one-level-attributes, not ^two-level-attributes (L5-006), so the look-ahead state holds the same identifier.

*Rationale:* Structure that is the same in every look-ahead state need not be copied; sharing saves the copy work in every evaluation (World-Conventions L7-028: Instant Insanity 384 to 134 s without learning, decisions unchanged).

*If violated:* Copy work in every look-ahead state; if an operator does change shared structure, look-ahead changes the real state.

*Example:*

```
(<p> ^one-level-attributes board-layout ^two-level-attributes tile)
```

*See:* related L5-006; L7-028

*Source:* JL, 29 Nov 2026 (World-Conventions review, Part 2): general form of L7-028

### Goal/desired representation

**L5-008** (Requirement, library: selection-world, status: Accepted, formerly GOL-002) — A state signals achievement of its goal with an elaboration (&lt;s&gt; ^success &lt;ds&gt;), or ^required-success or ^partial-success, where &lt;ds&gt; is the state's ^desireds. It signals failure with ^failure, ^partial-failure or ^prohibit-failure &lt;ds&gt;, and the loss of a two-player game with ^lose &lt;ds&gt; (L14-075). In look-ahead these replace halting. On the real top state only ^success (or ^required-success) and ^failure end the task (L19-001). L14-027 lists every evaluation value. The rules that recognize success, failure or a repeated state in look-ahead lie on the path to every evaluation chunk, so they test only positive structure (L3-100). A goal or dead end stated as 'every X is Y' or 'no X has Y' (all tiles in place, a cell with no candidate) is a maintained count, updated by the operator applications that change it and tested as a value (^tiles-in-place 8, ^cand-count 0), not a negated condition or negated conjunction.

*Rationale:* The library turns these state attributes into evaluations and preferences. gen3 experiment, 22-23 Nov 2026: three writers broke this (kenken failure as ^value 0 -^cand; eight-puzzle 'tray solved' as a negated conjunction; Tower of Hanoi repeated state as a negated conjunction); under chunk only each learned an over-general chunk and reached the decision cap (kenken: the failure chunk tested only 'some cell has value 0' and rejected every assign).

*If violated:* Look-ahead never sees success

*Example:*

```
(state <s> ^desired <d> ...) --> (<s> ^success <d>)
```

*See:* related L3-100; L3-062; L14-068; L9-028

*Source:* Default selection: selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-subgoal; Tutorial Part 5, 1.4.4 Evaluating the result; Tutorial Part 5, 2.1.3 Modify goal detection; Tutorial Part 5, 2.1.4 Modify failure detection

### Rule: state elaboration

**L5-013** (Requirement, library: selection-world, status: Accepted, formerly ELB-005) — Rules that evaluate a look-ahead state (success, failure, duplicate tests) test ^tried-tied-operator, so that they apply only after the evaluated operator has been applied in the evaluation state. For an operator applied by a sequence of rule firings, ^tried-tied-operator alone does not show that the application is complete; this is not a problem if a separate rule tests that the operator's preconditions are satisfied (^pre-conditions-satisfied, L9-007).

*Rationale:* Before that, the copy equals its parent and would be judged a duplicate.

*If violated:* Every look-ahead fails immediately

*Example:*

```
(state <s> ^tried-tied-operator <o> ...)
```

*See:* related L9-007

*Source:* Default selection: evaluate-operator\*elaborate\*state\*tried-tied-operator; Water Jug originals; Tutorial Part 5, 1.4.4 Evaluating the result; Tutorial Part 5, 2.3 Numeric Evaluations

### Rule: operator proposal

**L5-014** (Requirement, library: selection-world, status: Accepted, formerly PRO-005) — To have look-ahead decide among task operators, their proposals create only the acceptable preference: no indifferent or other preference that settles the choice. The operators then tie, and the tie impasse creates the selection substate.

*Rationale:* The selection space is entered only through a tie impasse.

*If violated:* Random selection; planning never invoked

*Example:*

```
(<s> ^operator <o> +)
```

*Source:* Tutorial Part 5, 1. The Water Jug Problem; Tutorial Part 5, 2.1 Conversion to Planning and Learning

**L5-015** (Library definition, library: selection-world, status: Accepted, formerly PRO-006) — In a selection state, evaluate-operator is proposed for each tied ^item that has no evaluation with ^value true, with ^super-operator &lt;item&gt;. It stays selected until its evaluation has a value.

*Rationale:* Exactly one evaluation is made per tied operator, and its order rarely matters.

*If violated:* Repeated or missing evaluations

*Example:*

```
(state <s> ^name selection ^item <i>) -{(<s> ^evaluation <e>) (<e> ^super-operator <i> ^value true)}
```

*See:* related L14-020

*Source:* Tutorial Part 5, 1.3 Selection Operator Proposal; selection-world/Impasse__Operator_Tie/evaluate-operator.soar (selection\*propose\*evaluate-operator)

### Rule: operator evaluation/selection

**L5-023** (Requirement, library: selection-world, status: Accepted) — In a task whose ties among operators go to look-ahead in the selection space, the program gives no best preference to operators that can tie with each other. It orders them with better/worse or indifferent preferences, or leaves the ordering to the look-ahead. A mark that gives best to every operator serving one desired (^preferred-desired, L15-002) counts as a best preference here.

*Rationale:* The selection space returns a success as a best preference, and a best preference cannot beat another best, so a best from the program hides the success the look-ahead finds.

*If violated:* The look-ahead finds a success but the tie stays and search goes deeper (World-Conventions L15-028: blocks world, 573 decisions and 11 real moves instead of 3).

*Example:*

```
(<s> ^operator <o1> > <o2>) for a move that puts a block in its goal place over one that does not, in place of (<s> ^operator <o1> >)
```

*See:* related L15-028; L15-002

*Source:* JL, 29 Nov 2026 (World-Conventions review, Part 2): general form of L15-028

### Rule: operator application

**L5-017** (Requirement, library: selection-world, status: Accepted, formerly APP-011) — An operator whose real effect comes from an external environment also has an internal application rule that applies it in the evaluation state, so that look-ahead can predict its effect (L10-007).

*Rationale:* In the look-ahead copy, nothing from the world changes the state.

*If violated:* Look-ahead state never changes; operator no-change

*Source:* Tutorial Part 5, 1.4.3 Applying the selected operator

### Rule: impasse/substate handling

**L5-018** (Library definition, library: selection-world, status: Accepted, formerly IMP-014) — In look-ahead, an evaluation state in which no operator can be selected ends the evaluation of the operator (L14-037 to L14-039). A constraint-failure impasse by itself gives exhaustion-failure (L14-037): the operator becomes worst, not rejected, and nothing is learned, because the conflicting preferences may come from a mistake in the control rules. Only a state marked ^constraint-failure gives constraint-failure, which rejects the operator (L14-066). Tasks do not add their own handlers for these cases.

*Rationale:* The library already turns them into failure evaluations.

*If violated:* Double handling

*See:* related L14-037; L14-066

*Source:* Default selection: selection-world\*apply\*evaluate-operator\*evaluation\*failure\*no-operators, \*constraint-failure

### Substate representation

**L5-019** (Library definition, library: selection-world, status: Accepted, formerly SUB-006) — A tie or conflict substate (^choices multiple) is named selection by a default rule. Its ^item values are the candidate operators. Selection-space rules test ^name selection, not the impasse type.

*Rationale:* All selection rules test ^name selection.

*Example:*

```
(state <s> ^name selection ^item <i>)
```

*Source:* Default selection: selection-world\*elaborate\*selection\*name\*selection; Tutorial Part 5, 1.2 Selection Initial State Creation

### Learning: chunking

**L5-021** (Choice, library: selection-world, status: Accepted, formerly SET-016) — Learning from look-ahead is the default: the library sets chunk only (soar-base/_settings.soar, library v2.46), so selection and evaluation results are chunked (force-learn, L14-046) and other substates (operator no-change subgoals, means-ends subgoaling) are not. A task turns learning off only for a stated reason, with chunk never in its own files and a comment giving the reason; a task that should also learn in other substates sets chunk always, or chunk all-except with dont-learn on the states that must not learn. add-osk stays on (L5-022). Rules on the path to look-ahead chunks follow the chunk-safety rows (L3-062, L3-075, L3-100, L5-008, L14-068); the library keeps depth-exceeded results (L16-043) and every result found after a random continuation or a pick among numeric-indifferent operators (L3-073, L4-004) out of chunks. An agent generated from English gets the setting from its English statement: a line 'Learning: do not learn from look-ahead. &lt;reason&gt;' (before any Search control section) is turned into chunk never and the reason by the generators (Rosie: tools/learning.py; WorldSpec: Task.learning, both paths A and B; English world agents: gen.py), so the setting reaches the Soar agent through the same path as the task.

*Rationale:* Learning what look-ahead found avoids repeating the search, within the episode and in later ones. gen3 agents written without chunking, after the chunk-safety fixes, chunk only vs none (decisions in episode 1, seeds 1-3; 22-23 Nov 2026): missionaries-cannibals 418-443 vs 4,999-6,476; eight-puzzle 603-727 vs 911-1,213; Tower of Hanoi 213-224 vs 333-374; blocks-world 29-120 vs 76-283; water-jug 183-338 vs 420-528; episode 2 7-130. chunk only gave the same results as chunk always for these agents (their only substates are selection and evaluation) and keeps learning out of task substates where results may rest on local reasoning. Before the chunk-safety fixes, chunking broke five of nine of these agents, so the default depends on those rows. (JL, 23 Nov 2026: the default lives in the library.)

*If violated:* Without the default, generated agents repeat every look-ahead search (several times more decisions) and nothing carries over to later episodes; with learning on but rules that are not chunk-safe, over-general chunks reject correct moves (gen3 missionaries-cannibals, kenken, eight-puzzle, Tower of Hanoi before their fixes).

*Example:*

```
chunk always
# or: chunk only, with force-learn on the selection states
# or: chunk all-except, with dont-learn on the other states
```

*See:* related L5-022; L14-046; L3-062; L3-075; L3-100; L5-008; L14-068; L16-043; L3-073

*Source:* Tutorial Part 5, 1.4.5 Chunking

**L5-022** (Requirement, library: soar-base, status: Accepted) — Whenever chunking is enabled (chunk always, chunk only or chunk all-except), chunk add-osk is on. The library sets it in its settings (soar-base/_settings.soar), so tasks need not; a task never turns it off. The library also sets chunk only as the default mode (L5-021).

*Rationale:* With add-osk off, a chunk learned from a substate leaves out the operator selection knowledge (the search-control preferences) that chose the substate operators leading to the result (L0-097). The chunk then fires where those preferences do not hold and is over-general. The setting has no effect while chunking is off, so the library can set it for every agent.

*If violated:* Over-general chunks from look-ahead and from means-ends subgoals.

*Example:*

```
# set by the library (soar-base/_settings.soar):
chunk add-osk on
```

*Task supplies:* nothing (the library sets it)

*Library rules:* soar-base/_settings.soar: chunk add-osk on

*See:* related L0-097; L5-021

*Source:* JL decision, 22 Nov 2026 (gen3 experiment: agents written from English task statements); library v2.46 candidate

**L5-024** (Requirement, library: selection-world, status: Accepted) — In the selection space, a result that reflects a limit of the search and not the task, such as a depth cut-off or the exhaustion of the alternatives, is created by rules that test ^quiescence t, so no chunk is learned from it (L0-094). Such a result still has a justification, which decides when it retracts. The dead-end failure and the depth-limit preferences therefore also wait for state grounding (L16-048), so they depend on the world version they were computed for and retract when it changes. achieved-max-depth's preferences do not test ^quiescence t: they are learned, and the chunk keeps the world's version stamp as a constant, so it matches only that version.

*Rationale:* Such a result depends on how far the search went, not on the task; a chunk would cache it as a real evaluation.

*If violated:* Learned rules that encode a cut-off or an exhausted search as a real evaluation.

*See:* related L3-064; L16-039; L14-045; L16-048

*Source:* JL, 29 Nov 2026 (World-Conventions review, Part 2): general form of L16-039, L14-045

## L6 Program organization

Library conventions for naming, files, flags and constants.

### Naming and files

**L6-001** (Requirement, library: all libraries, status: Accepted, formerly W-NAM-001) — A program loads the shared library by sourcing soar-library.soar from the library folder (pushd, source, popd), then its task rules. soar-library.soar loads soar-base, agent-world, selection-world and object-world, in that order (L6-019); Thor-Soar agents also source thor.soar.

*Rationale:* The conventions are implemented by the library, not by each task.

*If violated:* none of the bookkeeping (world, desireds counts, preconditions) exists

*Library rules:* all agent-world rules

*Source:* agent-world/_readme.soar; agent-world_source.soar

**L6-003** (Requirement, library: all libraries, status: Accepted, formerly W-NAM-003) — Rules that belong to a problem space test ^problem-space.name, not the state's ^name.

*Rationale:* Problem space determines which operators are available in a state.

*If violated:* no operators proposed

*Task supplies:* yes

*Library rules:* elaborations/problem-space.soar (requires ^problem-space)

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*Source:* Thor-Soar Agent Documentation (thor.txt) "Problem-space"

**L6-004** (Requirement, library: all libraries, status: Accepted, formerly W-NAM-004) — An operator attribute must not have the name of a state attribute the library uses, such as ^world, ^flags, ^type or ^failure: every operator attribute is copied onto the operator's no-change substate (L15-009). Soar/soar-library/state-attributes.md lists these names. The list is made from the library's rules by tools/state_attributes.py, and is made again for each release (Soar-library-dev/RELEASE-CHECKLIST.md). It also lists the names that the library itself uses on operators; an operator may have those, with the library's meaning.

*Rationale:* elaborate\*substate\*super-operator\*attributes copies all operator attributes blindly.

*If violated:* substate gets spurious multi-valued state attributes and library rules mis-match

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*Source:* agent-world/generic-operator/elaborations.soar:agent-world\*elaborate\*substate\*super-operator\*attributes

**L6-005** (Reserved, library: all libraries, status: Accepted, formerly W-NAM-005) — Task rules must not use the operator names reserved by the libraries: wait, smem-query, smem-retrieve, smem-store (soar-base); skip-wait, dispatch-agent-event-idle, stuck-wait, declare-stuck, fail-task, goal-completed, clean-up-topstate, initialize-agent-world, next-desireds, finish-future-event, fail-subgoal, implementation-completed, output-wait (agent-world); evaluate-operator, cutoff-search, exceed-depth, achieved-max-depth, decrement-remaining-operators, increment-current-evaluation-depth, init-current-evaluation-depth, init-remaining-operators, remove-evaluation, all-evaluations-failed, initialize-failure-evaluation, ground-init, ground-wme, ground-finish (selection-world); find-object, find-object-direct, failed-grounding, assume-successful-grounding (object-world). worldcheck checks the list; its copy is made from the library's rules by agentgen/tools/reserved_names.py, again for each release.

*Rationale:* Library rules key on these names.

*If violated:* library rules fire on task operators

*Task supplies:* yes

*English form:*

```
(no English: operator names in the English must not be: <the reserved names>; the generator renames a clashing one)
```

*Domain rationale:* Names the libraries use for their own operators.

*Source:* all files of this assignment

**L6-006** (Library definition, library: all libraries, status: Accepted, formerly W-NAM-006) — A library rule is named &lt;library&gt;\*&lt;function&gt;\*&lt;state-or-operator&gt;[\*detail], with the library name (soar-base, selection-world, agent-world, object-world) as prefix and function one of propose, apply, compare, elaborate.

*Source:* all files of this assignment

**L6-012** (Requirement, library: all libraries, status: Accepted) — A declaration on a problem space (^desired-property-achieved, ^desired-relation, ^desired-named-relation, ^grounding-relation, ^copy-relation, ^share-relation, ^dont-copy-object-attribute ...) is made in the same action that creates the problem space or gives it its name, not by a separate rule.

*Rationale:* A separate rule adds the declaration one elaboration cycle after the problem space appears, so every rule that depends on it fires one cycle late in each new substate.

*If violated:* Rules that read the declaration fire late in new substates; in Thor-Soar the achievement marks came one cycle late and three tests took another path (4 Dec 2026).

*Example:*

```
(<s> ^problem-space <ps>) (<ps> ^name thor-world ^desired-relation on in ^desired-holding-object true)
```

*Task supplies:* yes

*Library rules:* thor-soar/elaborations/problem-space.soar (thor-soar\*elaborate\*problem-space\*thor-world, \*operator-subgoal, \*operator-implementation)

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L8-034; L7-028; L14-007

*Source:* JL, 4 Dec 2026 (Thor-Soar conventions analysis; project doc claude/thor-soar-conventions-analysis-2026-12-04.md)

**L6-013** (Requirement, library: all libraries, status: Accepted) — What a task declares to the library goes on its problem space (L6-012): ^grounding-relation, ^desired-relation, ^desired-named-relation, ^desired-property-achieved, ^copy-relation and the like. Every state in which task operators are proposed has a problem space (L7-008), so the declaration is there in the real state, in operator substates and in look-ahead. New declarations are not put on the top state.

*Rationale:* A top-state attribute is not visible in look-ahead through ^top-state (L6-014).

*If violated:* A declaration is missed in look-ahead or in substates.

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L6-012; L6-014; L7-008

*Source:* JL, 4 Dec 2026 (object-world review; project doc claude/object-world-conventions-review-2026-12-04.md)

**L6-014** (Requirement, library: all libraries, status: Accepted) — A rule that reads something kept on the real top state (a task hook, ^constants of the top state, ^scene) reads it through ^external-top-state, never through ^top-state. Inside an evaluation ^top-state is the look-ahead state: soar-base does not pass ^top-state through evaluate-operator.

*Rationale:* ^top-state is the top of the current simulated context; ^external-top-state is always the real top state (L7-009).

*If violated:* The rule works in the real state and silently fails to match, or matches differently, in look-ahead.

*Example:* -(&lt;s&gt; ^external-top-state.grounding-task-placeholder-class &lt;class&gt;)

*See:* related L7-009; L6-013; L6-015

*Source:* JL, 4 Dec 2026 (object-world review; project doc claude/object-world-conventions-review-2026-12-04.md)

**L6-015** (Requirement, library: all libraries, status: Accepted) — A rule that must fire only in the real top state tests ^superstate nil. A rule that must fire on the top of the current context, real or look-ahead, tests ^top-state &lt;s&gt;: the real top state and every evaluate-operator state are their own ^top-state (L7-009), and no other state is. Use ^top-state &lt;s&gt; when the rule must act on the real world and on each look-ahead world alike (pending future events are cleared, and moved to now when their effect already holds, in both); use ^superstate nil when it must not fire in look-ahead.

*Rationale:* Says what is meant: the two tests differ only in look-ahead.

*If violated:* With ^top-state &lt;s&gt; where only the real top state is meant, the rule also fires in look-ahead states that have the structures it tests; with ^superstate nil where both are meant, look-ahead worlds keep events that never finish.

*Example:*

```
(state <s> ^superstate nil ^scene <scene>)   real top state only
(state <s> ^top-state <s> ^world <w>)   real top state and the top of each look-ahead
```

*Library rules:* ^superstate nil: object-world\*elaborate\*world-from-scene\*attended-object, \*attended-relation. ^top-state &lt;s&gt;: agent-world\*elaborate\*clear\*future-event, agent-world\*elaborate\*future-event\*unexpected-completion, agent-world\*compare\*finish-future-event\*past-completion\*best

*See:* related L6-014; L7-047

*Source:* JL, 4 Dec 2026 (object-world review; project doc claude/object-world-conventions-review-2026-12-04.md)

**L6-016** (Requirement, library: all libraries, status: Accepted) — A layer may extend an operator of a lower layer by adding application rules for it, named with the extending layer's prefix. It does not propose the operator again or change its preferences. Exception (v2.50): selection-world proposes agent-world's fail-subgoal in look-ahead states (selection-world\*propose\*fail-subgoal\*look-ahead), since only it knows ^random-path; agent-world's proposal covers real states only.

*Rationale:* Each layer adds its own part of a shared step without the lower layer knowing about it.

*If violated:* Duplicate proposals or conflicting preferences for a library operator.

*Library rules:* object-world\*apply\*initialize-agent-world\* (^scene, ^attends, ^smem-storage-structure); object-world\*apply\*goal-completed\*store-smem\* (semantic-memory storage)

*See:* related L6-005; L19-009

*Source:* JL, 4 Dec 2026 (object-world review; project doc claude/object-world-conventions-review-2026-12-04.md)

**L6-017** (Requirement, library: all libraries, status: Accepted) — Library rules print with (log &lt;level&gt; ...), not (write ...), so all output follows the logging level. This includes the task's end result (goal-completed) and errors that stop the run (JL, 4 Dec 2026: no exception).

*Rationale:* One switch for library output.

*If violated:* Output that cannot be turned off.

*Example:*

```
(log 1 (crlf) |Attend | <object-handle>)
```

*See:* related L3-056

*Source:* JL, 4 Dec 2026 (object-world review; project doc claude/object-world-conventions-review-2026-12-04.md)

**L6-018** (Requirement, library: all libraries, status: Accepted) — Each library is organized as a standard Visual Soar project. A folder holds the rules of one operator's substate (with the operator's file of the same name beside it) or of one impasse (named Impasse__&lt;type&gt;, such as Impasse__Operator_Tie or Impasse__State_No-Change); the only other folders are elaborations/ at the top (rules for any state or the top state) and docs/ (not sourced). Files whose names start with "_" sit at the top level of the project: _readme.soar, _flags.soar, _firstload.soar, and _settings.soar (soar-base's architecture settings, sourced last). Each rule is in the folder of the state it tests, so it is checked against that state's datamap. An operator's file holds its proposal, comparisons and applications; elaborations of a state are in that folder's elaborations.soar. A mechanism that spans states (cost cap, lower bounds, progress, aspiration, grounding) is a commented section in each file it touches, not a file of its own.

*Rationale:* Visual Soar's datamaps are per state; a rule outside its state's folder is checked against the wrong datamap.

*See:* related L6-001, L6-016, L6-006

*Source:* JL, 4 Dec 2026

**L6-019** (Requirement, library: all libraries, status: Accepted) — Libraries are loaded in this order: soar-base, agent-world, selection-world, object-world, then the task (Thor-Soar: thor-soar, thor-tasks). A rule tests only structures created by its own library, by a library loaded before it, by the task, or by the architecture. Exception: the state names selection and evaluate-operator of the classic selection space (L5) are reserved, and every library may test them, for example to keep its substate links out of look-ahead states. A higher library may add rules for a lower library's operator (L6-016).

*Rationale:* Each library can then be read, tested and changed with only the libraries below it; the dependency check in tools/ finds a rule that reads a structure created only above it.

*See:* related L6-001, L6-016, L6-006

*Source:* JL, 4 Dec 2026 (library placement review, project doc claude/library-placement-review-2026-12-04.md)

### Flags

**L6-010** (Requirement, library: all libraries, status: Accepted) — ^smem-store, ^explore, ^agent-mode and ^desireds-source describe the run (the environment, the test harness, where desireds come from), not the task: they are set by the environment or harness setup, never chosen from the task description. The Thor scene flags (Thor-specific sheet) are the same kind.

*Rationale:* Separates task design decisions from deployment settings.

*If violated:* Generated agents that hard-code a run setting.

*See:* related L6-007; L19-002; L19-003; L19-004

**L6-011** (Choice, library: all libraries, status: Accepted) — Every flag is listed, by library, with its default and the row that says when to set it: agent-world (L6-007), object-world (L12-008), selection-world (L14-048 to L14-056), Thor-Soar (Thor-specific sheet). A new flag gets such a row when it is added; a flag kept only to test the impact of a feature is removed once the feature is adopted.

*Rationale:* One place to find every switch and when to use it.

*If violated:* Undocumented switches; testing flags left in the library.

*See:* related L6-007; L6-008; L14-048; L15-024

### Flags and constants

**L6-007** (Choice, library: all libraries, status: Accepted, formerly W-FLG-001) — Flags read by agent-world: cost-metric (none, unit, time), min-step-cost, cost-weight, heuristic-weight, rl, agent-mode (testing), desireds-source (language, elaboration), run-mode (single-task, ongoing; L8-031). ^flags.mea-operator-selection is not read by the library: the task sets it, through ^flag-override, and its own means-ends proposals test it (L9-009, L15-025). From v2.50 also: output-error (reject, interrupt, fail; L10-019), failed-operator-retries (L10-019), stuck-wait-limit (L19-007), gps-desired-ordering (default true; L15-004), desired-preferences (default true; L15-002).

*Task supplies:* yes

*Library rules:* agent-world\*elaborate\*substate\*flags

*English form:* Settings: plan with costs &lt;none | unit | time&gt;; choose actions by the goals they achieve (means-ends) &lt;yes | no&gt;; learn by reinforcement &lt;yes | no&gt;; run &lt;one task | task after task&gt;.

*Domain rationale:* Experiment settings, not facts about the world; kept apart from the task description.

*See:* related L10-019

*Source:* agent-world/goal-completed.soar; agent-world/goal-completed/clean-up-topstate.soar; selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar; elaborations/_all.soar:agent-world\*elaborate\*substate\*flags; Thor-Soar Agent Documentation (thor.txt) 'Flags'

**L6-008** (Library definition, library: all libraries, status: Accepted, formerly W-FLG-002) — The library creates ^flags on the top state and fills it with each project's defaults (:default rules in the _flags.soar files). A task changes a flag only by putting it under ^flag-override on the top state; it never writes ^flags. The same ^flags identifier is shared with every substate, including evaluate-operator states, and is never changed there.

*Rationale:* All ID mode switches are read as ^flags.&lt;x&gt; on selection and evaluate-operator states.

*If violated:* no depth initialised and no depth elaborated: search unbounded

*Task supplies:* yes

*Library rules:* agent-world\*elaborate\*substate\*flags

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*Source:* agent-world/elaborations/_all.soar:agent-world\*elaborate\*substate\*flags ('the flags should not be changed in substates')

**L6-020** (Requirement, library: all libraries, status: Accepted) — A rule tests a boolean flag for a value, true or false (^flags.x true, ^flags.x false), never with a negation (-^flags.x true). Every boolean flag is therefore given a value, true or false, by default, because an absent or misspelled value matches neither test. The library warns at start-up when a flag that is meant to be boolean has any other value. Flags with other kinds of values, such as run-mode, are outside this row. The same holds for a mark that a task derives for its goal, ^goal-met (L8-032).

*Rationale:* Negations can cause problems: -^flags.x true also matches before the flag has been set, and it takes a misspelled value such as fasle to mean off. A test for a value matches only when the flag has that value.

*If violated:* With a negation, a rule can fire before the flag is set, and a typo silently selects the off behavior. Without a default, neither the true rules nor the false rules can fire.

*Library rules:* agent-world\*elaborate\*flags\*boolean-flag\*warn\*other-value, \*both-values, \*no-value (agent-world/_flags.soar)

*Domain rationale:* A misspelled setting should be noticed, not silently ignored.

*See:* related L6-008; L6-011; L8-032

*Source:* THOR-Soar docs/Soar Conventions-1-20-2024.docx section 5 (THOR-Soar PR 33, 18 Dec 2026); drafted 28 Dec 2026

### Other

**L6-009** (Library definition, library: all libraries, status: Accepted, formerly W-OTH-001) — soar-base sets Soar parameters for the whole agent: max-goal-depth 50, max-elaborations 100, max-nil-output-cycles 100, srand 1, epsilon-greedy indifferent selection (decide indifferent-selection --epsilon-greedy, epsilon 0.1; L3-102), working-memory activation off, and production optimize-attribute hints for multi-valued attributes (object, on, in, attend, desired and others).

*Rationale:* Search depth, determinism and matching efficiency assumptions of the library.

*If violated:* task overriding these changes look-ahead depth or reproducibility

*Source:* agent-world/_flags.soar

## L7 World state

The world representation every agent-world program shares: ^world, objects and relations.

### World/state

**L7-001** (Library definition, library: agent-world, status: Accepted, formerly W-WLD-001) — The library proposes initialize-agent-world (acceptable and best) on the top state while the top state has no ^world (the proposal tests -^world). It carries ^task-operator false.

*Rationale:* The library's initialization must run first to create the world/scene/attends skeleton.

*If violated:* library structures never created, or both init operators tie

*Library rules:* agent-world\*propose\*initialize-agent-world

*Source:* agent-world/initialize-agent-world.soar:agent-world\*propose\*initialize-agent-world

**L7-002** (Library definition, library: agent-world, object-world, status: Accepted, formerly W-WLD-002) — The application of initialize-agent-world (agent-world) creates on the top state: ^top-state and ^external-top-state (the state itself), ^real true, ^quiescence t, ^super-desireds, ^failed-operators, and ^world with ^objects, ^real true, ^self, ^anchored-world true and ^applied-count 0. object-world adds ^scene.objects, ^attends and ^smem-storage-structure.initial-in-relations by its own application rule for the same operator (L6-016).

*Rationale:* Fixed skeleton other library rules rely on.

*If violated:* library rules fail to match

*Library rules:* agent-world\*apply\*init-agent-world; object-world\*apply\*initialize-agent-world\*scene

*Source:* agent-world/initialize-agent-world.soar:agent-world\*apply\*init-agent-world

**L7-003** (Library definition, library: agent-world, status: Accepted, formerly W-WLD-003) — Every substate shares its superstate's ^world identifier (the same object, not a copy), except selection states and states under evaluate-operator. An operator no-change substate therefore acts on the same world as its superstate.

*Rationale:* Operator subgoaling works on the real world; only look-ahead copies it.

*Library rules:* agent-world\*elaborate\*substate\*world

*See:* related L15-007 (overlap); L22-002 (overrides this row for a model of another agent)

*Source:* agent-world/elaborations/_all.soar:agent-world\*elaborate\*substate\*world

**L7-004** (Library definition, library: soar-base, selection-world, status: Accepted, formerly W-WLD-004) — ^real true marks a state that deals with the real situation: soar-base gives it to the top state and copies it to every substate except states named selection or evaluate-operator. selection-world gives an evaluate-operator state ^real false, which its substates copy. Rules that must act only on the real situation (goal-completed, skip-wait, constraint-failure messages) test ^real true. Until v2.50 agent-world set ^real.

*Rationale:* Distinguish real from hypothetical reasoning; overlaps ^external-top-state.

*Library rules:* soar-base\*elaborate\*real

*Source:* soar-base/simple.soar: soar-base\*elaborate\*top-state\*real, soar-base\*elaborate\*real; selection-world: evaluate-operator ^real false

**L7-005** (Requirement, library: agent-world, status: Accepted, formerly W-WLD-005) — A world is the value of ^world on a state. It holds only the task situation: objects (^objects.object and the type sets ^objects.&lt;type&gt;, L7-029), relation objects, and a few other attributes (^time, ^future-event, ^info, ^path-cost). State-control structure is not part of the world.

*Rationale:* The world is the problem-space state that look-ahead copies and evaluates.

*If violated:* control info copied or lost in look-ahead

*Task supplies:* yes

*English form:* The situation consists of the objects &lt;list&gt;, the relations among them &lt;list&gt;, and &lt;the time, if actions take time&gt;.

*Domain rationale:* The world is described by its objects and the relations among them, nothing else.

*Source:* agent-world/initialize-agent-world.soar; Thor-Soar Agent Documentation (thor.txt) 'World'

**L7-006** (Library definition, library: agent-world, object-world, status: Accepted, formerly W-WLD-006) — A world's kind is given by ^real and ^anchored-world: the real world (^real true ^anchored-world true), a look-ahead copy (^real false ^anchored-world true), and a world-context world (^anchored-world false).

*Rationale:* Rules must know whether a world is the real one, hypothetical, or a set of grounding constraints.

*If violated:* rules ground desireds against constraint worlds or act on hypothetical worlds

*Library rules:* agent-world\*apply\*init-agent-world; object-world\*elaborate\*world-context\*anchored-false

*Source:* agent-world/initialize-agent-world.soar; elaborations/world-context.soar; Thor-Soar Agent Documentation (thor.txt) 'World'

**L7-007** (Requirement, library: agent-world, object-world, status: Accepted, formerly W-WLD-007) — A rule that grounds a desired in the world, or acts on the world, tests ^anchored-world true: a state can have several ^world values (the anchored world and world-context worlds).

*Rationale:* Multiple ^world augmentations coexist on a state.

*If violated:* matches against ungrounded constraint objects

*Task supplies:* yes

*Library rules:* object-world\*elaborate\*world-from-scene\*attended-object

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*Source:* object-world/elaborations/world-context.soar; world-from-scene.soar; Thor-Soar Agent Documentation (thor.txt) clean-object proposal

**L7-008** (Requirement, library: agent-world, status: Accepted, formerly W-WLD-008) — Every state in which task operators are proposed or applied has ^problem-space with ^name. The task supplies it in every such state: the top state, MEA substates, operator-implementation substates (L9-022) and look-ahead states (L15-017); the library creates none. The task decides which space a substate gets and under what conditions (not necessarily an operator no-change on the operator of the same name), and each space carries its own declarations (L6-012, L8-034), which can differ from the superstate's.

*Rationale:* find-object, future-event locking and the derivation of ^internal-actions all depend on ^problem-space.

*If violated:* these capacities silently do not fire

*Example:*

```
(<s> ^problem-space <ps>) (<ps> ^name thor-world ^agent-world true)
```

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L9-022 (overlap); L6-012; L8-034

*Source:* agent-world/_readme.soar; object-world (find-object); agent-world/elaborations/future-event.soar

**L7-009** (Library definition, library: soar-base, agent-world, selection-world, status: Accepted, formerly W-WLD-009) — ^top-state of the top state, and of each look-ahead (evaluate-operator) state, is the state itself. Every other substate copies ^top-state from its superstate. ^external-top-state always points to the real top state, in look-ahead states too.

*Rationale:* Rules that should run only on 'the world being modelled' test ^top-state &lt;s&gt;.

*Example:*

```
(state <s> ^world <w> ^top-state <s>)
```

*Library rules:* soar-base\*elaborate\*top-state\*top-state; soar-base\*elaborate\*state\*top-state; agent-world\*elaborate\*substate\*external-top-state; selection-world\*elaborate\*evaluate-operator\*evaluate-operator\*external-top-state; selection-world\*elaborate\*evaluate-operator\*evaluate-operator\*internal-actions

*See:* related L15-006 (overlap)

*Source:* soar-base/simple.soar; agent-world/initialize-agent-world.soar; agent-world/elaborations/_all.soar; selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar; selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar

**L7-010** (Requirement, library: agent-world, status: Accepted, formerly W-WLD-010) — The task supplies an operator initialize-&lt;task&gt;, proposed (acceptable and best) on the top state once ^world exists and the state has no ^name. Its application creates the top state's ^name, the task's ^desireds, and the world's objects and relations; adding ^name retracts its proposal. The order of selection is therefore initialize-agent-world, then initialize-&lt;task&gt;. It carries ^task-operator false.

*Rationale:* Sequences library initialization before task initialization so the world, scene and attends skeleton exists when the task fills it.

*If violated:* task structures built on a missing world, or the two initialization operators tie

*Example:*

```
sp {thor-soar*propose*initialize-thor-soar (state <s> ^superstate nil ^world <world> -^name thor-soar) --> (<s> ^operator <op> + >) (<op> ^name initialize-thor-soar)}  sp {apply*initialize-thor-soar*thor-soar (state <s> ^operator.name initialize-thor-soar ^io.input-link <input> ^scene <scene>) (<input> ^room-name <room-name> ^scene-name <scene-name>) --> (<s> ^name thor-soar) (<scene> ^room-name <room-name> ^scene-name <scene-name>)}
```

*Task supplies:* yes

*English form:* At the start: the objects are &lt;objects with their properties&gt;; the relations are &lt;relations&gt;; the goal is &lt;goals&gt;.

*Domain rationale:* The initial situation and the goal define the task instance.

*See:* related L7-001 (sequence)

*Source:* JEL, 12 Nov 2026; Thor-Soar propose\*initialize-thor-soar and apply\*initialize-thor-soar\*thor-soar; agent-world/initialize-agent-world.soar

**L7-011** (Requirement, library: agent-world, status: Accepted, formerly W-WLD-011) — A task states whether it has an external environment. A task with none (every operator applied internally, nothing written to the output-link) puts ^environment none on the top state in initialize-&lt;task&gt;. A task with an external environment does not create ^environment.

*Rationale:* Lets the library decide internal versus external application of task operators from one declared fact.

*If violated:* a no-environment task never applies internally on its top state (operator no-change after the first task operator)

*Example:*

```
(<s> ^name zebra ^environment none)
```

*Task supplies:* yes

*English form:* The agent acts on &lt;an external environment through actions &lt;list&gt; | nothing outside itself: every action is carried out in its own model&gt;.

*Domain rationale:* Whether actions reach a real environment decides whether their results are observed or computed.

*Source:* JEL, 12 Nov 2026; zebra and kenken (direct-world) programs

**L7-045** (Requirement, library: all libraries, status: Accepted) — Only input interpretation reads the input. Only input-interpretation rules read ^io.input-link; they put what is sensed, the agent itself included (L7-046), into the scene and world. Egocentric relations (blocked forward, an enemy on the left, a missile from behind) are elaborations computed from the world and the agent's point of view (^self, L7-046; directions, L7-042), never read from the input. A relation the world cannot support (for example sound, in a model of another agent) is absent, and rules do not treat absent as 'no'.

*Rationale:* Decision, achievement and look-ahead rules then work unchanged in look-ahead and in a model of another agent, where there is no input: the same rules decide for whatever point of view the state takes.

*If violated:* Rules that read the input cannot run in look-ahead or in a model of another agent; a second set of rules, or a layer that imitates the input, is needed (TankSoar look-ahead-bot built the opponent's senses in the input's form).

*Example:* Input interpretation: the radar's tank at distance 3 ahead becomes an enemy tank object at its cell. Elaboration: (&lt;s&gt; ^enemy-ahead 3) from ^self's cell and facing and the enemy's cell.

*Task supplies:* yes

*Library rules:* None

*English form:*

```
(no English: the generator writes input interpretation apart from the decision rules)
```

*Domain rationale:* What the agent senses becomes part of what it believes about the world; decisions read beliefs.

*See:* related L20-049; L3-092; L1-021; L0-112; L3-020; L7-042; L7-046

*Source:* JL, 9 Dec 2026 (TankSoar look-ahead-bot; SoarGroup/tank-soar docs/opponent-model-conventions-proposal.md)

**L7-046** (Requirement, library: agent-world, status: Accepted) — The point of view. Every state names its point of view with ^self &lt;object&gt;: by default the world's ^self (L7-002), the agent's own object. A look-ahead world gets its own ^self, but only ^mobile is copied into it (L20-005). A full copy, re-linked as other objects are, is planned. Egocentric elaborations (L7-045) and internal application rules (L10-007) act on the state's ^self, so one set of rules serves every point of view. A model of another agent points ^self elsewhere (L22-001).

*Rationale:* One name for 'me' in every rule; the library's ^world.self already holds the agent's own object.

*If violated:* Rules that reach the agent through task-specific paths (^scene.self.pose, ^self-tank) and cannot take another agent's point of view.

*Example:*

```
(<s> ^self <me>) with <me> the world's ^self; (<me> ^x 5 ^y 7 ^direction north)
```

*Task supplies:* no

*Library rules:* Planned: agent-world elaboration of the state's ^self from ^world.self in real and look-ahead states (Soar – To-do row 73)

*English form:*

```
(no English)
```

*Domain rationale:* How an agent represents and predicts other agents.

*See:* related L7-002; L7-015; L20-005; L7-045; L22-001

*Source:* JL, 9 Dec 2026 (TankSoar look-ahead-bot; SoarGroup/tank-soar docs/opponent-model-conventions-proposal.md)

**L7-047** (Requirement, library: all libraries, status: Accepted) — Rules that must not act in look-ahead or in a model of another agent (settings, recording the map, memory of past senses, the external wait) test ^real true (L7-004). They test ^superstate nil only if they must fire in the top state itself (L6-015). A model of another agent has ^real false (L22-002).

*Rationale:* ^real true states the reason (the real situation); ^superstate nil states a position that is only incidentally the real situation.

*If violated:* A rule that records or commands from a hypothetical situation, or that fails in a real substate.

*Task supplies:* yes

*Library rules:* None

*English form:*

```
(no English)
```

*Domain rationale:* How an agent represents and predicts other agents.

*See:* related L7-004; L6-015; L22-002

*Source:* JL, 9 Dec 2026 (TankSoar look-ahead-bot; SoarGroup/tank-soar docs/opponent-model-conventions-proposal.md)

### Objects

**L7-012** (Requirement, library: agent-world, status: Accepted, formerly W-OBJ-001) — Every object in an anchored world has ^anchored true and ^object-handle. The library's achievement tests for an operator's object desireds (the rules that add ^achieved &lt;d&gt; when a world object has the desired's handle and value, L8-008, L8-022) match only such objects. Exception: an object that exists only for look-ahead has no ^object-handle (L20-057).

*Rationale:* Operator-desired achievement rules match only world objects with ^anchored true.

*If violated:* operator preconditions never satisfied

*Task supplies:* yes

*Library rules:* agent-world\*elaborate\*operator\*acheived-desired\*handle; ...\*anchored-only

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L8-008; L8-021; L8-022; L20-057 (overrides this row)

*Source:* agent-world/elaborations/achieved-desired-operators.soar:agent-world\*elaborate\*operator\*acheived-desired\*handle; achieved-desireds.soar:unachieved rules

**L7-013** (Requirement, library: agent-world, status: Accepted, formerly W-OBJ-002) — ^object-handle is the unique constant that names an object. Desireds, attends, world-context and output commands refer to objects only by handle, never by identifier; objects, relations and desireds are matched between the real world and its copies by handle.

*Rationale:* Desireds and look-ahead copies have different identifiers than world objects.

*If violated:* desireds cannot be grounded

*Task supplies:* yes

*Library rules:* all achievement rules

*English form:* Each object has a unique name (&lt;handle&gt;); goals and actions refer to objects by that name.

*Domain rationale:* Objects must be identified the same way in goals, actions and observations.

*Source:* Thor-Soar Agent Documentation (thor.txt) "Objects.object" and "Desireds"; agent-world/elaborations/achieved-desired-operators.soar

**L7-014** (Requirement, library: agent-world, status: Accepted, formerly W-OBJ-003) — An object derived from another (for example a slice) has ^origin-object-handle naming the original. Desireds that named a destroyed object are rewritten to a derived object (L20-050), so no library rule matches a desired's or an operator's handle through ^origin-object-handle. Only re-grounding reads it: Thor's remove-destroyed-object finds, through the input's origin handle, which new objects came from a destroyed one.

*Rationale:* A desired may name an object that will only exist after transformation.

*If violated:* desireds on derived objects never achieved

*Task supplies:* yes

*Library rules:* thor-soar\*propose\*remove-destroyed-object (reads the input's ^origin-object-handle)

*English form:* &lt;Action&gt; turns &lt;object&gt; into a new object &lt;new class&gt; (for example slicing an apple gives slices); goals about &lt;object&gt; then apply to the new object.

*Domain rationale:* Some actions destroy an object and create others; goals must follow the object through the change.

*See:* related L20-050; L8-037

*Source:* Thor-Soar Agent Documentation (thor.txt) "Objects.object", clean-object proposal; agent-world/elaborations/achieved-desireds.soar:agent-world\*elaborate\*state\*unachieved-desired-origin

**L7-015** (Requirement, library: agent-world, status: Accepted, formerly W-OBJ-004) — Every attribute of a world object has a constant value (a symbol or a number), never an identifier. A structured value is flattened into constant attributes or held as a separate world object referred to by handle. This does not apply to relation objects, ^holding-object or ^future-event, which the library copies and re-links by handle, to ^self, of which look-ahead copies only ^mobile (L20-005; a full copy is planned), or to ^fixed (L7-017), which every copy deliberately shares because nothing under it changes (L7-018), or to a link whose value is a static or perceived object, which look-ahead never copies (L7-028, L7-040): the direct links between cells (L7-035) and an occupant's ^at (L7-037). The pointer stays correct in every copy.

*Rationale:* The look-ahead copy copies attribute values unchanged, so an identifier value in the copy points into the real world.

*If violated:* look-ahead reads or changes real-world structure through the link; wrong evaluations

*Example:*

```
(<c> ^object-handle c11 ^cand v111) not (<c> ^cand <cand-object>)
```

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L7-017; L7-018; L7-028; L7-035; L7-037; L7-040; L7-046; L20-005

*Source:* JEL, 12 Nov 2026 (decision on LF-21); selection-world selection-world\*elaborate\*evaluate-operator\*default-state-copy-object-attributes; kenken direct-world NOTES

**L7-017** (Requirement, library: agent-world, selection-world, status: Accepted) — A world object may have ^fixed &lt;fx&gt;: a structure that holds object attributes that no task operator changes (for example its row and column, or its class). Every attribute under ^fixed has a constant value. Which attributes are fixed is relative to the task's operators: an attribute that any operator of the task changes is not fixed. Derived (i-supported) attributes are never under ^fixed (L14-026).

*Rationale:* The look-ahead copy copies the ^fixed link like any other attribute value, so every copy shares the original's ^fixed structure instead of copying each fixed attribute: one WME per object in each look-ahead state instead of one per fixed attribute.

*If violated:* Fixed attributes are copied one by one in every look-ahead state (cost only)

*Example:*

```
(<o> ^object-handle loc-1-1 ^anchored true ^color red ^fixed <fx>)
(<fx> ^row 1 ^column 1 ^region a)
```

*Task supplies:* yes

*Library rules:* selection-world\*elaborate\*evaluate-operator\*default-state-copy-object-attributes (copies the link unchanged)

*English form:* &lt;Property&gt; of &lt;object&gt; never changes in this task (for example its position on the board).

*Domain rationale:* Properties no action changes need not be tracked as the situation changes.

*See:* related L7-015; L7-018; L7-019; L7-020; L14-026; L7-021; L7-022

*Source:* JEL, 19 Nov 2026

**L7-018** (Requirement, library: agent-world, status: Accepted) — Nothing changes the structure under ^fixed once the object is created: no rule (task or library, in the real world or in look-ahead) adds, removes or replaces a WME under ^fixed, and an object's ^fixed link is never replaced while the object exists. An attribute that must change is not fixed (L7-017).

*Rationale:* Every look-ahead copy shares the real object's ^fixed structure (L7-017), so a change made under ^fixed in look-ahead would change the real world.

*If violated:* A look-ahead operator changes the real world through the shared structure; wrong evaluations, and the real world is corrupted

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L7-015; L7-017

*Source:* JEL, 19 Nov 2026

**L7-019** (Requirement, library: agent-world, status: Accepted) — Rules reach a fixed attribute through ^fixed: (&lt;o&gt; ^fixed.&lt;attr&gt; &lt;value&gt;), also through paths (^argument1.fixed.&lt;attr&gt;). A desired, an attend, a world-context or a find-object description names an attribute flat (^class mug); a desired object never has ^fixed. The library does not match desireds under ^fixed, so an attribute that any desired tests stays flat (L7-022).

*Rationale:* A desired describes what must hold, not where the world keeps it.

*If violated:* A desired on an attribute under ^fixed is never achieved, or is always unachieved

*Example:*

```
(<c> ^fixed.row <r>)  (<o> ^argument1.fixed.column <col>)
```

*See:* related L7-012; L7-017; L8-022

*Source:* JEL, 19 Nov 2026

**L7-020** (Requirement, library: agent-world, status: Accepted) — An object derived from another (L7-014) gets its own ^fixed; it does not share the original's, because its fixed attributes differ (a slice is not an apple).

*Rationale:* A shared ^fixed would give the derived object the original's class and abilities, and changing it would violate L7-018.

*If violated:* The derived object has the original's fixed attributes

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L7-014; L7-017; L7-018

*Source:* JEL, 19 Nov 2026

**L7-021** (Requirement, library: agent-world, status: Accepted) — An object attribute can be fixed for a task when no task operator and no environment process changes it. Such attributes are typically innate properties (type or class, material, mass, size), positions that never change (row, column), and affordances (openable, graspable, sliceable, cookable, fillable). State properties that actions or the environment change (open, dirty, cook-state, temperature, sliced, fill level) and relations are never fixed. An innate property that an operator of the task changes (color in a painting task) is not fixed for that task.

*Rationale:* Static is relative to the task's operators and environment; the categories give the default, the task's operators decide.

*If violated:* An attribute under ^fixed is changed (L7-018), or a fixed attribute is copied in every look-ahead state

*Task supplies:* yes

*English form:* These properties never change in this task: &lt;list&gt;. These change with actions: &lt;list&gt;.

*Domain rationale:* Separates what the agent must track from what it can take as given.

*See:* related L7-017; L7-018; L7-022; L7-023

*Source:* JEL, 19 Nov 2026

**L7-022** (Requirement, library: agent-world, status: Accepted) — A generator computes the fixed set from the task. It uses ^fixed only when the task has look-ahead (some task operator is neither monotonic nor given an indifferent preference for every proposal) and, for an object type, only when (1) some operator writes some attribute of the type (a type no operator writes is shared whole, L7-028), (2) at least 3 constant-valued attributes of the type are written by no operator, by no rule other than the initialize rule, and by no rule that adds objects of the type, (3) no desired tests them, (4) no rule tests an attribute of the type through an attribute that is not a constant (^&lt;a&gt;, ^&lt;&lt; a b &gt;&gt;, ^{ ... }), since such a test would not see an attribute moved under ^fixed, and (5) an attribute name is fixed on every type that has it or on none. Library attributes (object-handle, type, anchored, static, fixed) stay flat. An operator that writes an attribute of an object whose type the generator cannot determine makes nothing fixed, and so does a non-constant attribute test on such an object, except on a desired object or when the attribute variable comes from a desired object's attribute (the achievement rules, whose attributes stay flat by (3)). The generator puts the set under ^fixed in the initialize rule (L7-017), reads it through ^fixed.&lt;attr&gt; (L7-019), and no generated rule writes it (L7-018).

*Rationale:* The operators' effects give the fixed set without labels. With few fixed attributes, or without look-ahead, the extra ^fixed join costs more than the copies it saves (KenKen families: +17% CPU with 3-4 fixed attributes and light look-ahead, 26 Nov 2026; Rosie logic puzzles with heavy look-ahead: -10 to -56%).

*If violated:* A generated rule writes a fixed attribute, or a rule tests a fixed attribute by a variable or disjunctive attribute name and no longer sees it

*See:* related L7-017; L7-018; L7-019; L7-021

*Source:* JEL, 19 and 26 Nov 2026; worldgen spec_backend.fixed_info, static_pass._fixed_props and _varattr_types; agentgen WorldSpec/Compile.lean Task.fixedProps, Family/Task.lean staticInfo and varAttrTypes

**L7-023** (Requirement, library: agent-world, status: Accepted) — A task description written from English classifies each object attribute as innate, affordance or state. The English-to-Lean step assigns the class; the generator treats innate properties and affordances as fixed candidates, and the computation of L7-022 decides the final set.

*Rationale:* English descriptions name properties without saying how they change; the class records the intent so that a disagreement with the computed set (an affordance that an operator changes) can be reported.

*If violated:* A disagreement between the intended and the computed static set goes unreported

*See:* related L7-021; L7-022

*Source:* JEL, 19 Nov 2026

**L7-024** (Requirement, library: agent-world, status: Accepted) — An operator that removes or changes an object's innate property or affordance (breaking an object, slicing it) replaces the object with a derived object (L7-014) that has its own ^fixed (L7-020); it does not change the original. This holds for the environment and for a generator's fixed-set analysis (L7-022). A task's internal (look-ahead) model may instead change the object in place and keep its handle, as Thor-Soar does (L20-050); attributes changed that way are then not under ^fixed.

*Rationale:* Keeps affordances fixed even when an action takes them away (a broken object can no longer be cooked or grasped), so L7-018 holds.

*If violated:* The operator changes an attribute under ^fixed (violating L7-018), or the attribute is left out of the fixed set for every object of the type

*See:* related L7-021; L7-022; L7-021; L7-022; L20-050

*Source:* JEL, 19 Nov 2026

**L7-026** (Library definition, library: selection-world, status: Accepted) — When look-ahead copies a world, the new world gets ^copy-map with one WME per object whose attribute is the old object and whose value is its copy in the new world; the rule that makes the copy writes the entry (v2.49 candidate), and a static object (L7-028) maps to itself. Relation copies find their new arguments in the map.

*Rationale:* Finding the copy of a relation's argument by its handle means searching every new object for each relation (relations x objects partial matches; about 300,000 per copy on KenKen 6-2); the map is joined on its own identifier.

*If violated:* A task rule that tests ^copy-map, or reads world attributes generically, sees identifier-valued attributes.

*Library rules:* selection-world\*elaborate\*evaluate-operator\*copy-map, \*default-state-copy-object (writes the entry; \*copy-map\*copied before v2.49 candidate), \*copy-map\*static (a static object maps to itself)

*See:* related L7-016

*Source:* Soar-library v2.45 candidate, 21 Nov 2026; Soar – To-do row 5

**L7-027** (Requirement, library: agent-world, status: Accepted) — Interchangeable objects are represented by counts. Objects are interchangeable when nothing in the task tells them apart: (1) same category and same attribute values (no name or other distinguishing attribute); (2) each takes part in the same kinds of relations, only as a member of an object that is not itself interchangeable (on a bank, in a cell, in a container), never in a relation with another interchangeable object (no stacking or order among them); (3) no statement of the task refers to one of them individually. The world then keeps, on each place, one ^&lt;kind&gt;-count per kind, and one object per kind (^type kind, the shared attributes, ^total), in place of the individuals and their membership relations. Operators take a kind as their argument and change the counts; goals, failures and situation labels test counts. A kind needs at least two members; a single object (the boat) stays an individual. The generator detects the condition from the world description and the task's statements and writes counts wherever the task family's operators can be written over them.

*Rationale:* Individuals that are always treated the same multiply the operators (one per individual or pair) and the situations (every permutation), and every learned rule tests each of them. Counts remove the symmetry: Rosie missionaries-and-cannibals has 5 crossings instead of 21, learned rules of median 37 condition tests instead of 75, and solves in 529-576 decisions (0.7 s) instead of 1,680-2,081 (10-22 s); family-crossing 85-198 decisions instead of 2,738-3,152.

*If violated:* search over permutations of identical objects; large learned rules; slow or no solution

*See:* related L14-068 (repeated states); L3-109 (general form)

*Source:* JL, 24 Nov 2026; Soar – To-do row 48. Generators: Tasks/From-English/rosie-teaching/tools/aggregate.py (detection), rosie_gen.py (RosieTask aggregate=), rosie_river.py (river crossings over counts)

**L7-028** (Requirement, library: agent-world, selection-world, status: Accepted) — An object that no rule other than the initialize rule ever changes (no operator writes any of its attributes) is marked ^static true. The look-ahead copy does not copy it: the new world's object set holds the same identifier, and the copy map maps it to itself, so relation copies take it as their argument (v2.49 candidate: relation copies that took a static argument directly, with no map entry, were tried and dropped; learned rules then lost that argument's identity). A relation that no operator changes and whose arguments are all static is declared with (&lt;problem-space&gt; ^share-relation &lt;name&gt;) in place of ^copy-relation, and the new world gets the same relation identifier. The task object is never static, nor is a type whose attributes a sum or count rule maintains. Generators mark both from the operators' effects.

*Rationale:* A static object or relation is the same in every look-ahead world, so sharing it saves the copy firings and the copy map's lookups. Instant Insanity: 384 to 134 s without learning, 1,287 to 747 s with it; other WorldSpec tasks 7-32% fewer WME changes; Rosie 876 to 753 s CPU; decisions identical (26 Nov 2026).

*If violated:* A change to a static object in look-ahead changes the real world; a non-static object marked static is shared and corrupted

*Example:*

```
(<table> ^object-handle table ^anchored true ^type table ^static true)
(<p> ^name hanoi ^share-relation adjacent)
```

*Task supplies:* yes (generators)

*Library rules:* selection-world\*elaborate\*evaluate-operator\*default-state-share-static-object, relation-copy variants \*static1, \*static2, \*static12 (v2.49 candidate; \*copy-map\*static before), \*default-state-share-relation\*declared; default-state-copy-object skips ^static true

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L7-017; L7-026; L14-026; L5-025 (general form)

*Source:* JEL, 26 Nov 2026; worldgen spec_backend.static_info, static_pass.mark_static; agentgen Compile.lean Task.staticInfo, Family/Task.lean markStatic

**L7-029** (Requirement, library: agent-world, selection-world, status: Accepted) — A world's ^objects.object holds every object. A typed object is also held in the set of its type, ^objects.T, the attribute being the object's ^type: (&lt;objs&gt; ^object &lt;A&gt; &lt;B&gt; &lt;T&gt; ^block &lt;A&gt; &lt;B&gt; ^table &lt;T&gt;). Objects keep their ^type attribute. Programs write the type sets (an object with no type under ^object only); the library adds each typed object to ^object (selection-world\*elaborate\*world\*objects\*object). A rule finds an object of a known type through its type set, (&lt;w&gt; ^objects.block &lt;b&gt;), and does not also test (&lt;b&gt; ^type block). The type is known from a ^type test, from a constant handle of an initial object, from an operator argument whose proposals give it one type (also through an output command's argument handle), from a WorldSpec parameter type, or from the type a universal condition is expanded over (types per scope: a negated single condition gives no type and keeps its ^type test). An untyped object the rule also binds as a relation argument has no object-set test (L3-104). Otherwise the rule tests ^objects.object. No rule tests the object sets through a variable attribute, (&lt;objs&gt; ^&lt;T&gt; &lt;x&gt;): Soar cannot index such a condition, so every working-memory change activates it. The library reaches objects through ^object; a look-ahead copy joins ^object at once and the set of its type in the same elaboration as its attributes are copied, so a rule that reaches objects through a type set never sees a copy without its attributes.

*Rationale:* A rule then matches only the objects of the type it needs, instead of every world object followed by a ^type test (kenken-6-2 prototype: CPU 43.7 to 19.4 s over seeds 1-3). Keeping ^object for every object lets the library, and every rule learned in a look-ahead, reach objects through a constant attribute: the variants that held objects only under their type needed variable-attribute copy rules and were 1.6-3.8 times slower with learning (Sujiko, 600 decisions: v2.48 19.7 s; type sets only 26-63 s; this form 16-18 s; 27 Nov 2026).

*If violated:* A rule that tests (&lt;objs&gt; ^&lt;T&gt; &lt;x&gt;) is unindexed and slows every agent that loads it; a rule that reaches look-ahead copies through ^object without a ^type test can match a copy before its attributes are copied (v2.48 behaviour); an object written under a type other than its ^type is missed by rules that test that type

*Example:*

```
(<objs> ^location <l1> <l2> ^block <b4> ^task <t>)
(<w> ^objects.block <b>) (<b> ^object-handle $ <bh>)
```

*Task supplies:* yes (generators)

*Library rules:* selection-world\*elaborate\*evaluate-operator\*default-state-copy-object, \*share-static-object, default-state-copy-object also writes the copy-map entry (copy-map\*copied folded in), static objects map to themselves (\*copy-map\*static, L7-026), copy-attributes, future-event and property-change copies; agent-world achieved-desireds and achieved-desired-operators; failure grounding (ground-wme\*object): all match ^objects.&lt;obj-type&gt;; object-world find-object proposals and applications (find-object.soar, find-object-direct.soar)

*English form:* Objects are of kinds: &lt;kind&gt;: &lt;objects&gt;; ...

*Domain rationale:* Kinds of objects let actions and goals speak of "any block" or "any location".

*See:* related L7-005; L7-012; L3-104; L7-028; L11-009

*Source:* JEL, 27 Nov 2026 (To-do row 15); worldgen type_pass.py (Rosie, worldgen, English-world), spec_backend.py and Compile.lean (WorldSpec, declObj under the type), Family/Task.lean typeAttr (familygen); library v2.49 candidate

**L7-031** (Requirement, library: agent-world, status: Accepted) — Sets of classes that rules treat alike (classes made by a transformation, classes that are background rather than task objects, classes that are surfaces, classes not explored) are held in ^constants or semantic memory and read by the rules; rules do not list class names. A test of one class remains where it is the task's knowledge of that class (an egg breaks into a cracked egg).

*Rationale:* In an open world the classes are not all known when the rules are written; a list in one place is changed once.

*If violated:* Lists drift apart between rules; a new class needs every rule that lists its kind to be edited.

*Example:*

```
(<object> ^class <c>) (<s> ^constants.transformations.<c>)   instead of   (<object> ^class << breadsliced applesliced ... >>)
```

*Task supplies:* yes

*English form:* Objects of classes &lt;list&gt; are treated alike as &lt;set name&gt; (for example surfaces: countertop, shelf, plate).

*Domain rationale:* A named set states once which classes share a role, instead of in every rule.

*See:* related L20-001; L20-052

*Source:* JL, 4 Dec 2026 (Thor-Soar conventions analysis; project doc claude/thor-soar-conventions-analysis-2026-12-04.md)

**L7-048** (Requirement, library: agent-world, status: Accepted) — Assumptions are stated and marked. A value the agent assumes about an object it cannot fully sense is written in the English as an assumption, with the reason, and marked on the object by attribute name: (&lt;obj&gt; ^&lt;attribute&gt; &lt;value&gt; ^assumed &lt;attribute&gt;). When the attribute is sensed, the sensed value replaces the assumed one and the mark is removed. A value seen earlier but not now is remembered, not assumed, and is not marked. The mark is copied into look-ahead with the object.

*Rationale:* Rules and reports can tell guesses from observations; assumptions can be reviewed and replaced.

*If violated:* Guessed values look like observations; a look-ahead's result silently depends on them.

*Example:*

```
(<tank> ^facing west ^missiles 5 ^assumed facing ^assumed missiles)
```

*Task supplies:* yes

*Library rules:* None (Thor-Soar: thor-soar\*apply\*assume-successful-grounding\*placeholder-properties to mark its placeholder properties; To-do row 74)

*English form:* It assumes &lt;attribute&gt; of &lt;object&gt; is &lt;value&gt;, because &lt;reason&gt;.

*Domain rationale:* What the agent cannot sense it may have to assume; the task says what and why.

*See:* related L13-018; L7-015; L22-002

*Source:* JL, 9 Dec 2026 (TankSoar look-ahead-bot; SoarGroup/tank-soar docs/opponent-model-conventions-proposal.md)

### Relations

**L7-016** (Requirement, library: agent-world, status: Accepted, formerly W-REL-001) — A relation is a relation object on the world: (&lt;w&gt; ^&lt;relation&gt; &lt;r&gt;) with (&lt;r&gt; ^argument1 &lt;object&gt; ^argument2 &lt;object&gt;), one object per fact; a one-argument relation has only ^argument1. In a look-ahead copy the relation object also has ^duplicate-of. A relation is not represented as an attribute of one object that points to the other, except where the object pointed to is static or perceived and so is never copied (L7-035, L7-037). The record of the previous operator (L3-021), which holds its name and the handles of its arguments, is not a relation, and this row does not apply to it.

*Rationale:* Uniform relation representation for MEA and look-ahead copying. A relation is an explicit object that points to its arguments, so chunks and RL rules test the relation object and the objects it points to and generalize over which objects are related; a numeric code for an argument or a fixed link would make learned rules specific to values.

*If violated:* relation desireds never matched

*Task supplies:* yes

*English form:* &lt;X&gt; is &lt;relation&gt; &lt;Y&gt; (for example the mug is in the cabinet): a relation between two objects.

*Domain rationale:* Relations hold between objects; stating them as such lets goals and actions name either side.

*See:* related L3-021; L7-035; L7-037

*Source:* Thor-Soar Agent Documentation (thor.txt) "World"

**L7-030** (Requirement, library: agent-world, status: Accepted, formerly L20-008) — ^holding-object on the world (and on the scene, where there is one) names the held object, or an object with ^object-handle none for an empty hand. It is single-valued.

*Rationale:* One gripper; the library grounds holding desireds (object-world), copies ^holding-object to look-ahead (L14-007), propagates its handle (L8-036) and marks holding desireds (L8-035).

*If violated:* Holding desireds are never grounded, copied or marked.

*Example:*

```
(<w> ^holding-object <o>) (<o> ^object-handle Mug12)
```

*Task supplies:* yes

*English form:* The agent holds at most one object at a time; "empty-handed" means it holds nothing.

*Domain rationale:* The gripper is a single resource; many preconditions depend on whether it is free.

*See:* related L8-033; L14-007; L3-113 (this row overrides it)

*Source:* Thor-Soar Agent Documentation (thor.txt) "Scene", "World"; moved from the Thor-specific sheet (L20-008) on 4 Dec 2026 because the library depends on it

**L7-032** (Requirement, library: object-world, status: Accepted) — Library rules name only the standard relations (in, on, above). Any other relation reaches the library through a declaration on the task's problem space: ^copy-relation (L14-007), ^desired-relation or ^desired-named-relation (L8-034), and ^grounding-relation &lt;r&gt; for the relations whose arguments object-world grounds. object-world's grounding rules (find-object, find-object-direct, failed-grounding, assume-successful-grounding) test one set, the declared ^grounding-relation values; a task that declares none gets no relation grounding.

*Rationale:* Keeps the library free of task vocabulary; a new relation then needs its input rules and a declaration (claude/extending-thor-soar-2026-12-03.md).

*If violated:* A task relation is ignored by the library, or a library rule fires for a relation it was not written for.

*Example:*

```
(<ps> ^name thor-world ^grounding-relation in on controlled-by stored discarded above below next-to)
```

*Task supplies:* yes

*Library rules:* object-world/find-object.soar, find-object-direct.soar, find-object/assume-successful-grounding.soar, Impasse__Operator_Tie/evaluate-operator/failed-grounding.soar (17 conditions); thor-soar/elaborations/problem-space.soar (declaration)

*English form:* Objects related by &lt;relation list&gt; may have to be found through those relations (for example a burner through the knob that controls it).

*Domain rationale:* Which relations matter for finding objects is part of the task.

*See:* related L20-041; L8-034; L14-007

*Source:* JL, 4 Dec 2026 (Thor-Soar conventions analysis; project doc claude/thor-soar-conventions-analysis-2026-12-04.md)

### Grids

**L7-033** (Requirement, library: agent-world, status: Accepted) — Grid cells. A grid world has one object per square, (&lt;objs&gt; ^cell &lt;c&gt;) (&lt;c&gt; ^type cell ^x &lt;x&gt; ^y &lt;y&gt;), or ^row ^column where the task speaks of rows and columns. The task states which way y runs (TankSoar: north is y - 1) and the grid's size (^width ^height on the grid or the world). Squares outside the grid have no cell, and a cell on the edge has no link off the grid.

*Rationale:* Every grid task is matched the same way, and rules that step from cell to cell need to know the grid's orientation and edges.

*If violated:* Rules that disagree on orientation or step off the grid.

*Example:*

```
(<c> ^type cell ^x 3 ^y 5); (<map> ^width 14 ^height 14)
```

*Task supplies:* yes

*Library rules:* None

*English form:* The world is a grid of &lt;width&gt; by &lt;height&gt; squares; north is &lt;toward smaller y&gt;.

*Domain rationale:* How a grid world is represented, with and without look-ahead.

*See:* related L7-029; L7-034; L7-038

*Source:* JL, 8 Dec 2026 (TankSoar; SoarGroup/tank-soar docs/grid-conventions-proposal.md)

**L7-034** (Requirement, library: agent-world, selection-world, status: Accepted) — Grid topology is static. Cell coordinates and adjacency never change. A cell that carries only its coordinates, its adjacency and other constant properties is ^static true (L7-028). A generator never puts a changing attribute on a cell of a task with look-ahead (L7-037).

*Rationale:* Static cells and their links are shared by every look-ahead copy (L7-028), so a look-ahead step copies only what changes; copying a grid is expensive.

*If violated:* Look-ahead copies every cell (cost), or links that point back into the original world (error).

*Example:*

```
(<c> ^x 2 ^y 1 ^static true ^east <c3> ^south <c4>)
```

*Task supplies:* yes

*Library rules:* selection-world world copy (static objects)

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* How a grid world is represented, with and without look-ahead.

*See:* related L7-028; L7-035; L7-037

*Source:* JL, 8 Dec 2026 (TankSoar; SoarGroup/tank-soar docs/grid-conventions-proposal.md)

**L7-035** (Requirement, library: agent-world, selection-world, status: Accepted) — Directed adjacency as direct links. Adjacency with a direction is written as direct attributes on the cell, (&lt;c&gt; ^north &lt;n&gt; ^east &lt;e&gt; ^south &lt;s&gt; ^west &lt;w&gt;), with 8 neighbours also ^north-east, ^south-east, ^south-west, ^north-west. This overrides L7-015 and L7-016. It is allowed only when every cell is static (L7-034) or perceived (L7-040): such cells are shared, never copied, so the links stay correct in every look-ahead copy. Undirected adjacency stays an adjacent relation declared ^share-relation (L7-028). A task uses one form or the other; existing tasks keep theirs.

*Rationale:* A direct link is one attribute test with no relation to copy or join; it is correct in a copy only when the cell it points to is not copied.

*If violated:* Links in a copied world that point to the original neighbours.

*Example:*

```
(<c22> ^north <c21> ^east <c32> ^south <c23> ^west <c12>)
```

*Task supplies:* yes

*Library rules:* None

*English form:* Each square touches the squares north, east, south and west of it.

*Domain rationale:* How a grid world is represented, with and without look-ahead.

*See:* related L7-028; L7-034; L7-040; L7-015, L7-016 (this row overrides them)

*Source:* JL, 8 Dec 2026 (TankSoar; SoarGroup/tank-soar docs/grid-conventions-proposal.md)

**L7-036** (Requirement, library: agent-world, status: Accepted) — Grid matching hints. A grid task declares ^cell with production optimize-attribute sized width x height (an application of L3-095 and L11-009).

*Rationale:* Rules and chunks that test several cells at once would otherwise be joined before the tests that narrow them.

*If violated:* Slow matching; with learning, memory exhaustion (L11-009).

*Example:* production optimize-attribute cell 196

*Task supplies:* yes

*Library rules:* None

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* How a grid world is represented, with and without look-ahead.

*See:* related L3-095; L11-009

*Source:* JL, 8 Dec 2026 (TankSoar; SoarGroup/tank-soar docs/grid-conventions-proposal.md)

**L7-037** (Requirement, library: agent-world, selection-world, status: Accepted) — With look-ahead, changing state is never on a grid cell. What occupies a square, or a property that changes (a tile, a piece, the agent, a mark, a visited count), belongs to the occupant: a copied relation between the occupant and the cell (^copy-relation at), or an attribute of the occupant whose value is a static cell ((&lt;tank&gt; ^at &lt;c&gt;)), which is safe because the cell is not copied (this overrides L7-015 and L7-016). The cells, their links and the grid are shared by every copy.

*Rationale:* Keeps the cells static (L7-034), so one look-ahead step copies only the objects and relations that change.

*If violated:* Every cell copied at every look-ahead step.

*Example:*

```
(<w> ^at <r>) (<r> ^argument1 <tile> ^argument2 <c22>); or (<tank> ^at <c22>)
```

*Task supplies:* yes

*Library rules:* None

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* How a grid world is represented, with and without look-ahead.

*See:* related L7-028; L7-034; L7-038; L7-039; L7-015, L7-016 (this row overrides them)

*Source:* JL, 8 Dec 2026 (TankSoar; SoarGroup/tank-soar docs/grid-conventions-proposal.md)

**L7-038** (Requirement, library: agent-world, status: Accepted) — Grid terrain that changes. If a property of squares can change during the task (a wall that can be destroyed, food that is eaten), it is an object or a relation per changing square (food at a cell), not an attribute of the cell, so the cell stays static (L7-034).

*Rationale:* Keeps cells static when only some squares change.

*If violated:* Every cell copied because one property of some squares changes.

*Example:*

```
(<objs> ^food <f>) (<w> ^at <r>) (<r> ^argument1 <f> ^argument2 <c>)
```

*Task supplies:* yes

*Library rules:* None

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* How a grid world is represented, with and without look-ahead.

*See:* related L7-034; L7-037

*Source:* JL, 8 Dec 2026 (TankSoar; SoarGroup/tank-soar docs/grid-conventions-proposal.md)

**L7-039** (Choice, library: agent-world, status: Accepted) — Without look-ahead, grid cells may hold changing information. In a task with no look-ahead nothing is copied, so cells may hold attributes that operators change (^visited, ^content), and links may still be direct (L7-035); cells are then not static. The task declares that it has no look-ahead (TankSoar TS-013), and a generator checks that no operator can be evaluated by look-ahead (the test of L7-022) before using this form; if look-ahead is added later, the task moves to L7-037 and L7-038.

*Rationale:* With no copying, the simplest representation costs nothing.

*If violated:* A task that later gains look-ahead copies every cell, with links that point back into the original world.

*Example:*

```
(<c> ^x 4 ^y 7 ^visited true ^north <n>)
```

*Task supplies:* yes

*Library rules:* None

*English form:* The agent does not look ahead.

*Domain rationale:* How a grid world is represented, with and without look-ahead.

*See:* related L7-022; L7-034; L7-037

*Source:* JL, 8 Dec 2026 (TankSoar; SoarGroup/tank-soar docs/grid-conventions-proposal.md)

**L7-040** (Requirement, library: agent-world, selection-world, status: Accepted) — A map built from perception is part of the world, marked perceived. A map that an agent builds from what it senses (TankSoar's map of terrain seen by radar) stays in the world, (&lt;w&gt; ^map &lt;m&gt;), and the map and its cells are marked ^perceived true. Such an object is changed only by perception rules in the real state, never by an operator, and a look-ahead copy treats it as a static object (L7-028): the copy holds the same identifier and the copy map maps it to itself, so its links stay correct and nothing of it is copied. A look-ahead sees the map as currently known.

*Rationale:* The map is the agent's knowledge of the world; sharing it keeps look-ahead correct and cheap.

*If violated:* Look-ahead copies the map, with links into the original world.

*Example:*

```
(<w> ^map <m>) (<m> ^perceived true ^cell <c>) (<c> ^perceived true ^content unknown ^north <n>)
```

*Task supplies:* yes

*Library rules:* selection-world world copy: share ^perceived true objects (to be written; needed only when a task with a perceived map uses look-ahead)

*English form:* The agent keeps a map of what it has seen.

*Domain rationale:* How a grid world is represented, with and without look-ahead.

*See:* related L7-028; L7-035; L7-041

*Source:* JL, 8 Dec 2026 (TankSoar; SoarGroup/tank-soar docs/grid-conventions-proposal.md)

**L7-041** (Requirement, library: agent-world, status: Accepted) — Unknown and revision in a perceived map. A remembered cell's content starts as unknown, is set when first sensed, and is revised only for a property the task says can change (L7-038). Things that move (tanks, missiles) are never stored in the map.

*Rationale:* The map holds knowledge that stays true; moving things are sensed, not remembered.

*If violated:* Stale positions of moving things treated as facts.

*Example:*

```
(<c> ^content unknown) becomes (<c> ^content obstacle) the first time the radar sees it
```

*Task supplies:* yes

*Library rules:* None

*English form:* At first every square is unknown; the first time it sees a square, it records what is there.

*Domain rationale:* How a grid world is represented, with and without look-ahead.

*See:* related L7-040

*Source:* JL, 8 Dec 2026 (TankSoar; SoarGroup/tank-soar docs/grid-conventions-proposal.md)

**L7-042** (Requirement, library: agent-world, status: Accepted) — Egocentric to absolute directions. Where senses and actions are relative to the agent's facing, a direction table on the top state (^directions.facing with ^forward ^backward ^left ^right for each absolute facing) turns relative directions into absolute ones and back. The agent's place (its cell and its facing) is an elaboration. Sensed positions (a radar's distance and column) become cells by walking the links from the agent's cell, never by arithmetic on identifiers.

*Rationale:* One table serves every rule that relates senses or actions to the grid.

*If violated:* Rules that hard-code each facing, or that misplace what is sensed.

*Example:*

```
(<f> ^name east ^forward east ^backward west ^left north ^right south)
```

*Task supplies:* yes

*Library rules:* None

*English form:* Directions it senses and moves in are relative to the way it faces.

*Domain rationale:* How a grid world is represented, with and without look-ahead.

*See:* related L7-035; TankSoar TS-007, TS-008

*Source:* JL, 8 Dec 2026 (TankSoar; SoarGroup/tank-soar docs/grid-conventions-proposal.md)

**L7-043** (Requirement, library: agent-world, status: Accepted) — Grid distance and steps. Distance is Manhattan (4 neighbours) or Chebyshev (8 neighbours), compared on ^x ^y. The step toward a target is an elaboration per direction (the target's x or y is beyond the agent's), filtered by what blocks the step. Route planning (a path around obstacles) is a method the task states; it is not assumed.

*Rationale:* Simple steps are cheap; a route method is a task's choice.

*If violated:* A step that is taken where it is blocked, or route planning assumed where none was stated.

*Example:*

```
(<s> ^step-toward east) when (<target> ^x > <x>)
```

*Task supplies:* yes

*Library rules:* None

*English form:* It moves toward &lt;the target&gt; one square at a time.

*Domain rationale:* How a grid world is represented, with and without look-ahead.

*See:* related L7-033; L7-035

*Source:* JL, 8 Dec 2026 (TankSoar; SoarGroup/tank-soar docs/grid-conventions-proposal.md)

**L7-044** (Requirement, library: agent-world, status: Accepted) — Grid size. A grid task states its size (L7-033). A generator warns when a grid has more than 1,000 cells (about 6,000 WMEs with 4 links each).

*Rationale:* The cost of a grid is (cells x links) WMEs once, plus matching.

*If violated:* A task that is slow or large without the reason being visible.

*Example:* TankSoar: 196 cells, about 1,200 WMEs

*Task supplies:* no

*Library rules:* None

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* How a grid world is represented, with and without look-ahead.

*See:* related L7-033; L7-036

*Source:* JL, 8 Dec 2026 (TankSoar; SoarGroup/tank-soar docs/grid-conventions-proposal.md)

## L8 Desireds

How goals are represented as desireds, and the library's bookkeeping for them.

### Desireds

**L8-001** (Requirement, library: agent-world, status: Accepted, formerly W-DES-001) — A state's goal is ^desireds &lt;ds&gt;: one or more ^desired structures, all of which must be achieved (a conjunction), with ^desired-count. Two desireds can instead be alternatives, either of which suffices (a disjunction, L8-012). Success and failure are signalled on the state as ^success &lt;ds&gt;, ^failure &lt;ds&gt; and the like, where &lt;ds&gt; is the state's own ^desireds.

*Rationale:* Uniform goal representation used by MEA, look-ahead and halting.

*If violated:* no goal detection

*Task supplies:* yes

*Library rules:* achieved-desireds.soar count rules

*English form:* The goal is that all of the following hold: &lt;goal 1&gt;; &lt;goal 2&gt;; ...

*Domain rationale:* A task is finished when every one of its goals holds at once.

*See:* related L8-012

*Source:* Thor-Soar Agent Documentation (thor.txt) "Desireds"

**L8-002** (Requirement, library: agent-world, status: Accepted, formerly W-DES-002) — The task creates the top state's ^desireds (from interaction with the outside world, or in Thor by elaborations chosen by ^flags.desired-selection).

*Rationale:* The library never creates task goals.

*If violated:* agent has nothing to do

*Task supplies:* yes

*English form:* The goal comes from &lt;the instruction | the task description&gt;.

*Domain rationale:* Where the goal comes from is part of the task.

*Source:* Thor-Soar Agent Documentation (thor.txt) "Desireds"; agent-world/initialize-agent-world.soar (creates none)

**L8-003** (Requirement, library: agent-world, status: Accepted, formerly W-DES-003) — Every desireds structure has ^desired-count equal to its number of ^desired, set when the structure is created. The library never computes it. An operator that adds a desired at run time raises ^desired-count in the same application (L18-001; Thor-Soar's add-close-doors-desired and create-object-state-desired).

*Rationale:* Count rules compare achieved counts to desired-count.

*If violated:* success/preconditions never detected or detected early

*Example:*

```
(<desireds> ^desired <d1> <d2> ^desired-count 2)
```

*Task supplies:* yes

*Library rules:* all desired-count rules

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L14-067 (overrides this row for the desired added after a failed grounding)

*Source:* Thor-Soar Agent Documentation (thor.txt) "Desireds" ^desired-count; agent-world/elaborations/achieved-desireds.soar, achieved-desired-operators.soar

**L8-004** (Requirement, library: agent-world, status: Accepted, formerly W-DES-004) — A desireds structure has at most 10 ^desired: the library's counting rules cover ^desired-count 0 to 10 for state desireds and for operator preconditions, every achieved/unachieved split. A desireds with ^desired-count above 10 makes the library print an ERROR line and interrupt.

*Rationale:* Counting is done by enumerated rules, not arithmetic.

*If violated:* no counts, no success, no pre-conditions-satisfied

*Task supplies:* yes

*Library rules:* agent-world\*elaborate\*desired-count0..10\*achieved-k, agent-world\*elaborate\*operator\*desired-count0..10\*achieved-k (count rules); agent-world\*elaborate\*desired-count\*too-many, agent-world\*elaborate\*operator\*desired-count\*too-many

*English form:*

```
(no English; a task with more than 10 goals at once is split into phases, L8-026)
```

*Domain rationale:* Library limit.

*Source:* agent-world/elaborations/achieved-desireds.soar; achieved-desired-operators.soar

**L8-005** (Requirement, library: agent-world, status: Accepted, formerly W-DES-005) — Each ^desired states exactly one relation or one property of one object. Several properties are never combined in one desired.

*Rationale:* Library achievement rules mark a desired achieved when any one non-handle attribute matches, so multiple properties behave as a disjunction.

*If violated:* desired reported achieved when only one property holds

*Task supplies:* yes

*Library rules:* agent-world\*elaborate\*operator\*acheived-desired\*handle

*English form:* Each goal states one fact: one property of one object, or one relation between two objects.

*Domain rationale:* Goals that state one fact each can be checked and achieved one at a time.

*Source:* Thor-Soar Agent Documentation (thor.txt) "Desireds" ^desired, ^object; agent-world/elaborations/achieved-desired-operators.soar:...\*acheived-desired\*handle

**L8-006** (Requirement, library: agent-world, status: Accepted, formerly W-DES-006) — An object desired, (&lt;d&gt; ^object &lt;o&gt;), is a partial description: ^object-handle and the one property to achieve (for example ^sliced true). &lt;o&gt; is never the identifier of a world object.

*Rationale:* Desireds describe changes and link to world by handle.

*If violated:* goal structures confused with state; look-ahead copies break

*Example:*

```
(<d> ^object <o>) (<o> ^object-handle Potato50 ^sliced true)
```

*Task supplies:* yes

*Library rules:* agent-world\*elaborate\*operator\*acheived-desired\*handle

*English form:* Goal: &lt;object&gt; is &lt;property value&gt; (for example the potato is sliced).

*Domain rationale:* A goal about an object names the object and the one property it must have.

*Source:* Thor-Soar Agent Documentation (thor.txt) "Desireds" ^object; clean-object proposal discussion

**L8-007** (Library definition, library: agent-world, status: Accepted, formerly W-DES-007) — In a desired object the attributes object-handle, duplicate-of, anchored and origin-object-handle are bookkeeping; every other attribute is the property to achieve.

*Rationale:* Achievement rules use a variable attribute excluding these.

*If violated:* bookkeeping attributes treated as goal properties

*Library rules:* achievement rules

*Source:* agent-world/elaborations/achieved-desireds.soar, achieved-desired-operators.soar

**L8-008** (Requirement, library: agent-world, status: Accepted, formerly W-DES-008) — A desired object with only ^object-handle and ^anchored true means that the object must be grounded; it is achieved when an anchored world object has that handle.

*Rationale:* Expresses grounding preconditions.

*Library rules:* same

*See:* related L13-006 (overlap)

*Source:* agent-world/elaborations/achieved-desired-operators.soar:agent-world\*elaborate\*operator\*acheived-desired\*handle\*anchored-only

**L8-009** (Requirement, library: agent-world, status: Accepted, formerly W-DES-009) — A relation desired, (&lt;d&gt; ^&lt;relation&gt; &lt;r&gt;), has only ^argument1.object-handle and ^argument2.object-handle. Further constraints on the arguments go in separate object desireds with the same handle, or in ^world-context.

*Rationale:* Relation desireds are matched by handle against world relations.

*If violated:* relation desireds cannot be achieved/grounded

*Task supplies:* yes

*English form:* Goal: &lt;X&gt; is &lt;relation&gt; &lt;Y&gt;; further conditions on X or Y are stated as separate goals.

*Domain rationale:* Each goal is one fact.

*Source:* Thor-Soar Agent Documentation (thor.txt) "Desireds" ^in/on

**L8-010** (Requirement, library: agent-world, object-world, status: Accepted, formerly W-DES-010) — When the specific object is not known, a desired uses a placeholder object-handle, and ^desireds.world-context (shaped like a world: ^objects.object with the same placeholder handle and the constraining properties) constrains how the placeholder is grounded.

*Rationale:* Delay grounding until needed.

*If violated:* ungroundable desireds

*Example:*

```
(<desireds> ^desired.holding-object.object-handle |unanchored-object-egg-handle| ^world-context.objects.object <e>)(<e> ^class egg ^object-handle |unanchored-object-egg-handle| ^anchored false)
```

*Task supplies:* yes

*Library rules:* object-world\*elaborate\*world-context\*world

*English form:* Goal about any object of class &lt;class&gt; (for example any egg): &lt;goal&gt;.

*Domain rationale:* Some goals name a kind of object rather than a particular one; the agent picks one.

*Source:* Thor-Soar Agent Documentation (thor.txt) "Desireds" ^world-context

**L8-011** (Library definition, library: object-world, status: Accepted, formerly W-DES-011) — When a state's ^desireds, or its selected operator's ^desireds, has ^world-context &lt;wc&gt;, the library adds (&lt;s&gt; ^world &lt;wc&gt;) and marks &lt;wc&gt; ^anchored-world false, so that rules can match the ungrounded structure.

*Rationale:* World-context is treated as a constraint world.

*Library rules:* object-world\*elaborate\*create-world-from\*desired-world-context; object-world\*elaborate\*world-context\*world; ...\*anchored-false

*Source:* object-world/elaborations/world-context.soar (all 4 rules)

**L8-012** (Requirement, library: agent-world, selection-world, status: Accepted, formerly W-DES-012) — Two desireds are alternatives (a disjunction) when each has ^disjunction pointing to the other; both are members of the same ^desireds and both count in ^desired-count. When one is achieved the library marks the other achieved and rejects its ^unachieved, so every desired stays in exactly one of the two (L8-019). The link must be given in both directions: the library propagates only from the achieved side. Three or more alternatives need every pair linked. Only single desireds can be alternatives: a conjunction as one alternative ((A and B) or C) cannot be expressed.

*Rationale:* Either alternative satisfies the conjunction.

*Task supplies:* yes

*Library rules:* agent-world\*elaborate\*state\*achieved-desired\*disjunction; thor-soar\*elaborate\*operator\*achieved-desired\*disjunction; selection-world\*elaborate\*evaluate-operator\*copy-desired-disjunction

*English form:* Either &lt;goal A&gt; or &lt;goal B&gt; (one is enough).

*Domain rationale:* Some tasks accept alternative outcomes.

*See:* related L8-001; L8-019; L8-021

*Source:* Thor-Soar Agent Documentation (thor.txt) "Disjunction"; agent-world/elaborations/achieved-desireds.soar:agent-world\*elaborate\*state\*achieved-desired\*disjunction

**L8-013** (Requirement, library: agent-world, status: Accepted, formerly W-DES-013) — ^next-desireds &lt;ds2&gt; on a desireds structure names the phase to pursue once every desired of the current one is achieved. A chain of desireds linked this way is a sequence of phases (L8-026); a chain whose last phase points back to an earlier one is a loop (L8-027). The state's ^desireds is always the current phase.

*Rationale:* Represents step-by-step procedures.

*Task supplies:* yes

*Library rules:* agent-world\*propose\*next-desireds, agent-world\*apply\*next-desireds (agent-world/next-desireds.soar); agent-world\*elaborate\*operator\*acheived-all-next-desireds (operator preconditions)

*English form:* First achieve &lt;phase 1 goals&gt;; then &lt;phase 2 goals&gt;; ...

*Domain rationale:* Some tasks are sequences of stages, each with its own goals.

*See:* related L8-026, L8-027, L8-028, L8-029, L8-030, L9-024

*Source:* Thor-Soar Agent Documentation (thor.txt) "Desireds" ^next-desireds; cCTO section

**L8-014** (Library definition, library: agent-world, status: Accepted, formerly W-DES-014) — Other desired kinds handled by the library: ^info.unanchored-object.object-handle (achieved when world.info has the same unanchored-object and an ^anchored-object), ^learn task-goal ^task (achieved by ^events.learning-event of that type/task), and ^executed-action.action-handle (achieved by ^events.executed-action with that handle).

*Rationale:* Knowledge, learning and action goals.

*Library rules:* listed rules

*See:* related L13-022

*Source:* agent-world/elaborations/achieved-desireds.soar (info, learn, executed-action rules); achieved-desired-operators.soar:...\*info

**L8-015** (Library definition, library: agent-world, status: Accepted, formerly W-DES-015) — ^super-desireds on a state accumulates every ^desired of that state's ^desireds and of all superstates' ^super-desireds; it is created in operator substates (^attribute operator, i.e. ties and no-changes) except under evaluate-operator.

*Rationale:* Lets substates know all goals being pursued above.

*Library rules:* agent-world\*elaborate\*super-desireds\*substate\*super-desireds\*desired; agent-world\*elaborate\*super-desireds\*substate\*desired

*Source:* agent-world/elaborations/_all.soar:agent-world\*elaborate\*substate\*super-desireds; super-desireds.soar

**L8-016** (Reserved, library: agent-world, status: Accepted, formerly W-DES-016) — A desired uses only the forms the look-ahead copy preserves: ^object, ^holding-object, a relation with ^argument1.object-handle and ^argument2.object-handle, ^selection-value, ^learn, ^executed-action, ^info, ^self and ^disjunction. Any other desired attribute is absent from look-ahead desireds.

*Rationale:* Only these are copied into the look-ahead desireds.

*If violated:* look-ahead evaluates against a different goal than the real one

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Which goal forms the look-ahead can test; a generator constraint.

*See:* related L15-015 (overlap)

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*elaborate\*evaluate-operator\*copy-desired\*

**L8-026** (Requirement, library: agent-world, status: Accepted) — Phases. A task, or a composite operator's effect, made of stages is a chain of desireds linked by ^next-desireds: the first is the initial ^desireds (or ^effect-desireds), the last has no ^next-desireds. The chain's desireds are templates: each phase entered becomes a fresh copy, and the templates are never current and must not be changed while in use. The goal is achieved when the last phase is achieved.

*Rationale:* Step-by-step goals; a fresh copy starts with no achievement flags whatever their support; templates stay clean for loops.

*If violated:* flags from an earlier phase or pass carry over; a changed template in a substate removes it (GDS)

*Task supplies:* yes

*Library rules:* agent-world/next-desireds.soar

*English form:* In stages: first &lt;stage 1&gt;; then &lt;stage 2&gt;; ...; finally &lt;stage n&gt;.

*Domain rationale:* Some goals or actions are sequences of stages.

*See:* related L8-013, L8-027, L9-024, L19-001

*Source:* JL, 24 Nov 2026

**L8-027** (Requirement, library: agent-world, selection-world, status: Accepted) — Loops. A repeating sequence closes its chain: the last phase's ^next-desireds points back to an earlier phase, the loop start, which carries ^loop-start true. A phase that comes round again is judged afresh from the world (a new copy). Without termination desireds or a repeat count the loop never ends.

*Rationale:* Repeating procedures; the loop start marks a pass for the repeat count and stops the recursive look-ahead copy of a chain.

*If violated:* without ^loop-start the repeat count is not lowered

*Task supplies:* yes

*Library rules:* agent-world\*apply\*next-desireds\*repeat-count; selection-world\*elaborate\*evaluate-operator\*look-ahead-operator\*copy\*next-desireds\*loop-start

*English form:* Repeat &lt;stages&gt; (again and again).

*Domain rationale:* Some tasks repeat a sequence.

*See:* related L8-013, L8-026, L8-028, L8-029

*Source:* JL, 24 Nov 2026

**L8-028** (Requirement, library: agent-world, status: Accepted) — Termination. The state that holds a loop may have ^termination-desireds &lt;t&gt;, a desireds structure. On the top state the task's initialization creates it; in an operator-implementation substate the library makes a local copy of the super-operator's ^termination-desireds. The library counts it like ^desireds, and the task's achievement rules match ^&lt;&lt; desireds termination-desireds &gt;&gt;. When &lt;t&gt; is achieved, the state's goal is achieved whatever phase is current: the task completes on the top state; the operator's implementation is done in a substate.

*Rationale:* An end condition that does not depend on the phase; on the state that holds the loop, not on each phase.

*If violated:* task rules that match only ^desireds never mark the termination desireds, so the loop does not end

*Task supplies:* yes

*Library rules:* achieved-desireds.soar (count rules); agent-world\*propose\*goal-completed\*termination; agent-world\*propose\*implementation-completed\*termination; generic-operator \*termination-desireds

*English form:* Until &lt;condition&gt;.

*Domain rationale:* A repetition ends when a condition holds.

*See:* related L8-027, L8-029, L9-017, L19-001

*Source:* JL, 24 Nov 2026

**L8-029** (Requirement, library: agent-world, status: Accepted) — Repeat count. The state that holds a loop may have ^repeat-count N (top state: from the task's initialization; substate: from the super-operator), the number of passes still to run, counting the current one. Each return to the loop start lowers it by 1; when it would reach 0 the loop does not return and the count is 0, and the state's goal is achieved. Termination desireds and a repeat count can be combined: whichever is met first ends the loop.

*Rationale:* Counting down makes 0 the end condition in every case.

*Task supplies:* yes

*Library rules:* agent-world\*apply\*next-desireds\*repeat-count; \*substate\*progress\*...; agent-world\*propose\*goal-completed\*repeat-count; agent-world\*propose\*implementation-completed\*repeat-count

*English form:* &lt;N&gt; times.

*Domain rationale:* A repetition may run a fixed number of times.

*See:* related L8-027, L8-028, L9-017, L19-001

*Source:* JL, 24 Nov 2026

**L8-030** (Guidance, library: agent-world, status: Accepted) — From English. When a task or an operator's effect is described in stages (first ..., then ..., after that ..., finally ...), each stage is a phase, chained in order (L8-026). When it repeats (repeat, again, keep ..., each time), the repeated stages are a loop (L8-027). 'Until &lt;condition&gt;' gives the termination desireds (L8-028); 'N times' gives ^repeat-count N (L8-029). With neither, the loop is endless, and the description should say so.

*Rationale:* The generators map sequential and repeating English onto one representation.

*Task supplies:* yes

*English form:* Stages and repetition are written as: "first ..., then ..., finally ..."; "repeat ..."; "until ..."; "N times". A repetition with neither "until" nor a count runs forever, and the English says so.

*Domain rationale:* The English forms that map to phases, loops, termination and repeat counts.

*See:* related L8-026 to L8-029

*Source:* JL, 24 Nov 2026

**L8-031** (Choice, library: agent-world, status: Accepted) — Run mode. ^flags.run-mode on the top state says how the agent's run ends: single-task (the default, also when the flag is absent), ongoing or environment-end. Every task ends through goal-completed, on success and on failure (with ^result failure), in every mode (L19-001): it writes the end message, reports in testing mode, stores in semantic memory and cleans up the top state (L19-002, L19-003). Its last step ends a single-task run with (halt), so Soar makes its final RL update; an ongoing agent goes on to its next task, except when its desireds come from elaboration (L19-004), which also halts. environment-end is for an environment that signals that the task instance has ended (L3-093): the run ends on that signal and not on the agent's own goal. The task turns the signal into ^environment-ended true on the top state. Until then goal-completed is rejected; when the task has succeeded or failed, the task operators are rejected too, so the agent waits and does not undo its goal, and it goes on if the goal stops holding. At the signal goal-completed ends the task as usual when it has succeeded or failed; when it has done neither, it ends the task with ^ending environment and ^result failure (a success when the desireds are standing and hold, L8-038). The top state is not declared stuck in this mode (L19-007), so use it only where the environment always sends the signal. Error stops (L3-053) still interrupt in every mode. A constraint failure directly under the top state halts at once, without goal-completed (L4-007).

*Rationale:* Soar makes the last RL update of an episode only on halt; interrupt skips it, so with interrupt the move that ends a task is never credited with the terminal reward. An ongoing agent must not stop when one task ends.

*If violated:* single-task run ended with interrupt: RL agents never learn the terminal reward (mac-rl world version: no learned value below -0.003 in 3,000 episodes); ongoing agent without the flag: it halts after its first task

*Example:* single-task: no flag needed; ongoing: (&lt;s&gt; ^flags &lt;f&gt;) (&lt;f&gt; ^run-mode ongoing) on the top state, written by the task's initialization or copied from the input link

*Task supplies:* ^flag-override.run-mode for ongoing and environment-end; for environment-end also a rule that makes ^environment-ended true from the signal

*Library rules:* agent-world\*propose\*goal-completed\*failure; agent-world\*compare\*goal-completed\*task-operator; agent-world\*apply\*goal-completed\*write\*success, \*termination, \*repeat-count, \*failure; agent-world\*apply\*goal-completed\*clean-up-topstate\*halt\*single-task, \*halt\*desireds-elaboration (v2.49; before: five halt rules in selection-world/elaborations/top-state.soar, removed); agent-world\*propose\*goal-completed\*environment\*failure, \*environment\*standing; agent-world\*compare\*goal-completed\*environment-end\*reject, \*environment-end\*task-operator\*reject; agent-world\*apply\*goal-completed\*write\*environment, \*write\*environment\*failure (v2.69)

*English form:* The agent &lt;does one task and stops | takes task after task | stops when the environment says that the task has ended&gt;.

*Domain rationale:* Whether a run ends with the task is a setting of the agent.

*See:* related L8-025, L8-028, L8-029, L14-005, L19-001, L3-053; L0-114 (general form); L3-105 (general form); L3-093 (environments that signal the end); L4-007

*Source:* JL, 29 Nov 2026

**L8-032** (Guidance, library: agent-world, status: Accepted) — Goals over every object of a kind. A goal stated over all the objects of a kind ('all the red blocks are on a red location', 'all blocks are placed', 'all the blocks are on a destination bank') is given as one desired per object, (&lt;d&gt; ^object &lt;o&gt;) (&lt;o&gt; ^object-handle &lt;h&gt; ^&lt;part&gt; true), with task elaborations that set ^&lt;part&gt; true on each object that meets its part of the goal: one elaboration per object, testing the object's handle as a constant. ^&lt;part&gt; is a derived attribute, never copied into a look-ahead world, and objects of that kind are not static (L7-028). With more than one desired, ^desired is declared above the other matching hints (L11-009). A goal over more than 10 objects (L8-004), or over interchangeable objects kept as counts (L7-027), keeps a single desired (^goal-met true on the task object). Goals that a desired cannot state. A desired is matched as a conjunction of positive facts: an object's attribute values, ^holding-object, or a relation of two arguments. A goal with a negation, a count, alternatives (other than ^disjunction, L8-016) or a relation of three arguments is one desired on the task object, (&lt;d&gt; ^object &lt;t&gt;) (&lt;t&gt; ^object-handle &lt;task-handle&gt; ^goal-met true), and task elaborations derive ^goal-met on the task object in the world. ^goal-met always has a value, true or false (as L6-020 asks of flags): one rule gives true and at least one gives false, each from positive structure or a maintained count (L3-100, L5-008), so that a learned rule keeps the reason why the goal is not met (L8-035). A negation is stated by what is true instead: not "the cup is not on the table", but where the cup may be, or a maintained mark or count of what is on the table.

*Rationale:*

```
The library's achieved and unachieved counts then show progress: iterative deepening starts at the number unachieved and the progress score sees each object that reaches its place. With one desired the count is 0 or 1, every move is chosen by uninformed look-ahead to the full solution depth, and the first two-step success can win over a one-step one (Rosie sorting: 6 moves where 3 do). Where it helps most (guidance, not a condition the generator tests): each operator advances at most one object's part and no operator undoes a satisfied object, so the achieved count tracks the distance to the goal (Rosie n-kings, n-rooks, n-queens, n-knights: 30 to 100 times fewer decisions; n-knights from failure to success). It helps less where moves cannot be undone but long stretches of moves achieve nothing (frogs-and-toads, 8-men-on-a-raft: modest gains), not at all where the solution is short or one move changes several objects' parts (sorting, king-stacking-frogs: unchanged), and not where every solution must undo achieved parts, as a boat that must return does (jealous-husbands, jealous-wives, 4-corner-knights: fail with and without it). In the measured tasks it never made a task worse.
One elaboration per object (30 Nov 2026): with one rule over a variable object, a rule learned from a success left each desired's handle a variable, and several desireds could then match one object; the inequalities between desireds that the library's counting rules test are lost in the learned rule (the kernel defect ebc-lost-constraints, L11-010). English towers-of-hanoi learned 'small to c succeeds' with only the large disk on c and, with learning, made no move in 30,000 decisions; WorldSpec goose-fox-beans the same. With the handle as a constant both solve (Hanoi 6,154-9,165 decisions, fox 1,608-2,721). Static objects (30 Nov 2026): a look-ahead shares a static object with the real world, so the look-ahead wrote ^<part> onto the real objects (vacuum-world made no move).
```

*If violated:* slow search; longer plans than needed

*Example:*

```
(<d1-o> ^object-handle red-block-4 ^sorted true) ... (<d6-o> ^object-handle blue-block-9 ^sorted true); sp {sorting*elaborate*block*sorted ... (<b> ^type block ^color <c>) (<l> ^type location ^color <c>) (<on> ^argument1 <b> ^argument2 <l>) --> (<b> ^sorted true)}
```

*Task supplies:* yes

*Library rules:* None (object-property desireds, L8-022)

*English form:* Goal: every &lt;kind&gt; &lt;condition&gt; (for example every red block is on a red location).

*Domain rationale:* A goal over all objects of a kind is checked object by object.

*See:* related L8-004, L8-005, L8-022, L8-023, L7-027, L16-014; L3-110 (general form); L7-028, L11-009, L11-010; L3-100; L5-008; L6-020; L8-016; L8-035

*Source:* JL, 29 Nov 2026

**L8-033** (Requirement, library: agent-world, status: Accepted, formerly L20-009) — A holding desired is (&lt;d&gt; ^holding-object.object-handle &lt;h&gt;), or &lt;h&gt; none for an empty hand.

*Rationale:* Gripper goals; the form the library grounds, copies and marks (L7-030).

*If violated:* Holding goals are not recognized.

*Example:*

```
(<d> ^holding-object.object-handle unanchored-mug-handle1)
```

*Task supplies:* yes

*English form:* Goal: the agent holds &lt;object&gt; / the agent's hand is empty.

*Domain rationale:* Holding is a goal like any other fact.

*See:* related L7-030; L8-034

*Source:* Thor-Soar Agent Documentation (thor.txt) "Desireds" ^holding-object; moved from the Thor-specific sheet (L20-009) on 4 Dec 2026

**L8-037** (Requirement, library: agent-world, object-world, status: Accepted) — A handle, not an identifier, names an object. One handle can appear under several identifiers in the same desireds (a desired object, a relation argument, a held object) and in several phases. A rule that records something about the object, such as a failed grounding, a re-grounding or a grounded handle, acts on every identifier with that handle. A task uses one task handle for one object in every phase, and different handles for different objects.

*Rationale:* Otherwise one identifier is updated and another with the same handle is not.

*If violated:* Thor-Soar, 4 Dec 2026: a failed grounding marked only the find-object's own argument; the other find-object for the same bread stayed and was chosen at random against the task operator.

*Task supplies:* yes

*Library rules:* object-world\*apply\*failed-grounding\*world\*same-handle, \*same-handle\*relation; agent-world\*elaborate\*desired-handle\*propagate; thor-soar\*apply\*remove-destroyed-object\*reground\*desired-object, \*desired-relation

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L8-036; L13-017; L20-050

*Source:* JL, 4 Dec 2026 (Thor-Soar conventions analysis; project doc claude/thor-soar-conventions-analysis-2026-12-04.md)

**L8-038** (Choice, library: agent-world, status: Accepted) — Standing desireds. A desireds structure marked ^standing true holds conditions to keep for the whole run, not a goal to reach: achieving all of them does not end the task, and losing one makes it unachieved again (achievement is elaborated, L8-019). ^standing is always true or false on a state's desireds: the library gives false to desireds that are not marked true (L3-052, L6-020). Look-ahead returns no success when they are all achieved (L14-076). agent-world\*propose\*goal-completed tests ^standing false, so it is not proposed for standing desireds; termination desireds (L8-028), a repeat count of 0 (L8-029) and ^failure (L19-001) still end the task. Standing is marked on the whole structure, not on single desireds; the agent is ongoing (L8-031).

*Rationale:* An agent in a world with no end state (a TankSoar tank, which plays until the game ends) keeps conditions true, such as health and energy above thresholds; with ordinary desireds it would end its task, and with desireds from elaboration halt (L19-004), the first time all were achieved.

*If violated:* The agent ends its task or halts as soon as every condition holds once, and does nothing more.

*Example:*

```
(<desireds> ^standing true ^desired <d1> <d2>) on the top state; with every desired achieved goal-completed is not proposed and the state no-change selects wait (L9-025).
```

*Task supplies:* yes

*Library rules:* agent-world\*elaborate\*state\*desireds\*standing\*false; agent-world\*propose\*goal-completed

*English form:* The agent keeps &lt;conditions&gt; true for as long as it runs.

*Domain rationale:* Whether reaching a condition ends a task or only satisfies it for now is part of the task.

*See:* related L8-019, L8-028, L8-029, L8-031, L19-001, L19-004; TankSoar TS-014

*Source:* JL, 8 Dec 2026 (TankSoar mea-bot, SoarGroup/tank-soar docs/conventions.md TS-014)

### Desireds bookkeeping

**L8-018** (Requirement, library: agent-world, status: Accepted, formerly W-DBK-002) — The library marks a state's object-property, relation and holding desireds achieved and unachieved only for what the task declares on its problem space (L8-034, L8-035). For any other kind of desired, the task supplies i-supported elaborations that add (&lt;desireds&gt; ^achieved &lt;d&gt;) and (&lt;desireds&gt; ^unachieved &lt;d&gt;); the library computes the counts and ^success from them (L8-023, L8-025).

*Rationale:* Library only handles operator object-property desireds, disjunction, origin handles, info/learn/action desireds.

*If violated:* goals never achieved; MEA proposes nothing

*Task supplies:* yes

*Library rules:* agent-world/elaborations/achieved-desireds.soar (declared forms, v2.50); task rules for other kinds

*English form:* &lt;Goal kind&gt; holds when &lt;condition on the situation&gt;.

*Domain rationale:* For goal kinds other than a property or relation of objects, the task says when they hold.

*See:* related L8-034; L8-035

*Source:* agent-world/elaborations/achieved-desireds.soar (no general rule); Thor-Soar Agent Documentation (thor.txt) 'Other Innate Task Knowledge'

**L8-019** (Requirement, library: agent-world, status: Accepted, formerly W-DBK-003) — ^achieved &lt;d&gt; and ^unachieved &lt;d&gt; on a desireds structure are i-supported, and every desired is in exactly one of the two at any time.

*Rationale:* Counts and MEA proposals depend on them.

*If violated:* wrong counts; operators proposed for achieved desireds

*Task supplies:* yes

*Library rules:* achieved-desireds.soar; achieved-desired-operators.soar

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L8-021 (overlap)

*Source:* Thor-Soar Agent Documentation (thor.txt) "Desireds" ^achieved

**L8-020** (Requirement, library: agent-world, status: Accepted, formerly W-DBK-004) — ^unachieved is a positive WME, so that proposals and chunks test ^unachieved &lt;d&gt; and not a negation.

*Rationale:* Avoid negated conditions in chunks.

*If violated:* overgeneral chunks

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L3-110 (general form)

*Source:* Thor-Soar Agent Documentation (thor.txt) "Desireds" ^unachieved

**L8-021** (Library definition, library: agent-world, status: Accepted, formerly W-DBK-005) — For an operator's desireds, the library's achieved rules also create an i-supported reject of ^unachieved &lt;d&gt;, which suppresses a task-created ^unachieved while the achieved condition holds.

*Rationale:* Prevents simultaneous achieved/unachieved on operator preconditions.

*Library rules:* agent-world\*elaborate\*operator\*acheived-desired\*handle, \*handle\*anchored-only, \*info

*See:* related L1-012 (overlap); L8-019 (overlap)

*Source:* agent-world/elaborations/achieved-desired-operators.soar (all achieved rules); verified in Soar 9.6.5 that an i-supported reject suppresses an i-supported WME

**L8-022** (Library definition, library: agent-world, status: Accepted, formerly W-DBK-006) — An object-property desired of an operator is achieved when an anchored world object with the same handle has the same attribute and value. Attributes under ^fixed are not matched (L7-019). The mark is an i-supported elaboration of every proposed operator, so ^pre-conditions-satisfied is known at proposal (v2.50).

*Rationale:* Library gives achieved; counts with unachieved need ^unachieved.

*If violated:* missing ^unachieved-desireds-count for partially satisfied operators

*Task supplies:* yes

*Library rules:* agent-world\*elaborate\*operator\*acheived-desired\*handle

*English form:* An action's precondition "&lt;object&gt; is &lt;value&gt;" holds when that object has that value now.

*Domain rationale:* Preconditions are checked against the current situation.

*See:* related L7-019

*Source:* agent-world/elaborations/achieved-desired-operators.soar

**L8-023** (Library definition, library: agent-world, status: Accepted, formerly W-DBK-007) — The library computes ^achieved-desireds-count and ^unachieved-desireds-count on every desireds structure (of a state or of a proposed operator) from ^achieved, ^unachieved and ^desired-count.

*Rationale:* Used for success and precondition tests.

*Library rules:* count rules

*Source:* agent-world/elaborations/achieved-desireds.soar, achieved-desired-operators.soar count rules

**L8-024** (Library definition, library: agent-world, status: Accepted, formerly W-DBK-008) — A state's desireds structure has ^unachieved-desireds true while any ^unachieved exists.

*Rationale:* Simple flag for 'goal not met'.

*Library rules:* same

*Source:* agent-world/elaborations/achieved-desireds.soar:agent-world\*elaborate\*unachieved-desireds-true

**L8-025** (Library definition, library: agent-world, status: Accepted, formerly W-DBK-009) — When every desired of a state's ^desireds is achieved, the library adds (&lt;s&gt; ^success &lt;desireds&gt;) to that state. This holds for the top state, operator substates and look-ahead states.

*Rationale:* Uniform success signal: halts at top, ends look-ahead, signals preconditions in operator substates.

*Library rules:* count rules

*Source:* agent-world/elaborations/achieved-desireds.soar:...\*desired-count&lt;N&gt;\*achieved-&lt;N&gt;; Thor-Soar Agent Documentation (thor.txt) 'Desireds'

**L8-034** (Requirement, library: agent-world, status: Accepted) — A task that wants the library to mark its state desireds achieved and unachieved declares on its problem space (L6-012): ^desired-property-achieved &lt;p&gt; and ^desired-property-unachieved &lt;p&gt; for each object property, ^desired-relation &lt;r&gt; or ^desired-named-relation &lt;r&gt; for each two-argument relation, and ^desired-holding-object true. ^desired-named-relation is for a task whose goals name fixed objects by handle (tile 8 is at cell 3-2; generated agents): learned rules keep the goal's handles as constants (L11-005). ^desired-relation is for a task whose learned rules must also apply to other objects (Thor-Soar). A relation is declared in only one of the two. A property is in only one list when the task supplies its own rule for the other direction. Without a declaration the library marks nothing (L8-018). The declarations go on each space whose states have desireds the library should mark, operator-implementation substate spaces included (L7-008, L9-022).

*Rationale:* The marking rules are general; which properties and relations a task's goals use is task knowledge. With ^desired-relation, learned rules turn the goal's handles into variables; with many like objects (eight puzzle) they match every combination and the agent runs out of memory. The two lists let a task keep its own rule for one direction.

*If violated:* The goal is never achieved, or a desired is marked twice by different rules.

*Example:*

```
(<ps> ^name thor-world ^desired-property-achieved cook-state sliced ^desired-property-unachieved cook-state sliced ^desired-relation on in ^desired-holding-object true)
(<ps> ^name eight-puzzle ^desired-named-relation at)
```

*Task supplies:* yes

*Library rules:* thor-soar\*elaborate\*problem-space\*thor-world, \*operator-subgoal, \*name (the declarations)

*English form:* Goals of these kinds are checked by comparing with the situation: properties &lt;list&gt;; relations &lt;list&gt;; holding an object.

*Domain rationale:* Tells which goal kinds can be checked directly from the objects and relations.

*See:* related L8-018; L8-035; L6-012; L8-005; L8-009; L11-005

*Source:* JL, 4 Dec 2026 (Thor-Soar conventions analysis; project doc claude/thor-soar-conventions-analysis-2026-12-04.md)

**L8-035** (Library definition, library: agent-world, status: Accepted) — For declared properties and relations (L8-034), agent-world marks the state's ^desireds and ^termination-desireds: an object desired is achieved when an anchored world object with the desired's handle has the declared property with the desired's value, and unachieved when there is none and it is not achieved; a holding desired is achieved when the world's held object has its handle, and unachieved otherwise; a relation desired is achieved when the world has the declared relation between anchored objects with the desired's two handles, and unachieved otherwise. Where the world has a different value for a property or a relation (the object has another value of the property, or stands in the relation to another object), the unachieved mark comes from a rule that tests that value, so a learned rule keeps the reason (L3-110). Where the world has no value to test, a second rule, named \*no-value, tests for absence. The held-object mark also tests for absence. Both are exceptions that override L3-110, L3-062 and L11-003: a learned rule that rests on them loses the condition. For ^desired-named-relation three more rules make the same marks, with the desired's handles tested with $ (L11-005). The marks are i-supported (L8-019). Matching is by handle, so a placeholder handle matches only after grounding (L13-005, L13-016).

*Rationale:* The same tests every task wrote, once. With only a test for absence, a rule learned for one goal applied to a different goal (blocks world: 11 of 311 changed goals failed; none with the positive test). A test of the object that is held instead would put it in the goal dependency set of the substate, so that each pick-up and put-down removes the substate that asked for it (Thor-Soar repeated get-object and put-on of a knife without end).

*Library rules:* agent-world\*elaborate\*state\*achieved-desired\*object\*property, \*unachieved-desired\*object\*property and \*no-value, \*achieved-desired\*holding-object, \*unachieved-desired\*holding-object, \*achieved-desired\*relation, \*unachieved-desired\*relation and \*no-value; the same three with \*named-relation (agent-world/elaborations/achieved-desireds.soar)

*See:* related L8-034; L8-019; L8-022; L7-012; L7-016; L3-110; L3-062; L11-003 (this row overrides these three where there is no value to test, and for a held object)

*Source:* JL, 4 Dec 2026 (Thor-Soar conventions analysis; project doc claude/thor-soar-conventions-analysis-2026-12-04.md)

**L8-036** (Library definition, library: agent-world, status: Accepted) — The top state's current ^desireds has ^desireds-list pointing to itself and to every later phase (^next-desireds). When a task handle is grounded, ^desired-handle (^object, ^original; o-supported) records it on the top state, and the grounded handle is propagated to every phase that uses the same task handle.

*Rationale:* A handle grounded in one phase names the same object in later phases.

*Library rules:* agent-world/elaborations/desireds-list.soar (agent-world\*elaborate\*desireds-list\*current, \*next, \*desired-handle\*record\*object, \*record\*relation, \*propagate)

*See:* related L8-037; L13-005

*Source:* JL, 3 Dec 2026; JL, 4 Dec 2026 (Thor-Soar conventions analysis; project doc claude/thor-soar-conventions-analysis-2026-12-04.md)

## L9 Operators

Task, composite and non-task operators.

### Task operators

**L9-001** (Requirement, library: agent-world, status: Accepted, formerly W-TOP-001) — Every operator a task proposes has ^task-operator true or ^task-operator false. Task operators (those that change the task situation and that look-ahead compares) have true; initialization and other internal operators have false. The library's existing operators, including those of its thor-soar, may omit it, and most of its internal operators do. Operators whose effect follows from the current state are task operators marked ^monotonic true (L15-027), not non-task operators.

*Rationale:* Library search control prefers non-task operators over task operators and look-ahead treats task operators specially.

*If violated:* internal operators compete with task operators; ties

*Task supplies:* yes

*Library rules:* agent-world\*compare\*task-operator-non-task-operator

*English form:* Actions: &lt;list&gt; (each changes the situation). Internal steps (initialization, bookkeeping) are not actions.

*Domain rationale:* Only actions that change the situation are compared when the agent plans.

*See:* related L9-023 (overlap); L15-027

*Source:* agent-world/elaborations/search-control.soar:agent-world\*compare\*task-operator-non-task-operator; initialize-agent-world.soar

**L9-002** (Library definition, library: agent-world, status: Accepted, formerly W-TOP-002) — When every desired of an operator's ^desireds is achieved and the structure has ^next-desireds, the library replaces the operator's ^desireds with the next set.

*Rationale:* Sequential preconditions.

*Library rules:* same

*See:* related L9-024 (overlap)

*Source:* agent-world/elaborations/achieved-desired-operators.soar:agent-world\*elaborate\*operator\*acheived-all-next-desireds, \*pre-conditions-satisfied

**L9-003** (Requirement, library: agent-world, status: Accepted, formerly W-TOP-003) — ^avoid-desired, ^preferred-desired and the related desired preferences affect an operator only if the operator records the desired it serves as ^super-desired, with the same identifier. Operators proposed without testing a desired (forward-search proposals, exploration operators, and suboperators that implement a superoperator) have no ^super-desired, so desired preferences do not apply to them.

*Rationale:* Library search control joins on ^super-desired identity.

*If violated:* preferences silently not created

*Task supplies:* yes

*Library rules:* search-control rules

*English form:* Prefer actions that serve goal &lt;G&gt;; avoid actions that serve goal &lt;G&gt;.

*Domain rationale:* Goal preferences apply to actions chosen for a goal.

*Source:* agent-world/elaborations/search-control.soar; Thor-Soar Agent Documentation (thor.txt) '^super-desired'

**L9-004** (Requirement, library: agent-world, status: Accepted, formerly W-TOP-004) — A task-action operator (TAO) is proposed as an operator object with ^name, ^task-operator true, ^action-handle &lt;command name&gt;, ^argument1 to ^argumentN (world objects), ^argument-count N, and ^desireds (its preconditions, a desireds structure with ^desired-count). If the proposal's conditions test a desired, the operator records that desired as ^super-desired; a proposal that tests no desired creates no ^super-desired.

*Rationale:* Uniform structure lets generic rules track preconditions, issue output and apply look-ahead bookkeeping.

*If violated:* generic rules cannot apply/monitor the operator

*Example:*

```
(<o> ^name clean-object ^task-operator true ^action-handle clean ^super-desired <d> ^argument1 <obj> ^argument-count 1 ^desireds <p>)(<p> ^desired-count 1 ^desired.object <po>)(<po> ^reachable true ^object-handle <h>)
```

*Task supplies:* yes

*Library rules:* external-operator-application; achieved-desired-operators; monitor-operator

*English form:* Operator &lt;name&gt; (environment action &lt;command&gt;) acts on &lt;object 1&gt; ... &lt;object N&gt;. Before it can be applied: &lt;precondition 1&gt;; ...; &lt;precondition k&gt;.

*Domain rationale:* An action needs its objects named and its preconditions stated, so the agent knows what it acts on and when it can act.

*Source:* Thor-Soar Agent Documentation (thor.txt) "Task Action Operator Working Memory Structure"

**L9-005** (Requirement, library: agent-world, status: Accepted, formerly W-TOP-005) — Operator arguments are world objects, each with ^object-handle, except a time or other non-object parameter, which is passed unchanged (L10-004); an operator has at most 7 (L9-010). An object the action needs but the agent already holds (the knife in slice-object) is a precondition, not an argument. The output command carries each argument's handle, not its identifier.

*Rationale:* Arguments are what the action is applied to.

*Task supplies:* yes

*Library rules:* monitor-operator rules

*English form:* &lt;Action&gt; acts on up to three objects: &lt;objects&gt;; what it uses but already holds (for example the knife for slicing) is a precondition, not an object it acts on.

*Domain rationale:* Separates the objects an action changes from the conditions it needs.

*Source:* Thor-Soar Agent Documentation (thor.txt) "^argument1"

**L9-006** (Library definition, library: agent-world, status: Partly resolved, formerly W-TOP-006) — An operator's precondition desireds are evaluated while the operator is proposed or selected; each is achieved or unachieved at any time and can change back. The counting rules, ^pre-conditions-satisfied and (since v2.50) the achievement rules for operator desireds all match ^operator &lt;o&gt; +, which a selected operator still has, so the marks exist for every proposed operator (L8-022).

*Rationale:* Preconditions known before selection.

*Library rules:* agent-world/elaborations/achieved-desired-operators.soar (count rules, pre-conditions-satisfied: ^operator &lt;o&gt; +; achievement rules: ^operator.desireds); thor-soar/elaborations/achieved-desireds-operators.soar

*Source:* agent-world/elaborations/achieved-desired-operators.soar (all count rules test ^operator &lt;operator&gt; +)

**L9-007** (Library definition, library: agent-world, status: Accepted, formerly W-TOP-007) — A proposed operator gets ^pre-conditions-satisfied true (i-supported) when its desireds' achieved count equals ^desired-count, the unachieved count is 0, and the desireds have no ^next-desireds. The generic external application and every internal application rule test it.

*Rationale:* Operators selected via MEA wait (in a substate) until preconditions hold.

*If violated:* action applied before preconditions

*Library rules:* agent-world\*elaborate\*operator\*pre-conditions-satisfied; external-operator-application

*Source:* agent-world/elaborations/achieved-desired-operators.soar:agent-world\*elaborate\*operator\*pre-conditions-satisfied; Thor-Soar Agent Documentation (thor.txt)

**L9-008** (Library definition, library: agent-world, status: Accepted, formerly W-TOP-008) — An operator whose ^desireds has ^desired-count 0 gets achieved and unachieved counts of 0, and so has ^pre-conditions-satisfied true at once.

*Rationale:* Allows operators with no preconditions (e.g. only effect-desireds).

*Library rules:* same

*Source:* agent-world/elaborations/achieved-desired-operators.soar:agent-world\*elaborate\*operator\*desired-count0\*achieved-0

**L9-009** (Requirement, library: agent-world, status: Accepted, formerly W-TOP-009) — A means-ends (MEA) proposal of a task-action operator tests: ^problem-space.name; ^flags.mea-operator-selection true; the anchored world (^anchored-world true) and the object or objects whose handle the desired names; and (&lt;ds&gt; ^desired &lt;d&gt; ^unachieved &lt;d&gt;) for a desired the operator achieves. Because it tests &lt;d&gt;, it records &lt;d&gt; on the operator as ^super-desired (L9-004). Its actions create the operator as L9-004 describes (L9-005, L9-011): ^super-desired &lt;d&gt; records what the action achieves, and ^desireds holds only the action's preconditions (what must hold for it to apply), which means-ends subgoaling achieves when they are unachieved (L17-002).

*Rationale:* Operators are proposed only for unachieved differences.

*If violated:* operators proposed for achieved goals or ungrounded objects

*Example:*

```
(state <s> ^problem-space.name thor-world ^flags.mea-operator-selection true ^world <w> ^desireds <ds>)(<w> ^anchored-world true ^objects.object <obj>)(<ds> ^desired <d> ^unachieved <d>)
```

*Task supplies:* yes

*English form:* To achieve &lt;goal kind&gt; for &lt;object(s)&gt;, use &lt;operator&gt; on &lt;object(s)&gt;.

*Domain rationale:* Means-ends analysis: an action is considered because it achieves an unmet goal.

*See:* related L9-004; L9-005; L9-011; L17-002

*Source:* Thor-Soar Agent Documentation (thor.txt) "Clean-object" proposal and MEA selection notes

**L9-010** (Requirement, library: agent-world, status: Accepted, formerly W-TOP-010) — ^argument-count equals the number of ^argument1..^argumentN attributes on the operator. The generic external application rules dispatch on it (0 to 7).

*Rationale:* Each external-application rule tests a literal ^argument-count and the matching ^argumentN attributes.

*If violated:* no external rule matches, so no perform-action is created and the operator stalls

*Example:* ^argument-count 2 ^argument1 &lt;a&gt; ^argument2 &lt;b&gt;

*Task supplies:* yes

*Library rules:* apply\*operator\*external\*argument\*

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*Source:* agent-world/elaborations/external-operator-application.soar:agent-world\*apply\*operator\*external\*argument0..argument7\*named and \*action-handle; Thor-Soar Agent Documentation (thor.txt) '^argument-count'

**L9-011** (Requirement, library: agent-world, status: Accepted, formerly W-TOP-011) — Every task-action operator has ^pre-conditions-satisfied computed from ^desireds with ^desired-count, or, when it has no preconditions, its proposal writes ^pre-conditions-satisfied true itself instead of an empty ^desireds (^desired-count 0). The direct form is used only when no rule can add desireds or ^next-desireds to the operator; generators use it when no rule of the agent tests an operator's ^desireds.

*Rationale:* Without ^pre-conditions-satisfied neither external nor internal application fires. An empty ^desireds costs two WMEs and two library firings per proposal (the counts and the precondition elaboration), two elaboration waves after the proposal, only to produce the same result.

*If violated:* operator is selected but never applied (operator no-change)

*Example:*

```
(<o> ^name eliminate ^task-operator true ^pre-conditions-satisfied true)    no preconditions
(<o> ^name move ^desireds <d>) (<d> ^desired-count 1 ^desired <x>)    with preconditions
```

*Task supplies:* yes

*Library rules:* agent-world\*elaborate\*operator\*pre-conditions-satisfied

*English form:* &lt;Action&gt; can always be applied (no preconditions).

*Domain rationale:* Some actions have no preconditions.

*Source:* elaborations/achieved-desired-operators.soar; JL 27 Nov 2026 (direct form); convpass.no_precondition_form, Family/Task.lean noPreconditionForm

**L9-012** (Requirement, library: agent-world, status: Accepted, formerly W-TOP-012) — For each task-action operator the task supplies a proposal and an internal application rule (used in look-ahead, and for every application when ^environment is none). External application is generic and needs no task rule. A second, non-MEA proposal (proposed when the preconditions hold) is allowed but untested.

*Rationale:* This keeps TAOs to two rules; the uniform structure lets agent-world issue the action.

*If violated:* operator cannot be simulated in look-ahead or never proposed

*Example:*

```
sp {apply*clean-object*internal (state <s> ^operator <o> ^internal-actions true) (<o> ^name clean-object ^argument1 <obj> ^pre-conditions-satisfied true) (<obj> ^dirty true) --> (<obj> ^dirty true - false)}
```

*Task supplies:* yes

*English form:* Effect of &lt;action&gt;: &lt;changes to objects and relations&gt;.

*Domain rationale:* The agent needs a model of each action's effect to plan ahead.

*Source:* Thor-Soar Agent Documentation (thor.txt) 'Innate Task-Action Operators', 'Task Operator Rules', 'Internal Application'

**L9-013** (Library definition, library: agent-world, status: Accepted, formerly W-TOP-013) — A means-ends task-action operator ends when its ^super-desired becomes achieved: its proposal tests ^unachieved &lt;d&gt; and retracts. For a real action this happens when perception updates the world.

*Rationale:* Selection persists across MEA substates until the purpose of the operator is achieved.

*Source:* Thor-Soar Agent Documentation (thor.txt) 'MEA selection' (^unachieved bullet); agent-world/elaborations/external-operator-application.soar

**L9-014** (Requirement, library: agent-world, status: Accepted, formerly W-TOP-014) — A task-action operator's proposal creates only the acceptable preference. Selection among task operators is left to the library's search control and to look-ahead. Exception: equal-argument duplicates, to which L9-027 allows an indifferent preference.

*Rationale:* Ties between task operators are what trigger look-ahead planning.

*If violated:* look-ahead never runs, or the task hard-codes choices

*Example:*

```
(<s> ^operator <operator> +)
```

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Selection among actions is search control, stated in its own section (L15).

*See:* related L9-027 (overrides this row)

*Source:* Thor-Soar Agent Documentation (thor.txt) clean-object proposal

**L9-026** (Requirement, library: agent-world, status: Accepted) — A proposal rule has exactly one instantiation per operator it proposes. When it tests several values of the same multi-valued attribute in the same role (e.g. ^cand &lt;x1&gt; ^cand { &lt;x2&gt; &lt;&gt; &lt;x1&gt; }), it orders them on a value that differs between them (e.g. ^value &gt; &lt;v1&gt;, or a numeric ^index); &lt;&gt; alone is not enough. Negated conjunctions that count elements ("at least n") use the same ordering. If the elements have no distinguishing value, the task supplies one.

*Rationale:* Each instantiation creates a new operator identifier. k symmetric bindings give k! duplicate operators, every pairwise preference rule multiplies that cost, and in look-ahead this repeats in every evaluated state.

*If violated:* Duplicate operators; preference rules fire combinatorially (KenKen 6-2: about 10,000 firings of one rule).

*Example:*

```
(<s> ^cand <x1> ^cand { <x2> <> <x1> }) (<x1> ^value <v1>) (<x2> ^value > <v1>)
```

*See:* related L9-014; L3-106 (general form)

*Source:* KenKen world version, 20 Nov 2026 (Soar – To-do row 5)

**L9-027** (Requirement, library: agent-world, status: Accepted) — Two proposal rules must not propose the same action with the same arguments in the same state. Either combine them into one proposal, or give equal-argument duplicates an indifferent preference.

*Rationale:* Duplicates across rules inflate the operator set in the same way as duplicates within one rule.

*If violated:* Duplicate operators; preference and look-ahead costs multiply.

*See:* related L9-014; L3-107 (general form)

*Source:* KenKen world version, 20 Nov 2026 (Soar – To-do row 5)

**L9-028** (Requirement, library: agent-world, status: Adopted) — When a task maintains the number of options for a choice (a cell's candidates, a unit's places for a digit), the proposal for the case where exactly one option remains tests that count (^cand-count 1), and the proposal for the general case tests the count above one (^cand-count &gt; 1). A result reached through a forced selection, such as a failure in look-ahead, then carries the test in its chunk.

*Rationale:* Soar selects the only acceptable operator without an impasse. A chunk built through that selection includes the proposal and application rules of the forced operator but not that no other operator was proposed: that is an absence in the look-ahead state, which no rule tests and chunking cannot capture (L3-062), and it cannot be fixed in the architecture for the same reason. Results that summarize all alternatives (failure, best or lowest-cost values) are then over-general; success and depth-exceeded are not affected. gen3 KenKen, 23 Nov 2026: a failure chunk for assigning C13 tested that the next cell C14 had candidate c1, not that c1 was its only candidate, and rejected C13 where C14 had others.

*If violated:* Failure chunks learned through a forced choice reject operators in states where the choice is not forced; the agent can reject every option and stall.

*Example:* KenKen: kenken\*propose\*assign\*forced tests (&lt;c&gt; ^value 0 ^cand-count 1 ^cand &lt;v&gt;), marked ^monotonic true; kenken\*propose\*assign\*guess tests (&lt;c&gt; ^value 0 ^cand-count &gt; 1 ^cand &lt;v&gt;).

*See:* related L5-008; L3-062; L3-100; L9-027; L15-027

*Source:* gen3 chunking review, 23 Nov 2026 (JL: task convention; a library or architecture fix would itself test a local negation)

**L9-029** (Requirement, library: agent-world, status: Accepted) — A task-action operator proposed under ^flags.mea-operator-selection true that achieves no particular desired by itself (a step that reaches the goal only as part of a sequence: a crossing, a tile slide, a guess) is proposed once, testing (&lt;ds&gt; ^unachieved-desireds true), and has no ^super-desired. A proposal tests (&lt;ds&gt; ^desired &lt;d&gt; ^unachieved &lt;d&gt;) and records ^super-desired &lt;d&gt; only when it also ties the operator to &lt;d&gt; (L9-009): one of its arguments, or the object or value its effect sets, is the one &lt;d&gt; names. A proposal that binds &lt;d&gt; to any unachieved desired, with no such tie, makes one copy of the operator per unachieved desired.

*Rationale:* Copies of one operator that differ only in ^super-desired multiply the candidates of every tie, and the look-ahead work, by the number of unachieved desireds; the desired preferences (L9-003, L15-002, L15-004) would then rank identical actions by desireds they do not serve.

*If violated:* With N unachieved desireds each operator is proposed N times and decisions become much slower (artists with one desired per person, six desireds: 126 candidates in place of 21, about 25 times the time per decision; Soar – To-do row 40, 7 Dec 2026).

*Example:*

```
(state <s> ^problem-space.name artists ^flags.mea-operator-selection true ^world <w> ^desireds <ds>) ... (<ds> ^unachieved-desireds true) --> (<s> ^operator <op> +) (<op> ^name cross ^task-operator true ... ^pre-conditions-satisfied true). The worldgen and Rosie generators propose this way (eight-puzzle move-tile).
```

*Task supplies:* yes

*Library rules:* ^unachieved-desireds (L8-024)

*See:* related L8-024; L8-032; L9-003; L9-004; L9-009; L14-052; L15-002; L15-004

*Source:* JL, 7 Dec 2026 (Soar – To-do row 40)

### Composite operators

**L9-016** (Requirement, library: agent-world, status: Accepted, formerly W-COP-001) — A simple composite task operator (sCTO) is a proposal only: its ^desireds preconditions are achieved by other operators through means-ends subgoaling. It has no output action and no internal application rule.

*Rationale:* Composition entirely through preconditions; achieving them is what implements the operator (e.g. discard, store); learnable by ITL.

*Task supplies:* yes

*English form:* &lt;Composite action&gt; is done by achieving &lt;conditions&gt; (for example store: put the object in its place and close the door).

*Domain rationale:* Some actions are carried out entirely by achieving their conditions with other actions.

*Source:* Thor-Soar Agent Documentation (thor.txt) "Simple Composite Task Operators"

**L9-017** (Requirement, library: agent-world, status: Accepted, formerly W-COP-002) — A complex composite task operator (cCTO) has the structure of an sCTO plus ^effect-desireds &lt;ed&gt;, a desireds structure (^desired, ^desired-count, optionally ^next-desireds and disjunctions). When every precondition is satisfied, &lt;ed&gt; becomes the ^desireds of the operator-implementation substate, where task-action and composite operators achieve it. The effect desireds may be the first of a chain of phases or a loop (L8-026, L8-027); the cCTO may also carry ^termination-desireds and ^repeat-count (L8-028, L8-029), which the library gives the substate (termination desireds as a local copy).

*Rationale:* Separates preconditions from effects; supports sequencing, disjunction and temporal extent.

*If violated:* cCTO never implemented

*Task supplies:* yes

*English form:* &lt;Composite action&gt;: when &lt;preconditions&gt; hold, achieve &lt;effect goals&gt; (for example cook in the microwave: the food in the microwave, door closed, then turn it on).

*Domain rationale:* Some actions have an effect reached by a sub-task of other actions.

*See:* related L8-026, L8-027, L8-028, L8-029, L19-001

*Source:* Thor-Soar Agent Documentation (thor.txt) "Complex Composite Task Operators"

**L9-018** (Library definition, library: agent-world, status: Accepted, formerly W-COP-003) — A composite operator needs no internal application rule for look-ahead: its implementation ends in task-action operators, which have them.

*Rationale:* Look-ahead expands them via substates.

*Source:* Thor-Soar Agent Documentation (thor.txt) "Complex Composite Task Operators"

**L9-019** (Library definition, library: agent-world, status: Accepted, formerly W-COP-004) — The problem space of an operator-implementation substate (created by the task, L7-008, L9-022) needs nothing beyond ^name for find-object or future-event locking inside that substate: no library rule tests ^problem-space.agent-world true (deprecated, P-006).

*Rationale:* Earlier versions tested ^problem-space.agent-world true; since P-006 grounding and locking apply in every state that has the world structure.

*If violated:* A task that adds ^agent-world true to the substate's problem space adds an attribute nothing reads.

*Task supplies:* yes

*Source:* (no library rule tests ^problem-space.agent-world)

**L9-020** (Requirement, library: agent-world, status: Accepted, formerly W-COP-005) — An sCTO has no application, so its precondition desireds must together entail its ^super-desired: the proposal then retracts as soon as the preconditions are satisfied.

*Rationale:* Otherwise, once ^pre-conditions-satisfied true holds nothing changes the state.

*If violated:* operator no-change impasse after the preconditions are achieved

*Task supplies:* yes

*English form:* &lt;Composite action&gt; is done exactly when &lt;its conditions&gt; hold.

*Domain rationale:* A composite action with no effect of its own is finished when its conditions are met.

*Source:* Thor-Soar Agent Documentation (thor.txt) 'sCTO' (inferred from 'do not have internal implementation rules')

**L9-021** (Library definition, library: agent-world, status: Accepted, formerly W-COP-006) — In the operator-implementation substate of an operator with ^pre-conditions-satisfied true and ^effect-desireds &lt;ed&gt;, agent-world makes &lt;ed&gt; itself (the same identifier) the substate's ^desireds and gives it the ^better of the superstate's desireds, or ^better lower when they have none.

*Rationale:* Reuses all desireds machinery for the effects; ^better lower makes look-ahead minimise time.

*Example:*

```
(<s> ^desireds <effect-desireds>) (<effect-desireds> ^better lower)
```

*Library rules:* agent-world\*elaborate\*operator-implementation-substate\*super-operator-desireds

*Source:* agent-world/generic-operator/elaborations.soar:agent-world\*elaborate\*operator-implementation-substate\*super-operator-desireds

**L9-022** (Requirement, library: agent-world, status: Accepted, formerly W-COP-007) — In an operator-implementation substate the task creates the problem space (L7-008), with the declarations it needs in the same action (L6-012); implementation operators are proposed by testing its name. The generators name it after the operator and create it when the substate's ^name (copied from the operator) is the operator's name and the operator has ^pre-conditions-satisfied true: familygen for each operator whose name the task's rules test as a problem-space name; Thor-Soar for every operator-implementation substate (names &lt;operator&gt; and thor-world). A substate that only waits for an external action needs no problem space.

*Rationale:* Gives the substate its own operator space, and lets the task declare on it what its desireds need.

*If violated:* implementation operators leak into other substates

*Example:*

```
(state <s> ^problem-space.name cook-microwave ...)
```

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L7-008 (overlap)

*Source:* agentgen Family/Task.lean (substateSpaces); thor-soar/elaborations/problem-space.soar:thor-soar\*elaborate\*problem-space\*operator-implementation

### Non-task operators

**L9-023** (Requirement, library: agent-world, status: Accepted, formerly W-NOP-001) — An internal (non-task) operator performs internal reasoning only, issues no output command, and has ^task-operator false (the library's existing operators may omit it, L9-001). Example: initialize-&lt;task&gt;. Monotonic inference operators that change the world (e.g. candidate elimination) are not internal operators: they are task operators marked ^monotonic true (L15-027).

*Rationale:* Internal bookkeeping operators are preferred over task operators.

*Task supplies:* yes

*Library rules:* agent-world\*compare\*task-operator-non-task-operator

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L9-001; L15-001; L15-027

*Source:* Thor-Soar Agent Documentation (thor.txt) "Non-Task Operators"; agent-world/elaborations/search-control.soar

**L9-024** (Library definition, library: agent-world, status: Accepted, formerly W-NOP-002) — When a state's current phase (its ^desireds) is achieved and has ^next-desireds, the operator next-desireds (agent-world, any state) makes a fresh copy of the next phase the current desireds (^copied-from &lt;template&gt; ^phase-copy true); returning to a ^loop-start phase lowers the repeat count by 1, and when the count would reach 0 the phase stays and the count becomes 0. It is not proposed once the state's termination desireds are achieved or its count is 0. On the top state the copy is o-supported on the state; in an operator-implementation substate the progress is recorded on the superstate as ^operator-progress (^operator, ^phase, ^pass, ^repeat-count), a result, and the substate's desireds and count are elaborated from it, because o-supported progress in the substate would put the superstate's world into its GDS. Those results are not chunked.

*Rationale:* Sequenced and repeating goals; fresh copies so no achievement flag carries over; no GDS removals in substates.

*Library rules:* agent-world/next-desireds.soar (agent-world\*propose\*next-desireds, \*apply\*next-desireds, \*apply\*next-desireds\*repeat-count, \*apply\*next-desireds\*substate\*progress\*..., \*elaborate\*state\*desireds\*phase-copy\*attributes); generic-operator/elaborations.soar (\*operator-progress\*desireds, \*operator-progress\*repeat-count); thor-soar\*compare\*next-desireds (Thor preference)

*See:* related L9-002 (overlap); L8-013, L8-026 to L8-029

*Source:* agent-world/next-desireds.soar; Thor-Soar Agent Documentation (thor.txt) "Next-desireds"

**L9-025** (Library definition, library: soar-base, agent-world, status: Accepted, formerly W-NOP-003) — wait is proposed with a worst preference in a state no-change (^attribute state ^choices none), and again after each selection (the proposal tests -^operator.name wait); every other operator is better than wait (agent-world). soar-base proposes it in every state no-change except the first one directly below an evaluate-operator state: there the evaluation has nothing left to do, and waiting would only delay its failure (L14-039). A second state no-change below that one gets wait again, which stops a series of substates (JL, 4 Dec 2026). In a real state, skip-wait, dispatch-agent-event-idle and stuck-wait are better than wait when they apply (L18-015, L18-002, L19-007).

*Rationale:* An idle agent waits in one substate instead of stacking impasses.

*Example:*

```
(<s> ^operator <o> + <) (<o> ^name wait)
```

*Library rules:* soar-base\*propose\*top-ps\*wait; agent-world\*compare\*prefer\*other\*over\*wait, \*state-no-change\*wait\*indifferent

*Source:* soar-base/simple.soar; agent-world/Impasse__State_No-Change/wait.soar

## L10 Application and output

Internal and external operator application, output commands and events.

### Operator application (internal/external)

**L10-002** (Library definition, library: agent-world, status: Accepted, formerly W-APP-002) — External application is generic and environment-neutral. When a task operator with ^action-handle is selected, has ^pre-conditions-satisfied true, and the state has ^internal-actions false, library rules write the action to the output-link in the form given by the top state's ^output-map (L10-018): either (&lt;output-link&gt; ^&lt;command&gt; &lt;c&gt;) (&lt;c&gt; ^&lt;name-attribute&gt; &lt;action-handle&gt; ^&lt;attr1&gt; &lt;h1&gt; ...) or, with ^command-is-action-handle true, (&lt;output-link&gt; ^&lt;action-handle&gt; &lt;c&gt;) (&lt;c&gt; ^&lt;attr1&gt; &lt;h1&gt; ...). Each argument is written as its object handle, or as itself when it is not an object. A map with ^rules environment leaves application to the environment's own rules (Thor-Soar). Task operators need no external application rules.

*Rationale:* One set of library rules serves every environment; a new environment needs only its output map, not rules.

*Example:*

```
Default map: (<ol> ^perform-action <p>) (<p> ^name slide-block ^argument1 block-12 ^argument2 location-4)
Map with ^command-is-action-handle true ^argument1 block ^argument2 destination: (<ol> ^slide-block <c>) (<c> ^block block-12 ^destination location-4)
```

*Library rules:* agent-world\*apply\*operator\*external\*argument0\*named to \*argument7\*named, \*argument0\*action-handle to \*argument7\*action-handle; agent-world\*elaborate\*operator\*output-form\*map, \*action; \*output-argument1\*handle and \*value to \*output-argument7\*handle and \*value

*See:* related L10-018; L10-014; L10-016; L20-042; L1-022; L2-014

*Source:* Thor-Soar Agent Documentation (thor.txt) "Task Operator Rules", "Go-to"; agent-world/_readme.soar; external-operator-application.soar

**L10-003** (Library definition, library: agent-world, status: Accepted, formerly W-APP-003) — The library elaborates ^internal-actions on every state (never on the problem space): true in evaluate-operator states and in every state below a state that has it true, and false elsewhere (but see L10-009). Every external application rule tests ^internal-actions false; internal application rules test ^internal-actions true.

*Rationale:* Selects between simulated and real application.

*Library rules:* agent-world\*elaborate\*state\*internal-actions\*false, \*no-environment, \*evaluate-operator, \*inherit (agent-world/elaborations/internal-actions.soar)

*See:* related L10-009 (overlap); L22-002 (overrides this row for a model of another agent)

*Source:* agent-world/elaborations/internal-actions.soar (4 rules)

**L10-004** (Library definition, library: agent-world, status: Accepted, formerly W-APP-004) — An operator argument without ^object-handle (a time or another non-object parameter) is passed to the output command unchanged.

*Rationale:* Lets actions take non-object parameters through the same generic rules.

*Example:*

```
(<perform> ^name <action-handle> ^argument1 <argument1>) where (<argument1> -^object-handle)
```

*Library rules:* agent-world\*elaborate\*operator\*output-argument1\*value to \*output-argument7\*value

*See:* related L20-057

*Source:* agent-world/elaborations/external-operator-application.soar (output map, v2.47)

**L10-005** (Library definition, library: agent-world, status: Accepted, formerly W-APP-005) — External application rules test ^quiescence t on the state. The top state gets it from initialize-agent-world and impasse substates have it architecturally, so no chunk is built from creating an output command. A goal is to make external application rules compatible with chunking.

*Rationale:* Output created in a substate is a result; testing ^quiescence t stops chunking of actions and waits for elaborations to settle.

*If violated:* without ^quiescence t on the top state no external action fires there

*Example:*

```
(state <s> ^operator <o> ^quiescence t ^internal-actions false ^io.output-link <out>)
```

*Library rules:* agent-world\*apply\*init-agent-world

*Source:* agent-world/elaborations/external-operator-application.soar:agent-world\*apply\*operator\*external\*argument0 etc.; initialize-agent-world.soar:agent-world\*apply\*init-agent-world

**L10-007** (Requirement, library: agent-world, status: Accepted, formerly W-APP-007) — The internal application rule of a task-action operator tests ^internal-actions true on the state, the operator's ^name and arguments, and ^pre-conditions-satisfied true. It changes the world model directly (objects and relation objects, replacing old values) to the action's effect.

*Rationale:* Look-ahead must predict the action's effect; MEA operators apply only once preconditions are satisfied.

*If violated:* look-ahead never changes the world (no-change impasses) or applies before preconditions hold

*Example:*

```
(state <s> ^operator <o> ^internal-actions true) (<o> ^name clean-object ^argument1 <obj> ^pre-conditions-satisfied true)
```

*Task supplies:* yes

*English form:* Effect of &lt;action&gt;: &lt;changes to objects and relations&gt;.

*Domain rationale:* The agent needs a model of each action's effect to plan ahead.

*Source:* Thor-Soar Agent Documentation (thor.txt) 'Internal Application' (applyclean-objectinternal)

**L10-008** (Library definition, library: agent-world, status: Accepted, formerly W-APP-008) — Some library rules are flagged :o-support so that what they create persists although they test no selected operator: output clean-up (removing completed commands and agent events, recording command errors); output-error and failed-operator records (L10-019); removal of completed-operator and operator-progress marks; stuck counting (L19-007); the ^desired-handle records of desireds-list (L8-036); achieved-all-next-desireds; ^better lower under a cost metric (L15-023); future events (unexpected completion, look-ahead property changes, and since 4 Dec 2026 their real-world completion: clearing, property changes and new desireds, L18-001, L18-008, L18-009); in object-world, smem storage and clean-up and the world-from-scene copy of attended objects; and, under iterative deepening, the removal of an out-of-date ^minimum-numeric-value (L16-020) and the lower-bound rules. Five more test the selected operator and carry the flag only to make the support explicit: the two step-cost applications (L15-022) the rule that creates the evaluation when evaluate-operator is selected, and the two that stamp it with the current depth and remaining count (L16-025).

*Rationale:* Persistent bookkeeping independent of the current operator.

*See:* related L0-042 (overlap)

*Source:* agent-world/elaborations/output.soar, cost.soar, achieved-desired-operators.soar; agent-world/elaborations/future-event.soar; object-world/elaborations/smem.soar, smem-store-object.soar, smem-store-in.soar, world-from-scene.soar; selection-world/Impasse__Operator_Tie/evaluate-operator.soar; selection-world/Impasse__Operator_Tie/elaborations.soar, evaluate-operator.soar, lower-bound.soar

**L10-009** (Library definition, library: agent-world, status: Accepted, formerly W-APP-009) — When ^top-state.environment is none, every state has ^internal-actions true. Otherwise real states have ^internal-actions false, and evaluate-operator states and the states below them have ^internal-actions true.

*Rationale:* Internal application on all states for tasks with no environment.

*If violated:* internal apply rules do not fire

*Library rules:* agent-world\*elaborate\*state\*internal-actions\*no-environment, agent-world\*elaborate\*state\*internal-actions\*false

*See:* related L10-003 (overlap); L22-002 (overrides this row for a model of another agent)

*Source:* JEL, 12 Nov 2026

**L10-017** (Requirement, library: agent-world, status: Accepted) — Two attributes answer two questions; a rule tests the one that matches its question. ^internal-actions answers "how is an operator applied?": internal application rules test ^internal-actions true, external application rules ^internal-actions false. ^real answers "is this situation hypothetical?": rules that must act only in look-ahead test the state's ^real false (or (&lt;w&gt; ^real false) when they already match the world), and rules that must act only on the real situation test ^real true. The values: real state of a task with an environment: internal-actions false, real true; real state of an internal problem (^top-state.environment none): internal-actions true, real true; look-ahead (evaluate-operator state and below): internal-actions true, real false.

*Rationale:* An internal problem applies every operator internally yet its top state is real, so the two questions have different answers there; one internal application rule then serves both the internal problem and look-ahead, while look-ahead bookkeeping never fires in a real state.

*If violated:* A look-ahead rule that tests ^internal-actions true also fires in the real state of an internal problem; an application rule that tests ^real false never applies operators in an internal problem.

*Example:* finish-future-event tests ^internal-actions true (it applies an event's effect, so it runs in an internal problem's real state too); the tie-impasse depth step tests ^real false (look-ahead bookkeeping).

*See:* related L7-004; L10-002; L10-003; L10-007; L10-009; L16-005

### Output and events

**L10-014** (Library definition, library: agent-world, status: Accepted, formerly W-OUT-005) — agent-world removes an output command once its ^status is one of the output map's ^done-status values, and logs the ^error-info of a command whose ^status is one of its ^error-status values; such a command stays. The default map's done statuses are interrupted, complete and success; its error statuses are error and failure. From v2.50 the error command of the selected operator is removed once its failure is recorded (L10-019), unless the operator has ^handles-output-error true (L10-020).

*Rationale:* Keeps the output-link clean without per-operator removal rules.

*Example:*

```
(<ol> ^<command> <v>) (<v> ^status complete), complete a done status of the map --> (<ol> ^<command> <v> -)
```

*Library rules:* agent-world\*elaborate\*output-link\*remove-command, agent-world\*elaborate\*output-link\*error

*See:* related L10-018; L10-002; L10-019

*Source:* agent-world/elaborations/output.soar

**L10-015** (Library definition, library: agent-world, status: Accepted, formerly W-OUT-006) — ^agent-event structures on the output-link are removed once the environment marks them ^status complete.

*Rationale:* Same output protocol as perform-action.

*Library rules:* agent-world\*elaborate\*top-state\*any\*remove\*completed\*agent-event

*Source:* agent-world/elaborations/output.soar:agent-world\*elaborate\*top-state\*any\*remove\*completed\*agent-event

**L10-016** (Library definition, library: agent-world, status: Accepted, formerly W-OUT-007) — When the selected operator's output command reports one of the output map's ^success-status values during an active interaction segment, agent-world adds ^events.executed-action.action-handle &lt;h&gt;; when an output command reports one of its ^error-status values it adds ^events.failed-action.action-handle &lt;h&gt;. Whether the run is then interrupted is up to ^flags.output-error (L10-019): only its value interrupt does so.

*Rationale:* Reports action outcomes to the interaction/learning layer.

*Example:*

```
(<events> ^executed-action <a>) (<a> ^action-handle put-in)
```

*Task supplies:* yes

*Library rules:* agent-world\*apply\*operator\*external\*report\*action-event\*success, \*success\*action-handle, \*report\*failed-action\*event

*English form:* When the environment reports that &lt;action&gt; succeeded, the agent notes it (goals of the form "&lt;action&gt; was done" use this).

*Domain rationale:* Some goals are about actions done, not states reached.

*See:* related L10-018; L10-019; L10-019

*Source:* agent-world/elaborations/external-operator-application.soar:agent-world\*apply\*operator\*external\*report\*action-event\*success, \*report\*failed-action\*event

**L10-018** (Requirement, library: agent-world, status: Accepted) — The description of an agent and its environment states how the environment takes actions on the output-link: the command form and the statuses it reports. The agent declares it as ^environment-output-map &lt;m&gt; on the top state, with ^command &lt;attr&gt; and ^name-attribute &lt;attr&gt; (or ^command-is-action-handle true), ^argument1 to ^argument7 &lt;attr&gt;, ^done-status, ^success-status and ^error-status values, optional ^action entries (^action-handle &lt;h&gt; with their own command and argument fields) for actions written differently, and ^rules environment when the environment's own rules write the commands. Without a declaration the library's default map applies: the ^perform-action form of Thor-Soar (L20-042), which the test harnesses complete. Generators write the declaration from the description, and write any environment-effect rules they generate (rules that apply a completed command to the agent's world) for the same form.

*Rationale:* Environments have different interfaces; a declared map lets the library write any of them, so a new environment needs no output rules.

*If violated:* Commands in a form the environment does not read; or environment-effect rules that never match the commands the library writes.

*Example:*

```
sp {my-env*elaborate*environment-output-map
   (state <s> ^superstate nil)
-->
   (<s> ^environment-output-map <m>)
   (<m> ^command-is-action-handle true ^argument1 block ^argument2 destination
        ^done-status complete ^success-status complete ^error-status error)}
```

*Task supplies:* ^environment-output-map, when the environment does not take the default ^perform-action form

*Library rules:* agent-world\*elaborate\*top-state\*output-map\*environment, \*default

*English form:* The environment takes actions as &lt;command form&gt;, with arguments &lt;how&gt;, and reports &lt;done | success | error&gt; as &lt;values&gt;.

*Domain rationale:* How actions reach the environment is part of the environment specification.

*See:* related L10-002; L10-014; L10-016; L20-042; L1-022; L2-014; L3-028; L3-091

*Source:* JL decision, 23 Nov 2026; library v2.47 candidate

**L10-019** (Library definition, library: agent-world, status: Accepted) — Output errors. When the selected operator's own output command (the one that carries its action handle and arguments) reports one of the output map's ^error-status values, agent-world adds a record to the top state, (&lt;top&gt; ^failed-operators.failed-operator &lt;f&gt;) with ^operator-name, ^argument1 to ^argument7 (object handles, or the values), ^reason output-error and ^error-info, and removes the command from the output-link. In every state, real or look-ahead, a proposed operator with the same name and argument handles as a record is rejected until the world changes. A record is made with ^rejecting true and rejects only while it has it; a rule that matches only when a rejecting record exists removes ^rejecting when an external command reports one of the output map's done statuses, so a run without failures does no bookkeeping. A record that no longer rejects is kept and counts the operator's failures (^failure-count); the operator may be retried each time the world changes, and when it has failed on more retries than ^flags.failed-operator-retries allows (default 2, so on its third failure), the record gets ^permanent true and rejects until the task ends. goal-completed removes all records. ^flags.output-error selects the behaviour: reject (the default: record, remove, reject until the world changes, and the run continues), interrupt (record, then interrupt, for debugging) or fail (record, then mark the top state ^failure &lt;desireds&gt;, so the task ends at once). The record does not depend on ^events; with ^events present the failed-action event of L10-016 is still added. In a task with no external environment (^environment none) the world has changed when a task operator with its preconditions satisfied is applied in a real state.

*Rationale:* An action the environment refuses must not leave the agent waiting on an operator that can never finish, and planning must stop choosing it. The language layer (^events) is not always loaded.

*If violated:* The refused operator stays selected and the agent waits without end (Thor-Soar, 1 Dec 2026: open-container on a pan, then wait until the run was cancelled).

*Example:*

```
(<f> ^operator-name open-container ^argument1 Pan49 ^reason output-error ^error-info |Pan is not an Openable object|)
```

*Task supplies:* no

*Library rules:* agent-world/elaborations/failed-operators.soar: agent-world\*apply\*operator\*external\*output-error\*record, \*repeat; agent-world\*elaborate\*state\*failed-check, agent-world\*elaborate\*failed-check\*argument-ok\*none|handle|value, \*match; agent-world\*compare\*failed-operator\*reject; agent-world\*elaborate\*failed-operator\*world-changed, \*world-changed\*internal, \*argument\*handle|value, \*error-info, \*output-error\*interrupt, \*output-error\*fail; agent-world\*elaborate\*failed-operator\*permanent; agent-world\*apply\*goal-completed\*clean-up-topstate\*remove\*failed-operator

*See:* related L10-014; L10-016; L3-053; L6-007; L10-020; L19-007; L17-003; L10-023

*Source:* JL, 1 Dec 2026 (review of agent-world); Proposals/Proposal-Output-Errors-and-Task-Failure.docx

**L10-020** (Requirement, library: agent-world, status: Accepted) — An operator whose own rules read the error status of its output command and remove the command (an action issued to find out whether it is possible) has ^handles-output-error true. The library's output-error rules (L10-019) do not apply to it.

*Rationale:* Exploration issues actions that are expected to fail; their errors are information, not failures.

*If violated:* The library removes the command before the task rule reads its status, and rejects the exploring operator.

*Example:*

```
(<op> ^name explore-test-action ^handles-output-error true)
```

*Task supplies:* yes

*Library rules:* agent-world\*apply\*operator\*external\*output-error\*record, \*repeat (they test -^handles-output-error true); thor-soar\*elaborate\*operator\*explore\*handles-output-error

*English form:* &lt;Action&gt; is tried to find out whether it is possible; its failure is information, not an error.

*Domain rationale:* Some actions are experiments.

*See:* related L10-019

*Source:* JL, 1 Dec 2026 (review of agent-world); Proposals/Proposal-Output-Errors-and-Task-Failure.docx

**L10-021** (Requirement, library: agent-world, status: Accepted) — The description of an agent and its environment includes the environment interface: every input-link attribute the agent may test, with its values and when it is present (on every object, only on some, only in some configurations), and every output command with its arguments and the statuses it reports (L10-018). It comes with an input-link captured from the configuration the agent will run in. Input rules test no attribute the interface does not list; a property the agent needs that the input does not report is derived from reported attributes (Thor: L20-055).

*Rationale:* Agents are written against the interface as it is, not against a description that may have drifted. A captured input-link cannot be out of date.

*If violated:* Input rules test attributes that never arrive, and the operators that depend on them are never proposed, with no error.

*Example:* Thor: Thor Kitchen Perception and Motor Interface Specification (7 Dec 2026), with the FloorPlan1 input-link sample.

*Task supplies:* yes

*English form:*

```
(no English: the environment specification gives it)
```

*Domain rationale:* The interface belongs to the environment, not to the task.

*See:* related L10-018; L12-001; L18-004; L20-042; L20-055

*Source:* JL, 7 Dec 2026 (evaluation of the stage 1 clean-room agent)

**L10-023** (Library definition, library: agent-world, status: Accepted) — Optional limit on how long a command may wait. An environment that never gives a command a final status leaves the agent waiting, since the command stays on the output-link (L10-014) and a state with a pending command is not stuck (L19-007). ^flags.output-wait-limit &lt;n&gt; sets a limit: when the selected operator's own command has waited n decisions without one of the output map's done or error statuses, agent-world gives the command ^status no-response, which is then one of the map's error statuses, so the command is handled as any other output error (L10-019). The flag has no default, so by default there is no limit. Decisions are counted only while the operator's substate has nothing else to do and no future event is pending.

*Rationale:* Some environments lose a command or never answer it; others are slow on purpose, so only the agent's designer can say how long is too long.

*If violated:* Without a limit, an agent whose environment loses a command waits until it is stopped. With a limit that is too low, a slow command is taken as failed while the environment still carries it out.

*Example:*

```
(<s> ^flag-override <f>) (<f> ^output-wait-limit 50)
```

*Task supplies:* ^flag-override.output-wait-limit, only when the environment can fail to answer

*Library rules:* agent-world/Impasse__State_No-Change/output-wait.soar: agent-world\*elaborate\*state-no-change\*waiting-command\*named, \*action-handle; agent-world\*propose\*output-wait, \*first; agent-world\*apply\*output-wait, \*first; agent-world/elaborations/output.soar: agent-world\*elaborate\*top-state\*output-map\*no-response; agent-world\*elaborate\*output-link\*no-response; agent-world\*elaborate\*output-wait\*remove (v2.69)

*English form:* If the environment does not answer an action within &lt;n&gt; decisions, the action has failed.

*Domain rationale:* An action that nobody answers is given up after a while.

*See:* related L10-014; L10-019; L10-018; L19-007; L6-007

*Source:* JL, 29 Dec 2026 (review of the conventions, gap G2: "optional limit")

### Application/output

**L10-022** (Requirement, library: thor-soar, status: Accepted) — After an external action that creates or transforms objects (break, slice, open, cook), the agent perceives the result before it reasons about the new objects: an operator that acts on an object made by the action waits until that object is perceived, or until the agent has looked where it should be (L13-031). The object that was replaced is removed from the scene, not only from the world.

*Rationale:* The environment reports a new object only once perception sees it; an operator selected before that has nothing to bind to.

*If violated:* An operator waits forever for an object that has not been perceived yet (finish-broken-egg before the cracked egg was seen), or the replaced object is attended again and duplicates the plan (two tied cook-microwave operators).

*Task supplies:* yes

*Library rules:* thor-soar\*propose\*look-for-broken-egg, thor-soar\*apply\*finish-broken-egg\*remove-original (finish-broken-egg.soar); thor-soar\*propose\*assume-unseen-slices, thor-soar\*apply\*assume-unseen-slices\*remove-object (remove-destroyed-object.soar). In the library since v2.53.

*Domain rationale:* Look at what you just did before relying on it.

*See:* related L7-024; L20-050; L13-031

*Source:* THOR-Soar docs/Soar Conventions-1-20-2024.docx section 5 (THOR-Soar PR 33, 18 Dec 2026); drafted 28 Dec 2026

## L11 Learning

Chunking conventions for agent-world programs.

### Learning: chunking

**L11-002** (Library definition, library: agent-world, status: Accepted, formerly W-CHK-003) — The rules that copy an operator's desireds into a substate test ^desired-count with $, so that a chunk is specific to the count.

*Rationale:* Chunk generality control.

*If violated:* overgeneral chunks

*Library rules:* agent-world\*elaborate\*substate\*operator\*desireds

*Source:* agent-world/elaborations/_all.soar:agent-world\*elaborate\*substate\*operator\*desireds (comment)

**L11-003** (Requirement, library: agent-world, status: Accepted, formerly W-CHK-004) — A rule whose result can reach a chunk does not test the absence of structure in a substate, such as a look-ahead world (L3-062). A concept that tests absence and decides operator legality (clear, empty, opposite) is therefore a maintained relation: created and removed by the operator applications that change it, and tested with positive conditions.

*Rationale:* Chunking leaves negations over substate structure out of the chunk (allow-local-negations on), so the chunk is over-general; with allow-local-negations off Soar learns almost nothing.

*If violated:* Over-general chunks: with chunking on, look-ahead prefers longer or blocked paths (Hanoi 2 discs: 4 moves on 2 of 6 seeds).

*Example:*

```
(<w> ^clear <cd> - <nc>) (<nc> ^argument1 <old>) in the move application, instead of an elaboration that tests -{(<w> ^on <r>) (<r> ^argument2 <o>)}
```

*Task supplies:* yes

*Library rules:* gen_hanoi.py, gen_blocks.py (test set v1.26); library v2.29 copies one-argument declared relations

*English form:* &lt;Concept&gt; (for example clear, empty) holds when &lt;condition&gt;, and actions &lt;list&gt; change it as follows: &lt;changes&gt;.

*Domain rationale:* Concepts defined by the absence of something are stated with the actions that change them.

*See:* related L3-100 (general form); L8-035 (exceptions for the library marks of unachieved desireds)

*Source:* FINDING-chunking-overgeneral.md; World-Conventions-Spec-v5 section 3

**L11-005** (Requirement, library: agent-world, status: Accepted, formerly W-CHK-006) — Task rules test object handles with $: ^object-handle $ &lt;h&gt; (and ^argument1.object-handle $ &lt;h&gt;), so that a chunk keeps the handle as a constant. Until the Soar 9.6.50 defects are fixed: no $ inside a negated condition, and none inside a { } test that also holds a relational test.

*Rationale:* Chunking turns handles into variables and adds no inequality between them, so a chunk learned for one object can fire for another. Cost: chunks transfer only to the same named objects.

*If violated:* Over-general chunks: Hanoi 2 discs takes 4 moves on 2 of 6 seeds when it reuses its chunks (operator step: 3 to 8 moves). With $ in the excepted places: Soar reports "bad test type in hash_test ... cannot recover" (negated condition) or crashes when the rule loads ({ &lt;&gt; &lt;x&gt; $ &lt;h&gt; }).

*Example:*

```
(<b> ^object-handle $ <bh>) (<d> ^object-handle { <> <bh> <dh> }) in a blocks-world proposal
```

*Task supplies:* yes

*Library rules:* worldgen v18 wg.literalize_handles (default Task(literal_handles=True)); test set v1.27 gen__\* rules

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L3-099 (general form)

*Source:* FINDING-chunking-overgeneral.md (update of 15 Nov 2026); World-Conventions-Spec-v6 section 2; soar-dollar-bugs.zip (bug report)

**L11-008** (Requirement, library: agent-world, status: Accepted) — When a result in look-ahead stands for an unknown outcome because a semantic or episodic retrieval found nothing (for example, no episode matches the cue for the tied operator, so the evaluation is set to a default such as partial-success), the rule that writes that result tests ^quiescence t, so no chunk is learned from it. Testing the cue does not make such a chunk correct: the cue is already tested, and what the result depends on is the absence of a matching memory, which is not in working memory and can change as memory grows. Results computed from what a retrieval did return (an action model replayed from a retrieved episode) are learned as usual.

*Rationale:* A chunk over a no-match default turns a one-time guess into a permanent evaluation of the operator in that situation, and the selection rules then turn it into a learned preference. Neither kernel setting is a fit: allow-opaque off does not apply (the no-match path recalls nothing), and allow-local-negations off stops this but also most other learning, for every agent.

*If violated:* blocks-world-epmem (standard Soar family, chunk always, Soar 9.6.6): the model-unknown rule's partial-success 2.5 is chunked without any test of the retrieval, partial-success becomes a learned best preference, and from decision 46 the agent alternates A-&gt;C and A-&gt;B without a tie until the 3,000-decision cap (0/3 seeds). With ^quiescence t on that rule: 3/3 seeds in both runs (174, 329, 129 decisions; run 2 217, 13, 47), and the action-model rules from real retrievals are still learned.

*Example:*

```
sp {blocks-world*model*unknown (state <s> ^operator <m> ^quiescence t) (<m> ^name model-unknown) ... --> (<ev> ^symbolic-value partial-success ^numeric-value 2.5)}
```

*Task supplies:* yes (the task rule that writes the default for an unknown outcome)

*Library rules:* None

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Learning correctness; no domain content.

*See:* related L3-064; L3-065 (this row overrides it); L0-094; L11-003; L14-068; L3-108 (general form)

*Source:* JL decision, 25 Nov 2026; analysis of blocks-world-epmem with chunk always (families run on library v2.47)

**L11-009** (Requirement, library: agent-world, status: Accepted 25 Nov 2026 (afternoon): familygen too (JL: both, with L3-104). Families, chunk only, seeds 1-3: with the declarations alone the 6x6 KenKen variants became 15-70 times slower (the in-tuple declaration made the reorderer join ^objects.object <t> <x> first in drop-tuple); with L3-104 as well, 174 of 174 seeds solve (as before), kenken-6-1 4.0 s, knights-8 58 s CPU (75 s before), knights-6 22 s (10 s), kenken-6-2 more decisions (1,343 / 1,485 / 975 vs 735 / 862 / 1,096). Instant Insanity: the orient declaration alone solves seed 1 (5,219 decisions); the object declaration alone does not. wg.py held for a decision on how to choose the declarations. Evening 25 Nov 2026 (JL): released in wg.py as well, with L3-104, so every generator writes them.) — Generated task rules declare every many-valued attribute of the world before any chunk is learned: production optimize-attribute (alias multi-attributes) for ^object, sized by the number of objects, and for each type set ^T (L7-029), sized by the number of objects of that type, at least 2 (JL, 29 Nov 2026) (a type whose name is also used as another attribute gets none: the hint is per attribute name and would reorder those conditions too; zebra-world: ^value on its marks), and for every relation of the task (declared, maintained, or added by an operator), sized by its number of tuples in the initial world, at least 2. The WorldSpec generators write these lines after the header (WorldSpec/Compile.lean, matchHints; worldgen/spec_backend.py, match_hints); paths A and B write the same lines. familygen writes the same lines at the end of each variant's _firstload.soar (Variant.matchHints), together with L3-104. wg.py writes them too (match_hints, read from the generated rules), and wg.finish adds them to the English-world rules. With more than one desired, ^desired is declared with a size above every other declaration (the largest other size plus the number of desireds), so a learned rule that tests several desireds joins them after the narrower tests.

*Rationale:* Chunks learned in look-ahead test several values of one attribute at once (several relation tuples, many ^object links). Without a hint the reorderer assumes one value per attribute and can join those conditions before the constant tests that narrow them, so the partial matches of one chunk can exhaust memory. The declaration changes condition order only, never what matches; it applies to rules loaded after it, which includes every chunk, so it may follow the library.

*If violated:* Instant Insanity (WorldSpec, library v2.47, chunk only): two chunks of 70-80 conditions learned at decision 5,201 (five ^orient tuples, 13 ^object links) take memory from about 150 MB past 5.5 GB and the run is killed, seeds 1-3. With the generated declarations (object 77, orient 72, unplaced 4, unplaced-next 3, unplaced-first 2, placed 2): 3/3 seeds solve in 5,170 / 5,367 / 5,358 decisions, about 225 MB at most; learning off unchanged (18,874 / 18,692 / 19,208).

*Example:*

```
production optimize-attribute object 77
production optimize-attribute orient 72
production optimize-attribute placed 2
```

*Task supplies:* nothing (generated)

*Library rules:* None

*See:* related L3-095 (general form); L11-003; L21-001

*Source:* JL decision, 25 Nov 2026 (To-do row 44); Soar Manual production optimize-attribute

**L11-010** (Guidance, library: agent-world, status: Accepted) — Known Soar kernel defects (Soar 9.6.50) that make learned rules wrong; each has a test case in Soar/bugs. (1) RL templates: after init-soar, rl_build_template_instantiation reuses the EBC variablization map, so template instances bind one variable to two identifiers and never match (Soar/bugs/rl-template; RL tasks run over several episodes with init-soar between them). (2) Retracted support: a learned rule is explained by the support a WME had when a rule matched it, though that support has since retracted and another instantiation now holds the WME, so the rule tests the wrong reason (ebc-stale-support). (3) Lost constraints: a rule learned from a trace through the firing of a rule learned just before it loses the inequality tests that reached the earlier rule from substate conditions (ebc-lost-constraints). Until they are fixed, an over-general or unusable learned rule is checked against these three before the task's rules are changed, and a task they affect runs without learning or is held out (bridge-and-torch, mac-rl).

*Rationale:* These are faults of the architecture, not of the task's rules: rewriting the task (four goal forms were tried for bridge-and-torch) does not remove them, and they can make a correct task look wrong.

*If violated:* Time spent rewriting correct task rules; tasks recorded as learning failures for the wrong reason.

*See:* related L11-005; L3-099; L8-031; L3-112 (general form)

*Source:* 29 Nov 2026 (JL): explain and minimal test cases, Soar/bugs/ebc-stale-support and Soar/bugs/ebc-lost-constraints; Soar/bugs/rl-template (write-up and fix of 28 Nov 2026).

### Learning: RL

**L11-006** (Library definition, library: agent-world, status: Accepted, formerly W-CHK-001) — With ^flags.rl true, a state that has a ^reward-link and whose ^success is its ^desireds gets reward 1.0 on its reward-link, and a state whose ^failure is its ^desireds gets -1.0 (no success reward then). A task does not add its own reward for ^failure. RL is otherwise unsupported by the library.

*Rationale:* Placeholder RL support.

*Library rules:* agent-world\*elaborate\*state\*reward; agent-world\*elaborate\*state\*reward\*failure

*See:* related L6P-007

*Source:* agent-world/elaborations/reward.soar; Thor-Soar Agent Documentation (thor.txt) 'Flags' ^rl

**L11-007** (Choice, library: agent-world, status: Accepted) — Set ^rl true only for tasks run over repeated episodes, where values learned in one episode help the next. The library gives a reward for success and for failure (L11-006); any other reward comes from the task. A single-problem run gains nothing from it.

*Rationale:* RL learns across episodes; within one problem it only adds rules and updates.

*If violated:* Extra cost with no benefit.

*Task supplies:* ^flag-override.rl, and task rewards when success alone is too sparse

*English form:* The task is repeated over episodes; reward: &lt;success only | other rewards&gt;.

*Domain rationale:* Learning from reward helps only when episodes repeat.

*See:* related L11-006; L14-036; L3-101 (general form)

## L12 Scene and attention

Holds when attention (attend/remove) over the scene is in use.

### Flags and constants

**L12-008** (Choice, library: object-world, capacity: scene and attention, status: Accepted) — Flags read by object-world, with defaults set in object-world/_flags.soar (a task overrides them through ^flag-override): smem-store (false; true stores scene objects and relations in semantic memory, L19-008) and explore (false; with false, goal-completed adds the scene's ^in relations to ^smem-storage-structure.initial-in-relations before storing it, L19-009; Thor-Soar's exploration operators also read it).

*Rationale:* Listed by library (L6-011).

*Library rules:* object-world\*elaborate\*flags\*default\*smem-store, \*explore

*See:* related L6-011; L19-008; L19-009

*Source:* JL, 4 Dec 2026 (object-world review; project doc claude/object-world-conventions-review-2026-12-04.md)

### World/state

**L12-001** (Requirement, library: object-world, capacity: attention (attend/remove), status: Accepted, formerly W-WLD-012) — The top state has ^scene; its ^objects.object structures describe every object the agent knows about: those it currently perceives and those it remembers from earlier input or has retrieved from semantic or episodic memory. The task's input processing creates each ^scene.objects.object with an ^object-handle; the task may mark which scene objects are currently perceived.

*Rationale:* The world is built from the scene.

*If violated:* no objects enter the world

*Task supplies:* yes

*Library rules:* object-world\*elaborate\*world-from-scene\*attended-object

*English form:*

```
(no English: the environment specification says what the agent perceives)
```

*Domain rationale:* Perception belongs to the environment specification.

*Source:* agent-world/initialize-agent-world.soar (creates empty ^scene.objects); Thor-Soar Agent Documentation (thor.txt) 'Scene'

**L12-002** (Requirement, library: object-world, capacity: attention (attend/remove), status: Accepted, formerly W-WLD-013) — The top state's ^attends has one ^attend &lt;object-handle&gt; for each scene object that is to be in the world. The task creates them.

*Rationale:* Keeps the world small; only attended objects are reasoned about.

*If violated:* objects never copied to world

*Task supplies:* yes

*Library rules:* object-world\*elaborate\*world-from-scene\*attended-object

*English form:* Attend to: &lt;objects named in goals, objects needed by actions&gt;.

*Domain rationale:* The agent reasons only about the objects relevant to the task.

*Source:* agent-world/initialize-agent-world.soar; Thor-Soar Agent Documentation (thor.txt) 'Attends.attend'

**L12-003** (Library definition, library: object-world, capacity: attention (attend/remove), status: Accepted, formerly W-WLD-014) — For each attended handle the library adds the scene object itself (the same identifier, not a copy) to the anchored world's ^objects, with o-support, on the top state only, when no world object has that handle.

*Rationale:* World and scene share object identifiers.

*Library rules:* object-world\*elaborate\*world-from-scene\*attended-object

*See:* related L0-042 (overlap); L12-004 (overlap)

*Source:* object-world/elaborations/world-from-scene.soar:object-world\*elaborate\*world-from-scene\*attended-object

**L12-004** (Library definition, library: object-world, capacity: attention (attend/remove), status: Accepted, formerly W-WLD-015) — The rule that adds attended scene objects to the world is flagged :o-support and tests no selected operator, so a world object persists after its attend is removed. The library does not remove unattended objects.

*Rationale:* World is a memory of attended objects, not a reflection of input.

*If violated:* stale objects remain

*Library rules:* object-world\*elaborate\*world-from-scene\*attended-object

*See:* related L0-042 (overlap); L12-003 (overlap)

*Source:* object-world/elaborations/world-from-scene.soar

**L12-006** (Library definition, library: object-world, capacity: scene and attention, status: Accepted, formerly W-SUB-007; L20-023) — Operator no-change substates get the superstate's ^scene (object-world).

*Library rules:* object-world\*elaborate\*substate\*scene

*Source:* object-world/elaborations/scene.soar:object-world\*elaborate\*substate\*scene

**L12-009** (Requirement, library: object-world, capacity: scene and attention, status: Accepted) — When the input names an object by handle that is not itself on the input-link (a container's ^contains-object-handle for an object inside it or out of view), the task's input rules create a scene object with that ^object-handle, marked as not perceived (L12-001), and write the relation to it (L12-007). When the object is perceived, its input attributes go on that same scene object and the mark is removed; no second scene object is made for the handle.

*Rationale:* A scene relation needs scene objects for its arguments (L12-005, L12-007). Without a placeholder, the knowledge that the carrot is in the fridge is lost until the fridge is opened.

*If violated:* Containment the input reports is dropped; the agent must search containers it could have known about.

*Example:* Input: (&lt;fridge&gt; ^object-handle Fridge40 ^contains-object-handle Carrot17), Carrot17 not on the input-link. Scene: (&lt;c&gt; ^object-handle Carrot17) marked not perceived, and in(Carrot17, Fridge40).

*Task supplies:* yes

*English form:*

```
(no English: the environment specification says what the agent perceives)
```

*Domain rationale:* What the agent knows about includes what it was told is inside something.

*See:* related L12-001; L12-005; L12-007; L13-016; L20-056

*Source:* JL, 7 Dec 2026 (evaluation of the stage 1 clean-room agent)

**L12-010** (Requirement, library: object-world, capacity: attention (attend/remove), status: Accepted) — A scene object is not removed or changed because perception stopped reporting it. It keeps its last known position and its relations (in, on), and is marked for whether it is currently perceived (^in-view) and where the belief came from (^derived-from-input for perceived, ^memory-retrieved true for memory). Only a percept that contradicts it (seen elsewhere, or not seen where it should be after a look) changes it.

*Rationale:* A detector misses objects from one frame to the next; a scene that follows every miss makes the agent forget and replan constantly.

*If violated:* With a trained detector the agent loses track of objects that flicker out of detection, and re-plans or searches for objects it already knows.

*Task supplies:* yes

*Library rules:* thor-soar update-scene-smem-object-visible (remove-changed-feature and its list of internal attributes, L20-060)

*Domain rationale:* Not seeing something for a moment does not mean it is gone.

*See:* related L12-001; L20-060; L20-062

*Source:* THOR-Soar docs/Soar Conventions-1-20-2024.docx section 5 (THOR-Soar PR 33, 18 Dec 2026); drafted 28 Dec 2026

### Relations

**L12-005** (Library definition, library: object-world, capacity: attention (attend/remove), status: Accepted) — A relation object on the top state's scene (^&lt;relation&gt; &lt;r&gt; with ^argument1, and optionally ^argument2 and ^argument3, each a scene object) is also on the anchored world, on the top state only, while every one of its arguments is itself a world object (the same identifier). The relation object is shared with the scene, not copied, and is i-supported: it leaves the world when it leaves the scene or when an argument is not in the world. A task that needs a relation in the world attends both of its objects.

*Rationale:* The world is built from the scene (L12-001, L12-003); relations reach the world the same way as objects, and a world never holds a relation to an object outside it, which the look-ahead copy assumes (L3-104).

*If violated:* a relation that points outside the world is copied into a look-ahead world with its outside argument uncopied, so look-ahead changes to that argument change the real scene object; or relations never reach the world

*Task supplies:* no (attention to both objects: yes)

*Library rules:* object-world\*elaborate\*world-from-scene\*attended-relation

*English form:*

```
(no English: the environment specification gives it)
```

*Domain rationale:* Perception of relations belongs to the environment specification.

*See:* related L12-001; L12-003; L3-104; L7-016; L20-044

*Source:* JL, 30 Nov 2026 (Thor-Soar conversion, input to world, piece 3)

**L12-007** (Requirement, library: object-world, capacity: scene and attention, status: Accepted) — A task whose input describes relations between objects writes them on the scene as relation objects in the world's form (L7-016: ^argument1, optionally ^argument2 and ^argument3, each a scene object), and creates and removes them as its input changes. It does not write them on the world: the library puts a scene relation on the world while all its arguments are world objects (L12-005).

*Rationale:* One place where perception is interpreted; the world follows the scene.

*If violated:* A relation written straight on the world is not removed when an argument leaves the world, or is duplicated by the library.

*Task supplies:* yes

*Library rules:* object-world\*elaborate\*world-from-scene\*attended-relation

*English form:*

```
(no English: the environment specification gives it)
```

*Domain rationale:* Perception of relations belongs to the environment specification.

*See:* related L12-005; L7-016; L20-044

*Source:* JL, 4 Dec 2026 (object-world review; project doc claude/object-world-conventions-review-2026-12-04.md)

## L13 Grounding

Holds when grounding (object-world) is in use.

### Naming and files

**L13-001** (Requirement, library: agent-world, object-world, capacity: grounding, status: Accepted, formerly W-NAM-007) — A task's problem space carries no ^agent-world marker, including when the task uses grounding (find-object) or future-event locking: ^problem-space.agent-world true is deprecated (P-006) and no library rule tests it.

*Rationale:* Before P-006 some library rules fired only for agent-world problem spaces; the marker is now unused.

*If violated:* No effect on behavior; the attribute is dead weight and misleads readers.

*Example:*

```
(<ps> ^name thor-world)
```

*Task supplies:* no

*Library rules:* none (agent-world\*elaborate\*state\*reward and the find-object-direct proposals do not test it)

*Source:* Library P-006 (v2.14); agent-world/elaborations/reward.soar:agent-world\*elaborate\*state\*reward; object-world/find-object.soar

### Non-task operators

**L13-002** (Library definition, library: soar-base, agent-world, selection-world, object-world, capacity: grounding, status: Accepted, formerly W-NOP-004) — The library operators find-object, find-object-direct, wait, goal-completed and cutoff-search carry no ^task-operator, so the preference of L15-001 does not apply to them. object-world's failed-grounding and assume-successful-grounding have ^task-operator true (L13-016, L13-019).

*Library rules:* object-world\*propose\*find-object\* (6 rules); object-world\*propose\*find-object-direct\*object-handle\*in\*on, \*controlled-by; soar-base\*propose\*top-ps\*wait; agent-world\*propose\*goal-completed; selection-world\*propose\*evaluate-operator\*cutoff-search; object-world\*propose\*failed-grounding

*Source:* object-world/find-object.soar; object-world/find-object-direct.soar; object-world/Impasse__Operator_Tie/evaluate-operator/failed-grounding.soar; soar-base/simple.soar; agent-world/Impasse__State_No-Change/wait.soar; agent-world/goal-completed.soar; selection-world/Impasse__Operator_Tie/evaluate-operator/cutoff-search.soar

### Search control

**L13-003** (Library definition, library: object-world, capacity: grounding, status: Accepted, formerly W-SCT-001) — ^failed-grounding-desired &lt;d&gt; on a desireds structure rejects a find-object operator for &lt;d&gt; whenever an operator other than find-object is also proposed.

*Rationale:* Avoid repeated failed grounding.

*Library rules:* same

*Source:* agent-world/elaborations/search-control.soar:object-world\*compare\*avoid-desired\*search-control\*failed-grounding

**L13-004** (Library definition, library: object-world, capacity: grounding, time and future events, status: Accepted, formerly W-SCT-002) — Search control for find-object: mode a is better than mode b; find-objects are mutually indifferent; operators with an unanchored argument2 are worse than find-object; operators whose arguments are all anchored, or that use an anchored object with find-object's handle, are better; find-object for an object locked by a future event is rejected.

*Source:* object-world/find-object.soar:object-world\*compare\*find-object\*, object-world\*compare\*reject\*find-object\*future-event

**L13-021** (Library definition, library: object-world, capacity: grounding, status: Accepted) — The library has one preference for find-object-direct: smem-query is better than find-object-direct. All other search control among find-object-direct candidates is the task's (Thor: L20-017).

*Rationale:* Grounding from memory first.

*Library rules:* object-world\*compare\*find-object-direct\*smem-query

*See:* related L20-017

*Source:* object-world/find-object-direct.soar

### Grounding

**L13-005** (Requirement, library: object-world, capacity: grounding, status: Accepted, formerly W-GRD-001) — A desired object refers to a world object only by ^object-handle. When the handle is a placeholder for an object described in ^world-context (^anchored false), the object must be grounded (its handle replaced by a real world handle) by find-object or find-object-direct before a task operator can act on it.

*Rationale:* Delays grounding until needed; desired and world are connected only by shared handles.

*Example:*

```
(<desireds> ^desired.holding-object.object-handle |unanchored-object-egg-handle| ^world-context.objects.object <egg>) (<egg> ^class egg ^object-handle |unanchored-object-egg-handle| ^anchored false)
```

*English form:* &lt;role&gt; is any object of class &lt;class&gt;; it has to be found before it can be used.

*Domain rationale:* The task names a kind of object, not a particular one; the agent must find one in the world.

*Source:* Thor-Soar Agent Documentation (thor.txt) Desireds '^world-context'; object-world/find-object.soar; object-world/find-object-direct.soar

**L13-006** (Library definition, library: object-world, capacity: grounding, status: Accepted, formerly W-GRD-002) — find-object is proposed (acceptable only), in a state with ^desireds, when an unachieved desired names a handle that is not grounded in the anchored world. For a desired's ^object or ^holding-object: (a) no world object has the handle; (b) the object is in a world-context world; or (c) the world object with the handle has ^anchored false. For ^argument1 or ^argument2 of a relation desired, for the relations the task declares as ^grounding-relation (L7-032): the same cases, with ten proposals.

*Rationale:* Grounding is an MEA-style operator triggered by the goal.

*Library rules:* object-world\*propose\*find-object\*

*See:* related L8-008 (overlap); L7-032

*Source:* object-world/find-object.soar:object-world\*propose\*find-object\*

**L13-007** (Library definition, library: object-world, capacity: grounding, status: Accepted, formerly W-GRD-003) — A find-object operator has ^name find-object, ^super-desired, ^argument1 &lt;the desired object&gt;, optionally ^argument2 &lt;a world object&gt;, ^argument-count, and ^desireds with one desired, ^info.unanchored-object &lt;obj&gt; (optionally ^info.anchored-object), and ^desired-count 1. It has no ^task-operator.

*Source:* object-world/find-object.soar

**L13-008** (Requirement, library: object-world, capacity: grounding, status: Accepted, formerly W-GRD-004) — find-object's precondition is satisfied when the world has ^info &lt;i&gt; with ^unanchored-object (the same object-handle) and ^anchored-object &lt;a real object&gt;. The grounding operators in find-object's substate (a task-supplied search, an smem retrieval, or assume-successful-grounding) must create exactly this ^world.info structure.

*Rationale:* agent-world's info special case of achieved-desired turns it into ^pre-conditions-satisfied.

*If violated:* find-object never applies

*Example:*

```
(<world> ^info <i>) (<i> ^unanchored-object <u> ^anchored-object <a>) (<a> ^object-handle Egg12 ^anchored true)
```

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Library grounding; the English says only that objects must be found (L13-005).

*Source:* object-world/find-object.soar apply rules; elaborations/achieved-desired-operators.soar:object-world\*elaborate\*operator\*acheived-desired\*info

**L13-009** (Library definition, library: object-world, capacity: grounding, status: Accepted, formerly W-GRD-005) — When find-object applies, the placeholder ^object-handle on the desired object (and on matching super-desireds objects and the superoperator's ^argument1) is replaced by the anchored object's handle, ^anchored false becomes true, the world's ^info is removed and ^processed true is added to the world.

*Library rules:* object-world\*apply\*find-object\*object-found\*

*Source:* object-world/find-object.soar:object-world\*apply\*find-object\*object-found, \*-arg1, \*imaginary, \*super-desireds\*object, \*super-desireds\*object\*argument1

**L13-010** (Library definition, library: object-world, capacity: grounding, status: Accepted, formerly W-GRD-006) — find-object's ^argument1 is elaborated with every other desired object (in the state's desireds or the superoperator's effect-desireds) that has the handle of argument2, so one grounding rewrites them all; ^argument1 can be multi-valued.

*Source:* object-world/find-object.soar:object-world\*elaborate\*find-object\*object\*mea, \*object\*effect-desired

**L13-011** (Library definition, library: object-world, capacity: grounding, status: Accepted, formerly W-GRD-007) — find-object-direct grounds immediately (no substate, ^pre-conditions-satisfied true at proposal, best+indifferent so a random candidate is picked) when a world-context object is constrained only by ^class (or ^class plus one feature) and an anchored world object of that class (and feature) exists; variants pair both arguments of desired in/on relations and the stoveburner/stoveknob pair of a controlled-by desired.

*Rationale:* Grounding is trivial when the class alone determines the candidate set.

*Library rules:* object-world\*propose\*find-object-direct\*

*Source:* object-world/find-object-direct.soar:object-world\*propose\*find-object-direct\*

**L13-012** (Requirement, library: object-world, capacity: grounding, status: Accepted, formerly W-GRD-008) — A world-context object is constrained by at most ^class and one other feature (apart from ^anchored, ^object-handle, ^accessible and ^duplicate-of). An object with more constraints is not grounded by find-object-direct and is left to find-object.

*Rationale:* find-object-direct tests the absence of any other attribute.

*If violated:* slow grounding via search

*Task supplies:* yes

*English form:* Any object of class &lt;class&gt; [with &lt;one property&gt;].

*Domain rationale:* A kind of object is described by its class and at most one other property.

*Source:* object-world/find-object-direct.soar:\*class-only-one, \*class-plus-one; Thor-Soar Agent Documentation (thor.txt) Desireds '^object' (limited to two features)

**L13-013** (Library definition, library: object-world, capacity: grounding, status: Accepted, formerly W-GRD-009) — find-object-direct applies by rewriting the matching placeholder handle (and ^anchored false -&gt; true) wherever it occurs: the desired object, the world-context object, desired holding-object, super-desireds, the superoperator's argument1/argument2, relation arguments in desireds, and the superoperator's effect-desireds; the rules whose names end in 34 or in argument3/argument4 do the same for the second pair of a four-argument find-object-direct (both objects of a relation).

*Library rules:* object-world\*apply\*find-object-direct\*

*Source:* object-world/find-object-direct.soar:apply\*find-object-direct\*

**L13-014** (Library definition, library: object-world, capacity: grounding, status: Accepted, formerly W-GRD-010) — A desired object marked ^failed-grounding true is not proposed for find-object again.

*Library rules:* object-world\*propose\*find-object\* (-^failed-grounding true)

*See:* related L13-017

*Source:* object-world/find-object.soar (-^failed-grounding true in all proposals)

**L13-017** (Library definition, library: object-world, capacity: grounding, status: Accepted) — When failed-grounding applies under a find-object, object-world puts ^failed-grounding true on every desired object, held object and in/on/controlled-by/stored/discarded argument of the superstate's desireds with the find-object's handle (L8-037). A task clears the mark when the world changes so that grounding may succeed (Thor: after a slice, and when a destroyed object is removed).

*Rationale:* Every find-object proposal for the handle stops, not only the one that failed.

*Library rules:* object-world\*apply\*failed-grounding\*world\*same-handle, \*same-handle\*relation; thor-soar\*apply\*slice-object\*internal\*failed-grounding-try-again\*relation; thor-soar\*apply\*remove-destroyed-object\*failed\*find-object\*relation

*See:* related L8-037; L13-003

*Source:* JL, 4 Dec 2026 (Thor-Soar conventions analysis; project doc claude/thor-soar-conventions-analysis-2026-12-04.md)

**L13-019** (Library definition, library: object-world, capacity: grounding, status: Accepted, formerly W-GRD-012; L20-027) — failed-grounding (object-world): when a grounding desired (^info.unanchored-object of class C) has no anchored object of class C in the external scene and the object is not an argument of a declared grounding relation (L7-032) on the world, failed-grounding (^task-operator true, worst) is proposed. In look-ahead it sets the evaluation ^symbolic-value failed-grounding ^failed-grounding-info &lt;info&gt; (L14-067); otherwise it marks every desired object with the handle ^failed-grounding true (L13-017) and adds ^failed-grounding-desired to the superstate desireds (L13-003).

*Rationale:* Pushes the need to find the object to the top level, which can lead to exploration.

*Library rules:* object-world\*propose\*failed-grounding, apply\*failed-grounding\*

*See:* related L13-017; L13-003; L14-067; L20-029

*Source:* object-world/Impasse__Operator_Tie/evaluate-operator/failed-grounding.soar

**L13-020** (Library definition, library: object-world, capacity: grounding, status: Accepted, formerly W-GRD-015; L20-030) — find-object is not evaluated by look-ahead. object-world detects that find-object itself is being evaluated through the task's ^duplicate-look-ahead-operator or the library's ^look-ahead-operator copy (L14-070): when assume-successful-grounding is selected under an evaluate-operator state whose look-ahead operator is find-object, the evaluate-operator state gets ^no-evaluation &lt;desireds&gt; (L14-074: a worst preference, not chunked).

*Rationale:* Grounding can't be simulated in look-ahead.

*If violated:* n/a

*Library rules:* object-world\*apply\*assume-successful-grounding\*failue-if-would-assume-ground

*See:* related L13-016; L14-070; L14-069

*Source:* object-world/find-object/assume-successful-grounding.soar

**L13-022** (Library definition, library: object-world, capacity: grounding, status: Accepted) — object-world marks info desireds (L8-014). A state's desired (&lt;d&gt; ^info.unanchored-object.object-handle &lt;h&gt;), in ^desireds or ^termination-desireds, is achieved when the world's ^info (L13-023) has an unanchored object with handle &lt;h&gt; and an ^anchored-object, and unachieved otherwise. For a proposed operator the same mark is i-supported, and the anchored object is also written on the desired's ^info. In an evaluate-operator state the copy of a desired gets the original's ^info (the same identifier). agent-world counts these marks as for any desired.

*Rationale:* Grounding is object-world's; the count rules are agent-world's.

*Library rules:* object-world\*elaborate\*state\*achieved-desired\*info, \*unachieved-desired\*info; object-world\*elaborate\*operator\*acheived-desired\*info; object-world\*elaborate\*evaluate-operator\*copy-desired-info (object-world/elaborations/info-desireds.soar)

*See:* related L8-014; L13-008; L13-023; L8-019

*Source:* JL, 4 Dec 2026 (object-world review; project doc claude/object-world-conventions-review-2026-12-04.md)

**L13-023** (Requirement, library: object-world, capacity: grounding, status: Accepted) — ^world.info is the record that a placeholder has been matched to a real object: (&lt;world&gt; ^info &lt;i&gt;) (&lt;i&gt; ^unanchored-object &lt;the object with the placeholder handle&gt; ^anchored-object &lt;the anchored object found for it&gt;). The operators in find-object's substate write it (a task-supplied search, a memory retrieval, or the library's assume-successful-grounding in look-ahead). find-object's precondition reads it (L13-008), its application rewrites the handles and removes it (L13-009), and the info-desired marks read it (L13-022). An ^info with only ^unanchored-object means the object is being searched for; proposals test that it is absent so as not to propose twice.

*Rationale:* The contract between find-object and whatever does the finding.

*If violated:* find-object never completes, or an object is searched for twice.

*Example:*

```
(<world> ^info <i>) (<i> ^unanchored-object <placeholder> ^anchored-object <mug12>)
```

*Task supplies:* yes

*Library rules:* object-world/find-object.soar; object-world/find-object/assume-successful-grounding.soar; Thor: thor-soar/anchor-info-existing-object.soar, anchor-epmem-retrieve.soar, search-smem.soar

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L13-008; L13-009; L13-016; L13-022; L13-025

*Source:* JL, 4 Dec 2026 (object-world review; project doc claude/object-world-conventions-review-2026-12-04.md)

**L13-024** (Library definition, library: object-world, capacity: grounding, status: Accepted) — find-object and find-object-direct are operators in the standard form (L9-004, L13-007): ^name, ^argument1 (the desired object to ground), optionally ^argument2 (a world object) and, for find-object-direct on both objects of a relation, ^argument3 and ^argument4, with ^argument-count; find-object also has ^super-desired and ^desireds with one info desired. They carry no ^task-operator (L13-002).

*Rationale:* The same form as task operators, so the general machinery (preconditions, output of arguments, comparison of operators by name and arguments) applies to them.

*Library rules:* object-world\*propose\*find-object\*; object-world\*propose\*find-object-direct\*

*See:* related L13-007; L13-002; L9-004

*Source:* JL, 4 Dec 2026 (object-world review; project doc claude/object-world-conventions-review-2026-12-04.md)

**L13-025** (Requirement, library: object-world, capacity: grounding, status: Accepted) — What a task supplies for grounding: (1) the operators proposed in find-object's substate that look for the object (in the scene, in memory, by exploring) and write ^world.info (L13-023), with their search control; (2) the search control among find-object-direct candidates (L13-021); (3) the properties of a look-ahead placeholder that its operators test (L13-016); (4) the declarations of L13-026. The library supplies find-object and find-object-direct themselves, failed-grounding, assume-successful-grounding and the info-desired marks.

*Rationale:* Where to look is task knowledge; the bookkeeping is general.

*If violated:* find-object is selected and nothing happens in its substate (a state no-change).

*Task supplies:* yes

*English form:* To find an object of class &lt;class&gt;: &lt;where to look: the scene, memory, by exploring&gt;.

*Domain rationale:* How to find objects is task knowledge.

*See:* related L13-005; L13-016; L13-021; L13-023; L13-026

*Source:* JL, 4 Dec 2026 (object-world review; project doc claude/object-world-conventions-review-2026-12-04.md)

**L13-030** (Requirement, library: object-world, capacity: grounding, status: Accepted) — No operator waits on perception without a fallback. When an object to be grounded is not perceived, find-object's substate has search operators to propose (look at where it should be, scan, go to unsearched surfaces, open unsearched receptacles), and when they are exhausted, failed-grounding or failure ends the attempt. A state in which only wait can be selected while an object is missing is an error in the task.

*Rationale:* Perception can miss an object at any distance; without a search the agent idles forever.

*If violated:* The agent selects wait indefinitely (find-object on a potato 40 px wide from the scan point; get-object on a knife at the back of a drawer).

*Task supplies:* yes

*Library rules:* search-open-surfaces.soar, search-closed-receptacles.soar, find-object/clear-searched.soar. In the library since v2.53; search-closed-receptacles looks inside what it opens with its own rules, not THOR-Soar's \*look-inside.

*English form:* If &lt;object&gt; is not seen, look for it: &lt;where, in order&gt;.

*Domain rationale:* If you can't see it, go and look; if it isn't anywhere, give up.

*See:* related L13-019; L13-025; L20-058

*Source:* THOR-Soar docs/Soar Conventions-1-20-2024.docx section 5 (THOR-Soar PR 33, 18 Dec 2026); drafted 28 Dec 2026

**L13-031** (Requirement, library: object-world, capacity: grounding, status: Accepted) — Once the agent has looked, memory counts as perception. An object that memory places in an open, reachable container or on a reachable surface, where the agent has looked (^looked-at true on the object), is treated as present and reachable although perception does not report it. The action that uses it confirms or refutes it: if the action fails, the object is marked (in Thor-Soar, ^memory-reach-failed) and searched for again.

*Rationale:* Some objects are real but invisible to the detector (a knife at the back of a drawer under the counter lip, a knife standing upright, a cracked egg, small slices).

*If violated:* The agent walks to the object, looks, does not see it, and repeats or waits forever.

*Task supplies:* yes

*Library rules:* elaborations/reachable.soar: thor-soar\*elaborate\*state\*world\*remembered-reachable\*in-open-container, \*on-reachable-surface, \*on-looked-at-surface; thor-soar\*elaborate\*state\*world\*reachable\*memory; thor-soar\*elaborate\*reachable\*memory\*pick-up-failed. In the library since v2.53.

*Domain rationale:* If you remember where you put it and you are looking there, reach for it.

*See:* related L12-010; L13-030

*Source:* THOR-Soar docs/Soar Conventions-1-20-2024.docx section 5 (THOR-Soar PR 33, 18 Dec 2026); drafted 28 Dec 2026

**L13-032** (Requirement, library: object-world, capacity: grounding, status: Accepted) — Search marks (^searched, ^surface-searched, ^looked-inside, ^opened-by-search) are kept on the real top state's scene object, reached through ^external-top-state.scene (L6-014), not on a substate, a ^world copy of the object or an operator. One operator (clear-searched) clears them when a search must start again. A task that adds such a mark also adds it to the scene's list of internal attributes (L20-060).

*Rationale:* Substates are rebuilt during search and operator augmentations are i-supported, so marks kept there are lost.

*If violated:* The agent searches the same surfaces forever (marks lost when find-object's substate was rebuilt), or never opens the fridge.

*Task supplies:* yes

*Library rules:* thor-soar\*apply\*search-open-surfaces, thor-soar\*apply\*clear-searched, thor-soar\*apply\*clear-searched\*surface-searched. In the library since v2.53. The library has no ^looked-inside or ^opened-by-search marks: its search-closed-receptacles looks in and closes what it opens. THOR-Soar agent 2.1.8 has them (\*opened-by-search, \*look-inside).

*Domain rationale:* Remember where you have already looked.

*See:* related L6-014; L13-030; L20-060

*Source:* THOR-Soar docs/Soar Conventions-1-20-2024.docx section 5 (THOR-Soar PR 33, 18 Dec 2026); drafted 28 Dec 2026

**L13-033** (Requirement, library: object-world, thor-soar, capacity: grounding, status: Accepted) — Who starts a retrieval. When an object to be grounded is in neither the world nor the scene, an operator that the task proposes in find-object's substate (L13-008, L13-025) asks long-term memory, before any search of the environment. It does not issue the command itself. For semantic memory it puts ^smem-query &lt;q&gt; on the state, with ^cue, ^depth, ^copy-destination and ^copy-name, and soar-base's smem-query operator issues the command. An episodic retrieval is issued by the task's operator with ^query on ^epmem.command. The cue is the class of the object, or its handle when the class is not known; it never contains the values that the desired asks for, since memory is asked where the object is, not whether the goal holds. ^flags.smem-retrieve and ^flags.epmem-retrieve switch the two on. The two retrievals may be sent in parallel, in the same decision, because the limit of one retrieval at a time holds for each memory separately (L0-071). When both give an answer the episodic one is preferred, because it is a record of where the object was last seen.

*Rationale:* One place decides when memory is asked, and an object in view is never replaced by a remembered one.

*If violated:* A search of the room for an object whose place is known, or an answer from memory in place of one that perception has.

*Example:*

```
(<s> ^smem-query <q>) (<q> ^cue <c> ^depth 2 ^copy-destination <d> ^copy-name retrieved-object) (<c> ^class knife)
```

*Task supplies:* the operators in find-object's substate and the cue

*Library rules:* thor-soar/anchor-smem-object-retrieve.soar; soar-base smem-query.soar

*See:* related L13-008; L13-025; L13-028; L1-017; L0-071; L3-065

*Source:* Claude, 29 Dec 2026, from what Thor-Soar does (review of the conventions, gap G6)

**L13-034** (Requirement, library: object-world, thor-soar, capacity: grounding, status: Accepted) — How a retrieved object gets into the world. An operator's application copies what was retrieved to the top state's scene: onto the scene object with the same handle when there is one, otherwise as a new scene object. The object gets ^memory-retrieved true and ^anchored true. Attributes that depended on where the agent was when it stored them (such as reachable, in-view, visible and looked-at) are not copied. Its ^in or ^on relation is made on the scene, to the scene object of its container or surface, which is made as well when the scene does not have it. The object then enters the world by attention, as any scene object does (L12-002, L12-003). Nothing is copied from a retrieval into the world directly, and never into a look-ahead world.

*Rationale:* The scene is the record of what the agent knows about the environment; perception corrects it there when the agent looks (L12-010, L13-031).

*If violated:* The world holds an object that the scene does not have, so perception cannot correct it; or a remembered object counts as reachable where the agent stands now.

*Task supplies:* the list of attributes not to copy

*Library rules:* thor-soar/smem-copy-retrieved-object.soar, smem-copy-retrieved-in.soar, anchor-epmem-retrieve.soar

*See:* related L12-001; L12-002; L12-003; L12-010; L13-031; L20-044

*Source:* Claude, 29 Dec 2026, from what Thor-Soar does (review of the conventions, gap G6)

**L13-035** (Requirement, library: object-world, thor-soar, capacity: grounding, status: Accepted) — When a retrieval finds nothing. The operator that reads the result puts ^smem-retrieval-failed &lt;class or handle&gt; on the top state, and the same retrieval is not made again while that mark is there. The agent then goes on in this order: the source class of a transformed object (L13-028), a search of the environment, and failed-grounding (L13-019). Nothing is learned from a retrieval that found nothing (L3-108).

*Rationale:* Memory does not change by being asked again; the environment may still have the object.

*If violated:* The agent repeats a query that cannot succeed, or gives up on an object that is in the room.

*Example:*

```
(<s> ^smem-retrieval-failed knife)
```

*Library rules:* thor-soar/anchor-smem-object-retrieve.soar

*See:* related L13-019; L13-028; L13-030; L3-108; L11-008

*Source:* Claude, 29 Dec 2026, from what Thor-Soar does (review of the conventions, gap G6)

### Desireds/grounding

**L13-015** (Library definition, library: object-world, capacity: grounding, status: Accepted) — A task may name classes whose objects are grounded only in pairs, through a world relation: (&lt;top-state&gt; ^grounding-paired-class &lt;class&gt;). find-object-direct's class-only, class-plus-one and in/on-argument proposals do not ground a world-context object of such a class; the controlled-by pairing proposal and find-object still do.

*Rationale:* Some objects are only meaningful together (a stove knob and the burner it controls); grounding one by class alone picks an arbitrary partner. A task-supplied list keeps the library rules free of task class names.

*If violated:* a knob is grounded to one burner and the burner to another knob, so turning the knob does not heat the burner

*Example:*

```
(<s> ^grounding-paired-class stoveknob stoveburner)
```

*Task supplies:* no

*Library rules:* object-world\*propose\*find-object-direct\*object-handle\*class-only-one, \*class-plus-one, \*in\*argument1, \*in\*argument2; thor-soar\*elaborate\*grounding-paired-class

*English form:* Objects of class &lt;class&gt; are only used in pairs related by &lt;relation&gt; (a knob and the burner it controls).

*Domain rationale:* Grounding one of the pair alone picks an arbitrary partner, so turning the knob may heat another burner.

*See:* related L13-011; L13-012; L20-026

*Source:* JL, 1 Dec 2026 (Thor-Soar conversion, input to world, piece 4)

**L13-016** (Library definition, library: object-world, capacity: grounding, status: Accepted) — In look-ahead, assume-successful-grounding replaces the unanchored world object (in both worlds) with an anchored placeholder of the same class and handle, and adds ^info with ^unanchored-object (the placeholder) and ^anchored-object (a new anchored object whose handle is the placeholder's handle plus -fake), satisfying find-object's precondition (L13-008). Both objects carry ^fake true, ^class, ^object-handle and ^anchored true, and nothing else: the task adds the properties its operators test, in its own application rule for the same operator. A task that builds the placeholder itself for some classes lists them as (&lt;top-state&gt; ^grounding-task-placeholder-class &lt;class&gt;). The operator is proposed in look-ahead only (anchored world, ^real false, a copy), with ^action-time 2000.

*Rationale:* The assumption that a search will find the object is generic; what such an object is like (reachable, openable, its temperature) is task knowledge.

*If violated:* a look-ahead that needs the object to be found stops, or the task's operators reject the placeholder because a property they test is missing

*Example:*

```
(<placeholder> ^fake true ^class mug ^object-handle unanchored-mug-handle1 ^anchored true)
```

*Task supplies:* no

*Library rules:* object-world\*apply\*assume-successful-grounding\*placeholder; thor-soar\*apply\*assume-successful-grounding\*placeholder-properties; thor-soar\*elaborate\*grounding-task-placeholder-class

*See:* related L13-008; L13-002; L20-028; L20-047

*Source:* JL, 1 Dec 2026 (Thor-Soar conversion, input to world, piece 4)

**L13-018** (Requirement, library: object-world, capacity: grounding, status: Accepted) — Placeholder handles follow one naming scheme. In task desireds: unanchored-&lt;class&gt;-handle, with a number when the task needs several of a class. In an operator's precondition desireds: Undefined-&lt;class&gt; when one object serves every use of the operator (Undefined-knife, Undefined-microwave), and Undefined-&lt;Role&gt; joined to the desired's identifier when each use needs its own object (a surface per desired). The class goes in ^world-context (L8-010).

*Rationale:* Whether two placeholders may be grounded to the same object follows from the handle: the same handle means the same object (L8-037).

*If violated:* Two uses that need different objects share one (both put on one surface), or one tool is grounded twice.

*Example:*

```
(<surface> ^object-handle (concat |Undefined-Surface| <desired>) ^class countertop ^anchored false)
```

*Task supplies:* yes

*English form:*

```
(no English: the generator names placeholders from the role and class)
```

*Domain rationale:* Naming scheme only.

*See:* related L8-010; L8-037; L13-005

*Source:* JL, 4 Dec 2026 (Thor-Soar conventions analysis; project doc claude/thor-soar-conventions-analysis-2026-12-04.md)

**L13-026** (Requirement, library: object-world, capacity: grounding, status: Accepted) — A task's grounding declarations: ^grounding-relation &lt;r&gt; on its problem space, for every relation whose arguments are to be grounded (L7-032); ^grounding-paired-class &lt;class&gt; on the real top state, for classes grounded only in pairs through a declared relation (L13-015); ^grounding-task-placeholder-class &lt;class&gt; on the real top state, for classes whose look-ahead placeholder the task builds itself (L13-016). The library reads the two top-state declarations through ^external-top-state (L6-014).

*Rationale:* One list of what the task tells object-world.

*If violated:* Relation arguments are not grounded; paired objects are grounded singly; a placeholder is built twice.

*Example:*

```
(<ps> ^grounding-relation in on) (<top> ^grounding-paired-class stoveknob stoveburner)
```

*Task supplies:* yes

*Library rules:* object-world\*propose\*find-object-direct\*object-handle\*paired-relation, \*class-only-one, \*class-plus-one, \*in\*argument1, \*in\*argument2; object-world\*apply\*assume-successful-grounding\*placeholder

*English form:* The agent grounds the objects of relations &lt;r1&gt;, &lt;r2&gt;, ...; objects of class &lt;class&gt; only in pairs.

*Domain rationale:* Tells the library which relations and classes the task's grounding uses.

*See:* related L7-032; L13-015; L13-016; L6-013; L6-014

*Source:* JL, 4 Dec 2026 (object-world review; project doc claude/object-world-conventions-review-2026-12-04.md)

**L13-027** (Requirement, library: thor-soar, capacity: grounding, status: Accepted) — Each class made by transforming an object names its source class in ^constants: ^transformations for slicing (breadsliced bread, applesliced apple ...), ^break-transformations for breaking (eggcracked egg). The maps are kept apart because ^transformations also decides when slice-object is proposed. Rules that need the source of a transformed class read these maps (L7-031); they do not list classes.

*Rationale:* Grounding has to know which object can be turned into the one a task names; one map per kind of transformation keeps that knowledge in one place.

*If violated:* An object that exists only after a transformation is searched for as if it could already be somewhere, and the object it is made from is not considered.

*Example:*

```
(<transformations> ^breadsliced bread ^applesliced apple) (<break-transformations> ^eggcracked egg)
```

*Task supplies:* yes

*Library rules:* thor-soar\*elaborate\*state\*constants\*problem-space (thor-soar/elaborations/constants.soar)

*See:* related L7-031; L13-028; L13-029; L7-014

*Source:* JL, 6 Dec 2026 (AI2-THOR runs with the view frustum on)

**L13-028** (Library definition, library: thor-soar, capacity: grounding, status: Accepted) — Grounding an object of a transformed class (L13-027) looks first for the transformed object itself: in the world and scene, in episodic memory, in semantic memory. Only when the semantic-memory query for its class fails is semantic memory asked for an object of its source class, which can be transformed into it; that query is preferred to giving up the grounding.

*Rationale:* A transformed object may already exist (sliced bread left from earlier), and then it should be used; if it does not, the object to find is its source.

*If violated:* The query for a class that semantic memory never holds (slices) always fails, and the task gives up although the source object is remembered (make-toast-cook-egg-lightswitch-off in AI2-THOR: Bread5 never seen, slice-object stuck).

*Example:* Query SMEM for bread, the source of breadsliced

*Task supplies:* no

*Library rules:* thor-soar\*propose\*anchor-smem-source-retrieve, thor-soar\*apply\*anchor-smem-source-retrieve (thor-soar/anchor-smem-object-retrieve.soar)

*See:* related L13-027; L13-029; L13-016

*Source:* JL, 6 Dec 2026 (AI2-THOR run, make-toast-cook-egg-lightswitch-off)

**L13-029** (Library definition, library: thor-soar, capacity: grounding, status: Accepted) — When an object of a transformed class (L13-027) is to be grounded and an object of its source class is already known (anchored in the scene), the agent does not search closed receptacles or scan the room for the transformed object: grounding fails at once and the task transforms the known object. Memory is still asked (L13-028).

*Rationale:* A transformed object can be inside a closed receptacle only if earlier work left it there; checking memory is cheap, opening every receptacle is not, when the source object (and the tool) are in front of the agent.

*If violated:* The agent opens every drawer and cabinet in the room before slicing bread it has seen (toast in AI2-THOR: about 340 decisions).

*Example:*

```
(<s> ^transformed-source-known <unanchored-object>) -> search-closed-receptacles and scan-room rejected
```

*Task supplies:* no

*Library rules:* thor-soar\*elaborate\*transformed-source-known, thor-soar\*compare\*transformed-source-known\*reject-search (thor-soar/search-closed-receptacles.soar)

*See:* related L13-027; L13-028

*Source:* JL, 6 Dec 2026 (AI2-THOR run, toast)

## L14 Selection space

Holds when the selection-world selection space is in use.

### Naming and files

**L14-001** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-NAM-008) — The classic selection space (selection.soar) is not loaded with the shared library: selection-world replaces it and uses different attribute names.

*Rationale:* The libraries share rule names but differ in representation (^superoperator vs ^super-operator, ^desired vs ^desireds).

*If violated:* mixed, inconsistent selection rules

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*Source:* selection.soar, selection-world.soar; both Impasse__Operator_Tie/evaluate-operator.soar

**L14-002** (Reserved, library: selection-world, capacity: selection-world, status: Accepted, formerly W-NAM-009) — Task rules must not use the state name selection or the operator names evaluate-operator and cutoff-search.

*Rationale:* Library rules key on these names.

*If violated:* library rules fire in task states or on task operators

*Source:* selection/Operator_Tie/evaluate-operator.soar, evaluate-operator/\*.soar; selection-world/Impasse__Operator_Tie/\*.soar

### Flags and constants

**L14-003** (Requirement, library: selection-world, capacity: selection-world, status: Accepted, formerly W-FLG-003) — The task state being evaluated has ^problem-space with ^name, and the evaluation state must have a problem space with the same name: agent-world compares the evaluation state's ^problem-space.name with the evaluate-operator's ^super-problem-space.name.

*Rationale:* The look-ahead operator is installed only when the names match.

*If violated:* no look-ahead operator; evaluation substate stalls

*Example:*

```
(<s> ^problem-space <p>) (<p> ^name my-task)
```

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*Source:* selection/Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*elaborate\*evaluate-operator\*state\*look-ahead-operator\*copy/\*no-copy; selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*elaborate\*evaluate-operator\*state\*look-ahead-operator\*copy

### World/state

**L14-005** (Requirement, library: agent-world, capacity: selection-world, status: Accepted, formerly W-WLD-016) — The top state must have ^name: goal-completed's end messages (L8-031) and the task's own rules test it.

*Rationale:* The rules bind and print the name.

*If violated:* agent never halts on success

*Task supplies:* yes

*Library rules:* agent-world\*apply\*goal-completed\*write\*success, \*write\*termination, \*write\*repeat-count, \*write\*failure

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*Source:* agent-world/goal-completed.soar (until v2.49 the halt rules of selection-world/elaborations/top-state.soar)

**L14-006** (Requirement, library: selection-world, capacity: selection-world, status: Accepted, formerly W-WLD-017) — A task rule that reaches the top state through ^top-state also works in look-ahead, because the evaluation state is its own ^top-state. What is kept only on the real top state is reached through ^external-top-state (L6-014).

*Rationale:* Keeps hypothetical reasoning off the real top state.

*If violated:* look-ahead reads or writes the real top state

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L6-014

*Source:* selection-world selection-world\*elaborate\*evaluate-operator\*evaluate-operator\*internal-actions; agent-world/elaborations/_all.soar:elaborate\*substate\*top-state, agent-world\*elaborate\*substate\*external-top-state

### Relations

**L14-007** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-REL-002) — The look-ahead world copy copies the relations ^on, ^in and ^above, every relation named by ^copy-relation on the task's problem space, ^holding-object, ^future-event, and ^controlled-by (shared, not copied). A relation object is copied when its arguments are copied objects. A future event is copied as a new structure with its parts: ^type, ^argument1 to ^argument3 re-linked by handle to the copied objects, ^argument-count and ^property-change-count when present, each ^property-change (pointing to the copied object), ^primary-property-change and ^new-desired, and ^completion-time (re-based at the top-level look-ahead, L15-012). Any other world relation is absent from the look-ahead world.

*Rationale:* The copy rules are written per relation.

*If violated:* task relations missing in look-ahead

*Task supplies:* yes

*English form:* These relations change with actions and must be tracked when planning ahead: &lt;list&gt;.

*Domain rationale:* Planning ahead copies only what actions can change.

*Source:* selection-world/.../elaborations.soar:selection-world\*elaborate\*evaluate-operator\*default-state-copy-relation\*in-container\*above-location/on-location/in-location, \*controlled-by, \*holding, \*holding\*none

### Desireds

**L14-008** (Requirement, library: selection-world, capacity: selection-world, status: Accepted, formerly W-DES-018) — Whether higher or lower numeric evaluations are better is declared on the goal set: ^desireds.better higher or lower.

*Rationale:* The comparison rules read the direction from the goal.

*If violated:* numeric values produce no better/worse preferences

*Example:*

```
(<ds> ^better lower)
```

*Task supplies:* yes

*English form:* Better outcomes have &lt;higher | lower&gt; &lt;measure&gt;.

*Domain rationale:* The direction of a numeric score is part of the task.

*Source:* selection-world\*compare\*selection\*higher-evaluation-better, selection-world\*compare\*selection\*prefer-lower-evaluation (both)

**L14-009** (Choice, library: selection-world, capacity: selection-world, status: Accepted, formerly W-DES-019) — Two operators with equal numeric evaluations are made indifferent unless a desired of the goal set has ^equal not-indifferent.

*Rationale:* Allows treating ties in value as real ties.

*Source:* selection-world\*compare\*selection\*equal-evaluation-indifferent (both)

### Desireds bookkeeping

**L14-010** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-DBK-010) — Each evaluation carries the goal it is computed for: a new ^desireds &lt;nd&gt; with ^duplicate-of &lt;the task state's desireds&gt;, the same ^desired pointers and the same ^desired-count.

*Rationale:* Preferences are created only when the evaluation's goal matches the task state's goal.

*If violated:* no preferences are created

*Library rules:* selection-world\*elaborate\*selection\*evaluation\*desireds, \*desireds\*desired, \*desireds\*count

*Source:* selection-world/Impasse__Operator_Tie/elaborations.soar

**L14-011** (Library definition, library: agent-world, selection-world, capacity: selection-world, status: Accepted, formerly W-DBK-011) — In an evaluation substate, ^success, ^failure and the other outcome attributes are put on the substate's own ^desireds (the copy that has ^duplicate-of), never on the original. The return rules match that copy's ^duplicate-of against the evaluation's ^desireds.

*Rationale:* Each evaluation and substate has its own desireds copy, so achieved flags stay local to the look-ahead.

*If violated:* success is not passed back

*Library rules:* agent-world\*elaborate\*desired-count&lt;N&gt;\*achieved-&lt;N&gt;, N = 0 to 10 (^success on the state); selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-subgoal\*success

*Source:* agent-world/elaborations/achieved-desireds.soar; selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar

**L14-012** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-DBK-012) — The evaluation substate gets a new ^desireds with ^duplicate-of &lt;the evaluation's desireds&gt; and the same ^desired-count; agent-world copies each ^desired into it, each with ^duplicate-of.

*Rationale:* The look-ahead marks desireds achieved locally.

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*elaborate\*evaluate-operator\*state\*desireds, \*desired\*nln; agent-world .../selection-world\*elaborate\*evaluate-operator\*copy-desired

### Task operators

**L14-013** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-TOP-016) — The general rule makes two tied operators with the same symbolic evaluation indifferent only when both have ^task-operator true and the desireds have no ^better, and never for success, exhaustion-failure, no-evaluation, depth-exceeded, random-path-failure or depth-exhaustion. Two success evaluations (both closed, desireds without ^better, selection without ^remaining-operators) and two exhaustion-failure or no-evaluation evaluations (at quiescence) are made indifferent by their own rules. Iterative deepening adds the rules of L16-014.

*Rationale:* Keeps non-task operators out of indifference.

*If violated:* equal-valued operators stay tied (new tie impasse)

*Example:*

```
(<o> ^name move ^task-operator true)
```

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Library search control.

*See:* related L16-014

*Source:* selection-world/Impasse__Operator_Tie/elaborations.soar:selection-world\*compare\*selection\*same-symbolic-evaluations-are-indifferent

**L14-014** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-TOP-017) — The look-ahead operator is a shallow copy of the evaluated operator (L14-044): its attribute values are those of the original, so they still point into the real world. Its parameters must therefore refer to world objects in a way that survives the world copy: by ^object-handle, or by a description matched in the copied world, not by the identifier of a real-world object.

*Rationale:* The copied world has new object identifiers.

*If violated:* the look-ahead operator modifies or tests real-world objects

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*Source:* inferred from selection-world copy rules and agent-world look-ahead-operator\*copy

**L14-015** (Requirement, library: selection-world, capacity: selection-world, status: Accepted, formerly W-TOP-018) — Every tied operator has ^name: library rules that return and print evaluations test ^super-operator.name.

*Rationale:* Rules bind the operator name.

*If violated:* pass-back and cutoff rules do not fire

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/Impasse__Operator_Tie/elaborations.soar:selection-world\*elaborate\*selection\*pass-back-success; selection/... same rule (^superoperator.name)

### Search control

**L14-016** (Choice, library: selection-world, capacity: selection-world, status: Accepted, formerly W-SCT-003) — evaluate-operator operators are mutually indifferent unless the selection state has ^operator-selection not-indifferent. A task that orders the evaluations elaborates that attribute on the selection state and supplies its own preferences among the evaluate-operator operators.

*Rationale:* Lets task knowledge order which candidate is looked at first.

*If violated:* without own preferences the evaluate-operator operators tie again

*Example:*

```
(<sel> ^operator-selection not-indifferent)
```

*Library rules:* selection-world\*compare\*selection\*select\*evaluate-operator\*indifferent

*Source:* selection-world\*compare\*selection\*select\*evaluate-operator\*indifferent (both libraries)

### Substates (general)

**L14-017** (Library definition, library: soar-base, selection-world, capacity: selection-world, status: Accepted, formerly W-SUB-001) — selection-world relies on the soar-base rule that names a substate after its superoperator: the evaluation substate has ^name evaluate-operator only because of it.

*Rationale:* Proposal rules such as evaluate-operator\*propose\*copy-task-state and evaluate-operator\*elaborate\*evaluate-operator\*internal-actions test ^name evaluate-operator.

*If violated:* evaluation substate does nothing

*Library rules:* soar-base\*elaborate\*state\*name; selection-world\*elaborate\*evaluate-operator\*state\*name

*Source:* soar-base/simple.soar; selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar

### Selection space

**L14-018** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-SEL-001) — A conflict impasse is handled like a tie: its substate is named selection, so the conflicting operators are evaluated by look-ahead.

*Rationale:* Contradictory better and worse preferences are settled by look-ahead.

*Source:* agent-world/Impasse__Operator_Conflict/elaborations.soar; selection-world (selection naming rule)

**L14-019** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-SEL-002) — selection-world is loaded after agent-world and reads agent-world's structures: ^flags, the world and its objects, ^desireds, the cost model (^path-cost, ^better, ^cost-metric) and ^pre-conditions-satisfied. It holds every look-ahead rule: the copy of the evaluated operator (^look-ahead-operator, L14-044) and of each ^desired, the path cost in look-ahead, cutoff-search, constraint-failure evaluations, random continuation, and fail-subgoal in look-ahead (moved from agent-world and soar-base in v2.50, L6-019). finish-future-event, which also acts in the real state of a task with ^environment none, is agent-world's (L18-016). It does not create ^success &lt;desireds&gt;: agent-world does, in every state.

*Rationale:* selection-world leaves these steps to agent-world.

*If violated:* the look-ahead never gets an evaluated operator or a success

*Library rules:* agent-world rules listed in source

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*elaborate\*evaluate-operator\*state\*look-ahead-operator\*copy, selection-world\*elaborate\*evaluate-operator\*copy-desired; agent-world/elaborations/achieved-desireds.soar; selection-world/Impasse__Operator_Tie/elaborations.soar:selection-world\*compare\*selection\*select\*constraint-failure-becomes-reject

**L14-020** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-SEL-003) — When evaluate-operator is selected and no evaluation exists for its item, an ^evaluation object with ^super-operator &lt;item&gt; is created on the selection state, and the operator is linked to it (^evaluation &lt;e&gt;, o-supported).

*Rationale:* The evaluation holds the result for that candidate.

*If violated:* selection: duplicate evaluations for one item if evaluate-operator is reselected

*Library rules:* selection-world\*apply\*selection\*state\*evaluation

*See:* related L1-011 (overlap); L5-015 (overlap)

*Source:* selection-world\*apply\*selection\*state\*evaluation, selection-world\*apply\*selection\*evaluate-operator\*evaluation (both libraries)

**L14-021** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-SEL-004) — evaluate-operator is elaborated with ^superstate &lt;the tied state&gt; and ^super-problem-space &lt;that state's ^problem-space&gt;; the tied state therefore needs a ^problem-space.

*Rationale:* The evaluation substate finds the task state and problem space through the operator.

*If violated:* look-ahead-operator is never created

*Library rules:* selection-world\*apply\*selection\*evaluate-operator\*superstate; selection-world\*apply\*selection\*evaluate-operator\*super-problem-space

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator.soar

**L14-022** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-SEL-005) — An evaluation gets ^value true as soon as it has ^numeric-value, ^symbolic-value or ^expected-value (any value, including novalue). evaluate-operator is then no longer proposed for that item.

*Rationale:* Marks the item as evaluated.

*Library rules:* selection-world\*elaborate\*selection\*evaluation\*value

*Source:* selection-world\*elaborate\*selection\*evaluation\*value; selection-world\*propose\*selection\*evaluate-operator

**L14-023** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-SEL-006) — The selection state has ^not-all-operators-evaluated true while some proposed evaluate-operator has no evaluation with ^value true, and ^found-value true once an evaluation has a value other than novalue.

*Rationale:* Used to tell when all candidates have been evaluated with no useful value.

*Source:* selection-world\*elaborate\*selection\*state\*all-objects-evaluated, selection-world\*elaborate\*selection\*state\*found-value-true (both)

**L14-024** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-SEL-007) — Every substate below a selection state has ^selection-superstate &lt;the nearest enclosing selection state&gt;, copied down through non-selection states. A selection state that has none is a top selection and has ^top-selection true.

*Rationale:* Lets rules find the evaluation being computed at any depth, and the outermost search.

*Source:* selection-world/.../evaluate-operator/elaborations.soar:selection-world\*elaborate\*selection\*selection-substate, \*copy; Impasse__Operator_Tie/elaborations.soar:selection-world\*elaborate\*selection\*top-selection

**L14-025** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-SEL-008) — When the substate of a conflict impasse reaches a state no-change (^choices none), each conflicting item is rejected in the conflicted state.

*Rationale:* An unresolved conflict means none of those operators is acceptable.

*Source:* selection-world/Impasse__Operator_Tie/Impasse__State_No-Change/elaborations.soar:selection-world\*compare\*default\*select\*reject\*conflict

**L14-026** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-SEL-009) — The look-ahead world copy copies every attribute of every world object except ^object-handle, ^duplicate-of and ^anchored (which it sets itself) and the attributes listed as ^dont-copy-object-attribute on the state's problem space. Derived (i-supported) object attributes are not recommended (L3-031, L3-035, L3-062, L5-004). A task that uses them lists every one there, on both problem-space rules (task state and MEA substate), so that the copy derives them again and holds no stale value. A task also lists there every object attribute that no rule tests in a look-ahead state (for example an input link such as ^derived-from-input, or a size or mass used only by external actions), so the copy omits it. ^fixed is copied as a link: the copy shares the original's ^fixed structure (L7-017); it is never listed as ^dont-copy-object-attribute. An object with ^static true is not copied at all (L7-028).

*Rationale:* A computed property copied from the real world may disagree with the copied properties it is derived from. An attribute no look-ahead rule tests costs one copy per object in every look-ahead state for nothing.

*If violated:* stale computed properties in look-ahead copies give wrong evaluations; untested attributes copied: cost only

*Example:*

```
(<ps> ^dont-copy-object-attribute accessible derived-from-input mass size-x size-y size-z)
```

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L3-031; L3-035; L3-062; L5-004; L7-017

*Source:* JEL, 12 Nov 2026 (decision on LF-19); selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar: selection-world\*elaborate\*evaluate-operator\*default-state-copy-object-attributes

### Look-ahead / evaluation

**L14-027** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-LAH-001) — The symbolic evaluation values are required-success, success, partial-success, indifferent, partial-failure, failure, prohibit-failure, exhaustion-failure, no-evaluation, constraint-failure, failed-grounding, depth-exceeded, random-path-failure and depth-exhaustion. lose (the loss of a two-player game, L14-075) is also a value: it is returned like failure and becomes a reject.

*Rationale:* Only these values are translated into preferences.

*If violated:* other values are ignored

*See:* related L14-028 (overlap)

*Source:* selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-subgoal; selection\*select\* rules

**L14-028** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-LAH-002) — Evaluations become preferences in the tied state as follows. required-success: require. success and partial-success: best, when the desireds have no ^better and the selection has ^unary-success-best true (set when ^flags.optimize is false, ^flags.cost-metric is none, or ^flags.iterative-step is cost); otherwise a success wins only through pairwise cost comparisons (L16-041). indifferent: indifferent. failure and lose: reject. constraint-failure: reject. prohibit-failure: prohibit. partial-failure: worst. exhaustion-failure and no-evaluation: worst, at quiescence. failed-grounding: no preference (L14-067). depth-exceeded, depth-exhaustion and random-path-failure: no preference until the maximum depth, then worst (L16-031). Pairwise: success is better than partial-success, failure and partial-failure; partial-failure, exhaustion-failure and no-evaluation are better than failure; success and partial-success are better than exhaustion-failure and no-evaluation (L14-069).

*Rationale:* A failed operator can still be chosen if nothing else is left.

*See:* related L14-027 (overlap); L15-028

*Source:* selection-world/Impasse__Operator_Tie/elaborations.soar:selection-world\*compare\*selection\*select\*failure-evaluation-becomes-reject-preference (creates &lt;), selection-world\*compare\*selection\*select\*exhaustion-failure-evaluation-becomes-worst-preference, selection-world\*compare\*selection\*success-evaluation-better-than-failure, selection-world\*compare\*selection\*exhaustion-evaluation-better-than-failure, selection-world\*compare\*selection\*success-evaluation-equal-failure; selection-world/Impasse__Operator_Tie/elaborations.soar:selection-world\*compare\*selection\*select\*constraint-failure-becomes-reject

**L14-029** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-LAH-003) — Preferences from evaluations are created for the operators of the tied state (the selection state's superstate), and only when the evaluation's goal (^desireds.duplicate-of) is that state's ^desireds.

*Rationale:* Results are scoped to the goal they were computed for.

*Source:* all selection\*select\* and selection\*compare\* rules

**L14-030** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-LAH-004) — A nested look-ahead that reaches required-success passes back partial-success to the operator being evaluated one selection level up.

*Rationale:* Lets a deeper success support the higher-level choice; the comment calls it dangerous because it can learn a non-optimal path.

*Library rules:* selection-world\*elaborate\*selection\*pass-back-success

*Source:* selection/Impasse__Operator_Tie/evaluate-operator/Impasse__Operator_Tie/elaborations.soar:selection-world\*elaborate\*selection\*pass-back-success; selection-world same file

**L14-031** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-LAH-005) — When, at quiescence, a nested selection still has a tie and every tied operator has been evaluated (no ^not-all-operators-evaluated) without any value (no ^found-value: no numeric, symbolic or expected value other than no-value), the enclosing evaluation gets ^numeric-value no-value. Once closed, an operator with a no-value evaluation is worse than any operator whose evaluation has a numeric value other than no-value.

*Rationale:* Propagates that nothing useful was found.

*Library rules:* selection-world\*apply\*selection\*evaluate-operator\*all-operators-no-value; selection-world\*elaborate\*selection\*state\*found-value-true; selection-world\*elaborate\*selection\*state\*all-objects-evaluated; selection-world\*compare\*selection\*no-value-evaluation-always-worse

*Source:* selection\*elaborate\*evaluate-operator\*all-operators-novalue; selection\*compare\*novalue-evaluation-always-worse

**L14-032** (Requirement, library: selection-world, capacity: selection-world, status: Accepted, formerly W-LAH-006) — For a numeric evaluation the task elaborates ^numeric-value &lt;n&gt; on the evaluation state (the state with the copied ^desireds); the library copies it to the evaluation. After a random continuation or a pick among numeric-indifferent operators it is copied too, but nothing is learned from it (L3-073, L4-004).

*Rationale:* Numeric values let operators be ranked rather than accepted or rejected.

*If violated:* no numeric preferences

*Task supplies:* yes

*English form:* The score of a situation is &lt;measure&gt; (for example the number of points).

*Domain rationale:* When outcomes are compared by a number, the task says how it is computed.

*See:* related L3-073

*Source:* selection-world\*apply\*evaluate-operator\*numeric-evaluation\*from-subgoal (both)

**L14-033** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-LAH-007) — When the tied state's desireds have ^best &lt;value&gt;, the best value a numeric evaluation can have, an operator whose numeric evaluation equals &lt;value&gt; gets a best preference, whichever way ^better points.

*Rationale:* An operator evaluated at the best possible value cannot be improved on (e.g. zero remaining cost).

*Library rules:* selection-world\*compare\*selection\*best-value-evaluation-becomes-best-preference

*Source:* selection-world/Impasse__Operator_Tie/elaborations.soar:selection-world\*compare\*selection\*best-value-evaluation-becomes-best-preference (was prefer-lower-evaluation\*0)

**L14-034** (Requirement, library: selection-world, capacity: selection-world, status: Accepted, formerly W-LAH-008) — When the desireds have ^better, a success is returned only with a numeric value: the state must have both ^success &lt;ds2&gt; and ^numeric-value &lt;n&gt;. Success then creates no best preference; operators are ranked by numeric value.

*Rationale:* With a quality measure, all successes are compared by cost.

*If violated:* success not returned

*Task supplies:* yes

*English form:* The goal is to reach &lt;goal&gt; with the &lt;highest | lowest&gt; &lt;measure&gt;.

*Domain rationale:* Some tasks want the best outcome, not just any.

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:evaluate-operator\*elaborate\*symbolic-evaluation\*from-subgoal\*success\*better; Impasse__Operator_Tie/elaborations.soar:selection-world\*compare\*selection\*select\*success-evaluation-becomes-best-preference

**L14-035** (Choice, library: selection-world, capacity: selection-world, status: Accepted, formerly W-LAH-009) — ^expected-value &lt;v&gt; elaborated on the evaluation state is copied to the evaluation and becomes a numeric-indifferent preference for the tied operator, for probabilistic or RL-style selection. Expected values only steer the choice under a policy that follows them: the library's epsilon-greedy (L6-009) or Boltzmann at a low temperature; under Soar's default softmax, values as close as -1, 0 and +1 give the moves about equal probability.

*Rationale:* Expected values bias selection rather than rank strictly.

*Source:* selection-world\*apply\*evaluate-operator\*expected-evaluation\*from-subgoal, selection-world\*compare\*selection\*evaluation\*expected-values (both)

**L14-036** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-LAH-010) — selection-world creates no reward and does not use ^reward-link; its only numeric preference comes from ^expected-value. (agent-world has a reward rule for ^flags.rl true, L11-006.)

*Rationale:* No reward conventions are defined by these libraries.

*Source:* selection/\*, selection-world/\* (absence); agent-world/elaborations/reward.soar

**L14-037** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-LAH-011) — A constraint-failure impasse anywhere below the selection state (found through ^selection-superstate) counts as exhaustion-failure for the operator being evaluated.

*Rationale:* No operator can be chosen, so the path is a dead end.

*See:* related L5-018; L14-066

*Source:* Operator_Constraint-Failure/elaborations.soar:selection-world\*apply\*evaluate-operator\*evaluation\*failure\*constraint-failure (both)

**L14-038** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-LAH-012) — Two stacked state no-change impasses under the evaluation substate give exhaustion-failure for the operator being evaluated.

*Rationale:* Nothing more can be done from that state.

*Source:* State_No-Change/State_No-Change/elaborations.soar:selection-world\*apply\*evaluate-operator\*evaluation\*failure\*no-operators (both)

**L14-039** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-LAH-013) — A state no-change directly under the evaluate-operator substate, with no ^world.future-event pending, gives the evaluation ^symbolic-value failure (not exhaustion-failure).

*Rationale:* A look-ahead state with nothing to do and no pending event is a dead end; a future event means time can still pass.

*If violated:* look-ahead never terminates

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/Impasse__State_No-Change/elaborations.soar:selection-world\*apply\*state-no-change\*selected\*failure\*during\*evaluation\*reject-operator; soar-base/simple.soar:soar-base\*propose\*top-ps\*wait excludes evaluate-operator

**L14-040** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-LAH-014) — The library does not detect a state that repeats an earlier state. ^duplicate-of only maps a copied object, operator or desired to its original.

*Rationale:* Repeated-state detection is left to the task.

*If violated:* look-ahead may loop through repeated states

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Library limitation; a task that needs repeat detection supplies it (L14-068).

*Source:* selection-world/_firstload.soar (commented superstate-set rules); agent-world look-ahead elaborations (comment on duplicate-look-ahead-operator)

**L14-041** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-LAH-015) — The classic problem-space copy flags (default-state-copy and the like) are not used: every evaluate-operator substate is marked ^deep-copy-world true and fixed elaboration rules copy the world.

*Rationale:* The world has a fixed structure (objects with handles, binary relations), so one generic copy works.

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*elaborate\*evaluate-operator\*evaluate-operator\*internal-actions, selection-world\*apply\*evaluate-operator\*state\*world-copy

**L14-042** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-LAH-016) — The evaluate-operator substate is a hypothetical top state: ^top-state &lt;itself&gt;, ^real false, ^internal-actions true, ^deep-copy-world true.

*Rationale:* The look-ahead runs the task's own rules on the copied world.

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*elaborate\*evaluate-operator\*evaluate-operator\*internal-actions, selection-world\*elaborate\*evaluate-operator\*state\*name

**L14-043** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-LAH-017) — The copied world is built by elaborations (i-supported), not by an operator; look-ahead operators then change it with o-supported actions.

*Rationale:* Copy follows the original while the substate exists.

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar

**L14-044** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-LAH-018) — The evaluated operator is selected first in the evaluation substate through a require preference on the operator that is both ^look-ahead-operator and ^untried-tied-operator. selection-world makes ^look-ahead-operator a copy of the tied operator: a new object with ^copied-from &lt;the original&gt; and every attribute of the original except ^evaluation and ^super-operator, with the same values, except that its ^desireds (the operator's preconditions) is its own: a new desireds object with ^copied-from &lt;the original desireds&gt; and every attribute of the original desireds (its ^desired structures shared) except the achieved and unachieved counts, which are computed for the copy; ^next-desireds is copied the same way.

*Rationale:* The look-ahead should start with the operator being evaluated. Achievement of the copy's preconditions is decided in the look-ahead world, so it must not change the original's.

*If violated:* The o-supported achievement rules for the selected operator (agent-world\*apply\*operator\*acheived-desired\*handle, \*anchored-only, \*info) mark the real operator's preconditions achieved from a look-ahead world; the marks stay after the look-ahead, so a later look-ahead (or the real state) treats unmet preconditions as met: illegal moves in look-ahead, a Soar crash in a gen3 Tower of Hanoi agent.

*Library rules:* selection-world\*elaborate\*evaluate-operator\*state\*look-ahead-operator\*copy, \*copy\*attributes, \*copy\*desireds, \*copy\*next-desireds, \*copy\*desireds\*attributes

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/task-operator.soar:selection-world\*compare\*evaluate-operator\*look-ahead; selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*elaborate\*evaluate-operator\*state\*look-ahead-operator\*copy

**L14-070** (Choice, library: selection-world, capacity: selection-world, status: Accepted, formerly L20-025) — A task may propose the evaluated operator again in the look-ahead state (its arguments are then objects of the look-ahead world) and mark that proposal (&lt;eval-state&gt; ^duplicate-look-ahead-operator &lt;op&gt;). With the mark, selection-world neither proposes nor requires its own copy of the evaluated operator (L14-044), and applying the marked operator counts as trying the evaluated one. Without it the library's copy is used. object-world tests either one to detect that find-object itself is being evaluated (L13-020). Today only the task marks duplicates (Thor-Soar: eight rules by operator name).

*Rationale:* ID must know which proposed operator is the one being evaluated in order to force it.

*If violated:* the evaluated operator is not forced; the look-ahead may apply a different operator first

*Task supplies:* yes

*Library rules:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar (selection-world\*apply\*look-ahead\*tried-tied-operator\*duplicate), task-operator.soar; thor-soar/Impasse__Operator_Tie/evaluate-operator/elaborations.soar

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L14-044; L13-020; L9-004

*Source:* JL, 4 Dec 2026 (object-world review; project doc claude/object-world-conventions-review-2026-12-04.md)

### Evaluation values

**L14-058** (Library definition, library: agent-world, selection-world, capacity: selection-world, status: Accepted) — Evaluation value success: An evaluation is success when the look-ahead reaches a state with ^success &lt;desireds&gt; for the evaluation's desireds: agent-world sets it when every desired is achieved (agent-world/elaborations/achieved-desireds.soar), or a task rule sets it. With no cost metric only ^symbolic-value success is returned; with a cost metric the evaluation also gets ^numeric-value (the path cost, or the net value when the task supplies ^state-value). Preference: best for a lone success when the selection has ^unary-success-best true (L14-028), better than failure and partial-failure, and compared by cost against other successes (L16-041, L15-020 to L15-023). Learned into chunks, except after a random continuation or a pick among numeric-indifferent operators (L3-073). Kept across depth increments (L16-030). After a random continuation a success is returned and used for the current decision, but nothing is learned from it (L3-073, L4-004).

*Rationale:* Defines when the value is produced and what it means for selection.

*Library rules:* agent-world\*elaborate\*desired-count&lt;N&gt;\*achieved-&lt;N&gt;, N = 0 to 10; selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-subgoal\*success, \*success\*state-value, \*success\*cost-cap; selection-world\*apply\*evaluate-operator\*numeric-evaluation-return\*path-cost, \*path-cost\*cost-cap, \*net-value

*See:* related L14-013; L16-040; L16-031; L3-073

*Source:* agent-world/elaborations/achieved-desireds.soar; selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar; selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar

**L14-059** (Library definition, library: selection-world, capacity: selection-world, status: Accepted) — Evaluation value failure: An evaluation is failure when (a) a task rule marks the look-ahead state ^failure &lt;desireds&gt; (a state from which the desireds cannot be achieved, such as an illegal missionaries-and-cannibals bank, or a state that repeats one on the path, L14-068); (b) the look-ahead reaches a dead end (no operator applies: a state no-change below the task operator) and no sibling evaluation of the nearest tie is depth-limited (initialize-failure-evaluation, initialize-failure-evaluation2); (c) every operator of a nested tie failed (all-evaluations-failed); or (d) the look-ahead state has no operator to choose (a state no-change with no choices) while no future event is pending (selection-world\*apply\*state-no-change\*selected\*failure\*during\*evaluation\*reject-operator). Preference: reject; two failures are indifferent (L16-040); success and partial-failure are better. Cases (a) and (c) are learned into chunks; cases (b) and (d) are created by rules that test ^quiescence t, so no chunk is learned from them. Kept across depth increments (L16-030). After a random continuation, or for a dead end on a random path, the evaluation is random-path-failure instead (L16-047).

*Rationale:* Defines when the value is produced and what it means for selection.

*Library rules:* selection-world\*apply\*initialize-failure-evaluation, \*2; selection-world\*apply\*all-evaluations-failed; selection-world\*apply\*state-no-change\*selected\*failure\*during\*evaluation\*reject-operator; selection-world\*compare\*selection\*select\*failure-evaluation-becomes-reject-preference

*See:* related L14-013; L16-040; L16-031; L14-068

**L14-060** (Choice, library: selection-world, capacity: selection-world, status: Accepted) — Evaluation value partial-failure: Set by a task rule: ^partial-failure &lt;desireds&gt; on the evaluate-operator state, or on a state below it whose desireds are a copy of the evaluation's (selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-subgoal copies it to the evaluation). Meaning: a state that is bad but not hopeless. Preference: worst, and better than failure. Learned into chunks. Kept across depth increments (L16-030). After a random continuation it is returned as random-path-failure (L16-047).

*Rationale:* Defines when the value is produced and what it means for selection.

*Library rules:* selection-world\*compare\*selection\*select\*partial-failure-evaluation-becomes-worst-preference; \*partial-failure-evaluation-better-than-failure

*See:* related L14-013; L16-040; L16-031

**L14-061** (Choice, library: selection-world, capacity: selection-world, status: Accepted) — Evaluation value exhaustion-failure: the look-ahead below the operator ran out of things to do without reaching a verdict. The library sets it in two cases: two stacked state no-changes below the evaluate-operator state (L14-038), and a constraint-failure impasse below the selection (L14-037). A task rule may also mark a look-ahead state ^exhaustion-failure &lt;desireds&gt;; the mark is copied to the evaluation. It is not used for an operator that look-ahead cannot evaluate at all: that is no-evaluation (L14-074). Preference: worst, at quiescence; better than failure; worse than success and partial-success (L14-069); two are indifferent; at the maximum depth, worst (L16-031). Not chunked (L14-045). Kept across depth increments (L16-030). After a random continuation it is returned as random-path-failure (L16-047).

*Rationale:* Defines when the value is produced and what it means for selection.

*Library rules:* selection-world\*apply\*evaluate-operator\*evaluation\*failure\*no-operators; selection-world\*apply\*evaluate-operator\*evaluation\*failure\*constraint-failure; selection-world\*compare\*selection\*select\*exhaustion-failure-evaluation-becomes-worst-preference

*See:* related L14-013; L16-040; L16-031

**L14-062** (Choice, library: selection-world, capacity: selection-world, status: Accepted) — Evaluation value prohibit-failure: Set by a task rule: ^prohibit-failure &lt;desireds&gt; on the evaluate-operator state, or on a state below it whose desireds are a copy of the evaluation's (selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-subgoal copies it to the evaluation). Meaning: the operator must never be selected in this situation. Preference: prohibit (~). Learned into chunks. Kept across depth increments (L16-030). After a random continuation it is returned as random-path-failure (L16-047).

*Rationale:* Defines when the value is produced and what it means for selection.

*Library rules:* selection-world\*compare\*selection\*select\*prohibit-failure-evaluation-becomes-prohibit-preference

*See:* related L14-013; L16-040; L16-031

**L14-063** (Choice, library: selection-world, capacity: selection-world, status: Accepted) — Evaluation value required-success: Set by a task rule: ^required-success &lt;desireds&gt; on the evaluate-operator state, or on a state below it whose desireds are a copy of the evaluation's (selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-subgoal copies it to the evaluation). Meaning: the operator must be selected. Use it only where at most one of the tied operators can have it: two require preferences on different operators are a constraint failure. A win in a game is success, since several moves can win (L14-075). Preference: require (!). Learned into chunks. Kept across depth increments (L16-030). After a random continuation it is returned as a success is; it is not learned then (L3-073, L4-004).

*Rationale:* Defines when the value is produced and what it means for selection.

*Library rules:* selection-world\*compare\*selection\*select\*required-success-evaluation-becomes-required-preference

*See:* related L14-013; L16-040; L16-031; L3-073; L14-075

**L14-064** (Choice, library: selection-world, capacity: selection-world, status: Accepted) — Evaluation value partial-success: Set by a task rule: ^partial-success &lt;desireds&gt; on the evaluate-operator state, or on a state below it whose desireds are a copy of the evaluation's (selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-subgoal copies it to the evaluation). Meaning: progress toward the desireds without achieving them. Preference: best, as for success (L14-028); better than failure, partial-failure, exhaustion-failure and no-evaluation; under first-success, worse than success. Iterative deepening treats it as provisional (L16-040). Learned into chunks. Recomputed after a depth increment (L16-030). After a random continuation it is returned as a success is; it is not learned then (L3-073, L4-004).

*Rationale:* Defines when the value is produced and what it means for selection.

*Library rules:* selection-world\*compare\*selection\*success-evaluation-better-than-failure; first-success: \*success-evaluation-better-than-partial-success

*See:* related L14-013; L16-040; L16-031; L3-073

**L14-065** (Choice, library: selection-world, capacity: selection-world, status: Accepted) — Evaluation value indifferent: Set by a task rule: ^indifferent &lt;desireds&gt; on the evaluate-operator state, or on a state below it whose desireds are a copy of the evaluation's (selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-subgoal copies it to the evaluation). Meaning: the task states that this operator is as good as any other. Preference: indifferent (=). Learned into chunks. Kept across depth increments (L16-030). After a random continuation it is returned as a success is; it is not learned then (L3-073, L4-004).

*Rationale:* Defines when the value is produced and what it means for selection.

*Library rules:* selection-world\*compare\*selection\*select\*indifferent-evaluation-becomes-indifferent-preference

*See:* related L14-013; L16-040; L16-031; L3-073

**L14-066** (Library definition, library: selection-world, capacity: selection-world, status: Accepted) — Evaluation value constraint-failure: An evaluation is constraint-failure when a rule marks the look-ahead state ^constraint-failure &lt;desireds&gt; and gives it a ^failure-string (L15-019), which the evaluation gets too. An operator constraint-failure impasse alone (conflicting require or prohibit preferences) is not enough: it gives exhaustion-failure (L14-037). Preference: reject (selection-world\*compare\*selection\*select\*constraint-failure-becomes-reject, L15-018); two constraint-failures are indifferent (L16-040). Learned into chunks. Kept across depth increments (L16-030). After a random continuation it is returned as random-path-failure (L16-047).

*Rationale:* Defines when the value is produced and what it means for selection.

*Library rules:* selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-subgoal\*constraint-failure

*See:* related L14-013; L16-040; L16-031; L5-018; L14-037; L15-019

**L14-067** (Library definition, library: object-world, capacity: selection-world, status: Accepted) — Evaluation value failed-grounding: An evaluation is failed-grounding (object-world) when the look-ahead needs an object of a class that cannot be anchored to any object in the scene (for example a knife in a drawer not yet explored); the need to find it is pushed up to the real state, which can lead to exploration. Set by object-world\*apply\*failed-grounding\*selection with ^failed-grounding-info &lt;info&gt;. Preference: none. Instead the selection adds a desired carrying &lt;info&gt; to the tied state's desireds and marks it ^preferred-desired (object-world\*elaborate\*selection\*failed-grounding\*preferred-desired), so the state above works on grounding the object. The added desired is not in ^desired-count (overrides L8-003): it is an addition to the desireds of the task, and which evaluations add one can change. ^uncounted-desired on the desireds names it, and it is never marked ^achieved, so finding the object does not count as achieving a desired of the task. Learned into chunks. Recomputed after a depth increment (L16-030). It is set directly on the evaluation, so it is not changed after a random continuation.

*Rationale:* Defines when the value is produced and what it means for selection.

*Library rules:* object-world\*propose\*failed-grounding; object-world\*apply\*failed-grounding\*selection; object-world\*elaborate\*selection\*failed-grounding\*preferred-desired; object-world\*elaborate\*state\*achieved-desired\*info

*See:* related L14-013; L16-040; L16-031; L8-003; L8-014

**L14-069** (Library definition, library: selection-world, capacity: selection-world, status: Accepted) — A success or partial-success evaluation is better than an exhaustion-failure or no-evaluation evaluation of another operator of the same tie (selection-world\*compare\*selection\*success-evaluation-better-than-exhaustion-failure). The rule tests ^quiescence t, as the exhaustion-failure worst rule does, so no chunk is built over it.

*Rationale:* An exhaustion-failure becomes a worst preference; when the operator with the success also has a worst preference, nothing else ranks the two.

*If violated:* The tie stays; the nested selection reaches a state no-change that no failure-evaluation rule closes and the look-ahead waits until the decision limit (Thor-Soar, make-toast-on-plate-plate-on-countertop, 4 Dec 2026).

*Library rules:* selection-world\*compare\*selection\*success-evaluation-better-than-exhaustion-failure

*See:* related L14-013; L14-027; L14-028

*Source:* JL, 4 Dec 2026 (Thor-Soar conventions analysis; project doc claude/thor-soar-conventions-analysis-2026-12-04.md)

**L14-074** (Library definition, library: selection-world, object-world, capacity: selection-world, status: Accepted) — Evaluation value no-evaluation: look-ahead cannot evaluate the operator, so there is no verdict on it. A rule marks the evaluate-operator state, or a state below it whose desireds are a copy of the evaluation's, ^no-evaluation &lt;desireds&gt;; the mark is copied to the evaluation. object-world sets it when find-object itself is the operator being evaluated (L13-020); a task may set it for an operator of its own that look-ahead cannot simulate. Preference: the same as exhaustion-failure (L14-061): worst, at quiescence; better than failure; worse than success and partial-success; two are indifferent. Not chunked. It is kept across depth increments (a deeper search does not change it). After a random continuation it is returned as random-path-failure, like the failures (L4-004, L16-047).

*Rationale:* An operator that was never evaluated is not one whose alternatives ran out; a separate name says why the operator is a last resort. Before 4 Dec 2026 exhaustion-failure was used for this only because it gives a worst preference without a chunk.

*Example:*

```
(<superstate> ^no-evaluation <desireds>) in object-world*apply*assume-successful-grounding*failue-if-would-assume-ground
```

*Task supplies:* Optional: ^no-evaluation &lt;desireds&gt; on a look-ahead state

*Library rules:* selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-subgoal\*failure; selection-world\*compare\*selection\*select\*exhaustion-failure-evaluation-becomes-worst-preference; object-world\*apply\*assume-successful-grounding\*failue-if-would-assume-ground

*English form:*

```
(search control) <Action> cannot be simulated ahead of time.
```

*Domain rationale:* Some actions cannot be tried in imagination; the agent must not judge them by look-ahead.

*See:* related L14-061, L13-020, L14-069

*Source:* JL, 4 Dec 2026 (selection-world review)

**L14-075** (Library definition, library: selection-world, capacity: selection-world, status: Accepted) — Evaluation value lose: the loss of a two-player game. A game rule marks the evaluate-operator state, or a state below it whose desireds are a copy of the evaluation's, ^lose &lt;desireds&gt;; the mark is copied to the evaluation. Preference: reject, as for failure (L14-028). It is kept across depth increments. After a random continuation it is returned as random-path-failure (L16-047). There is no matching win value: a win is success, since several moves can win and two required-success are a constraint failure (L14-063). Learned into chunks.

*Rationale:* A loss is a property of the game position, distinct from a state from which the goal cannot be reached; the name keeps game rules readable (JL).

*Task supplies:* Optional (two-player games): ^lose &lt;desireds&gt; on a look-ahead state

*Library rules:* selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-subgoal\*failure; selection-world\*compare\*selection\*select\*failure-evaluation-becomes-reject-preference

*English form:* The game is lost when &lt;condition&gt;.

*Domain rationale:* Two-player games have a losing condition for the agent.

*See:* related L14-027, L14-028, L5-008; L14-063

*Source:* JL, 4 Dec 2026 (selection-world review)

**L14-076** (Requirement, library: selection-world, capacity: selection-world, status: Accepted) — Standing desireds are evaluated with numbers. A task with standing desireds (L8-038) that uses look-ahead defines the value of an outcome, stated in its English as a scoring rule. The value is elaborated as ^numeric-value on the evaluation state (L14-032) once the step's outcome is known (in a multi-agent task, after the other agents' actions, L22-004), computed from the world copy (L7-045), with ^better higher or lower on the desireds (L14-008). There is no library default value. Look-ahead does not return success for standing desireds, even when all are achieved in the look-ahead state.

*Rationale:* Standing desireds never succeed or fail, so look-ahead has nothing else to compare.

*If violated:* Every candidate is evaluated alike, or by depth only; look-ahead chooses at random.

*Example:* TankSoar look-ahead-bot: 10 per hit made, -10 per hit taken, +3/-3 for lines of fire, -2 per collision; ^better higher

*Task supplies:* yes

*Library rules:* selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-subgoal\*success, \*success\*state-value, \*success\*cost-cap; selection-world\*apply\*evaluate-operator\*numeric-evaluation-return\*path-cost, \*path-cost\*cost-cap, \*net-value (each tests ^standing false)

*English form:* It scores a situation as &lt;scoring rule&gt;; higher is better.

*Domain rationale:* When goals are kept rather than reached, the task says how situations are compared.

*See:* related L8-038; L14-008; L14-032; L22-004

*Source:* JL, 9 Dec 2026 (TankSoar look-ahead-bot; SoarGroup/tank-soar docs/opponent-model-conventions-proposal.md)

### Look-ahead settings

**L14-048** (Choice, library: selection-world, capacity: selection-world, status: Accepted) — Choosing look-ahead settings: change no look-ahead flag unless a reason in L14-049 to L14-055 applies. With none set, look-ahead is iterative deepening on task-operator steps, starting at the number of unachieved desireds (at least 2) and stopping at 12, with no cost, and returns a plan with the fewest steps.

*Rationale:* Defaults give the shortest plan at the least search; every flag below adds cost and should be justified by the task.

*Task supplies:* Flag overrides (^flag-override) when a reason applies

*English form:*

```
(no English: a search setting the generator chooses from the task; see L14-048)
```

*Domain rationale:* Search settings follow from the task, not from the domain.

*See:* related L16-033; L14-049 to L14-056; L15-026

*Source:* selection-world/_flags.soar; selection-world/_flags.soar; agent-world/_flags.soar

**L14-049** (Choice, library: selection-world, capacity: selection-world, status: Accepted) — Set ^cost-metric unit (through ^flag-override) only when operators have different ^step-cost values or the task asks for the cheapest plan; set time when operators have durations (^action-time) and the goal is to finish earliest. Leave none when all operators cost the same. A limit stated in the task ("within 17 minutes", "at most 9 moves") is not a request for the cheapest plan: write it as a losing condition and leave the cost flags at their defaults.

*Rationale:* With uniform costs the shortest plan is the cheapest; in v2.34, unit with uniform costs changed no plan and only added decisions.

*Task supplies:* Flag overrides (^flag-override) when a reason applies

*English form:*

```
(cost) Each action costs <cost> / takes <time>; the goal is the cheapest / earliest plan. A stated limit ("within 17 minutes") is a losing condition, not a cost.
```

*Domain rationale:* Whether plans are compared by cost or time is part of the task statement.

*See:* related L15-020; L15-022; L16-034

*Source:* selection-world/_flags.soar; selection-world/_flags.soar; agent-world/_flags.soar

**L14-050** (Choice, library: selection-world, capacity: selection-world, status: Accepted) — Set ^optimize true only with a cost metric, when the task needs the cheapest plan and the cheapest plan may be longer than the shortest (operator costs differ). Costs must be positive (^min-step-cost) and any ^estimated-remaining-cost must never overestimate the remaining cost. Otherwise leave it false. ^cost-quantum q (no default) makes each new cost cap the old cap plus q, instead of the smallest cut-off bound above it (IDA\*).

*Rationale:* optimize false returns the cheapest path at the first successful depth, which is already optimal when costs are uniform; v2.34 found no better plans with optimize true on tasks without costs.

*Task supplies:* Flag overrides (^flag-override) when a reason applies

*English form:* The goal is the cheapest plan, even if longer than the shortest.

*Domain rationale:* Asking for the cheapest plan changes how the search ends.

*See:* related L15-013; L15-023; L16-050

*Source:* selection-world/_flags.soar; selection-world/_flags.soar; agent-world/_flags.soar

**L14-051** (Choice, library: selection-world, capacity: selection-world, status: Accepted) — Keep ^iterative-step operator (the default), for means-ends tasks (^flags.mea-operator-selection true) as well as forward search. Use tie-impasse only for an agent whose look-ahead passes through long chains of forced steps (one candidate operator) between choices, and only after running both settings. Use cost only when the task asks for the cheapest plan (L14-049) and step costs vary widely: it deepens by a cost cap and sets cost-metric unit when no metric is given. Do not use it for a limit the task states ("within 17 minutes"): the losing condition that expresses the limit already cuts off every plan over it, and each cost cap repeats the whole search.

*Rationale:* Counting only ties keeps the depth bound small, but a branch can then run a long string of forced steps before it reaches the bound, which usually costs more than the shallower iterations save. In runs on 22 Nov 2026 (24 agents, seeds 1-3, cap 20,000, library v2.45) tie-impasse helped one agent (kenken-4-5, written for it: 148/149/139 decisions, against fail/fail/341 with operator) and made five worse: two means-ends agents (gen3 conventions and examples-SC-1 Towers of Hanoi, from about 350 and 1,400 decisions to failure on 3 and 2 of 3 seeds) and three forward-search agents (mac-look-ahead, water-jug-look-ahead, water-jug-look-ahead-failure-states); the other 17 were unchanged. The chunking results of 15 Nov 2026 (library v2.30: optimal solutions on water jug, Hanoi and blocks world) were measured under tie-impasse. Cost-cap deepening raises the cap to the next path cost found, so with costs 1, 2, 5 and 10 it searched again at caps 1, 2, 4, 5, 10, 11 and 12 and had not reached 17 after 20,000 decisions (WorldSpec bridge-and-torch, 28 Nov 2026, library v2.49 candidate); with the default and the over-17-minutes losing state it solves seeds 1-3 in 8,669-14,658 decisions with the 17-minute plan.

*If violated:* Tie-impasse where most steps are choices or the forced chains are short: deeper branches per iteration and failures at the decision cap (gen3 Towers of Hanoi, water-jug-look-ahead). Cost for a stated limit: every cost cap below the limit is searched in full before any plan is returned (bridge-and-torch: no move in 20,000 decisions).

*Task supplies:* Flag overrides (^flag-override) when a reason applies

*English form:*

```
(no English: a search setting the generator chooses from the task; see L14-048)
```

*Domain rationale:* Search settings follow from the task, not from the domain.

*See:* related L16-003; L16-038; L15-025; to-do: conventions for choosing MEA or forward search; to-do: family conversion sets ^mea-operator-selection on every agent; L16-050

*Source:* selection-world/_flags.soar; selection-world/_flags.soar; agent-world/_flags.soar

**L14-052** (Choice, library: selection-world, capacity: selection-world, status: Accepted) — Set ^init-evaluation-depth one when a single operator can achieve several desireds at once; otherwise keep the default, unachieved-desireds.

*Rationale:* Starting at the number of unachieved desireds skips depths at which no plan can succeed, but assumes each operator achieves at most one desired; when one operator can achieve several, a shorter plan may lie below the starting depth.

*Task supplies:* Flag overrides (^flag-override) when a reason applies

*English form:*

```
(search control) One action can achieve several goals at once.
```

*Domain rationale:* Tells the search to start shallow.

*See:* related L16-004; L16-007

*Source:* selection-world/_flags.soar; selection-world/_flags.soar; agent-world/_flags.soar

**L14-053** (Choice, library: selection-world, capacity: selection-world, status: Accepted) — Set ^max-evaluation-depth above the longest plan the task can need (in the units of ^iterative-step).

*Rationale:* At the default 12, a task whose plans are longer stops deepening and breaks the tie by achieved-max-depth before finding a plan.

*Task supplies:* Flag overrides (^flag-override) when a reason applies

*English form:* The longest plan the task can need is &lt;N&gt; steps.

*Domain rationale:* Bounds how far the search goes.

*See:* related L16-031; L16-051

*Source:* selection-world/_flags.soar; selection-world/_flags.soar; agent-world/_flags.soar

**L14-054** (Choice, library: selection-world, capacity: selection-world, status: Accepted) — Set ^heuristic-weight above 1 only when the task supplies ^estimated-remaining-cost and speed matters more than optimality; the plan then costs at most heuristic-weight times the optimum (with an estimate that never overestimates).

*Rationale:* Trades plan quality for search, with a stated bound.

*Task supplies:* Flag overrides (^flag-override) when a reason applies

*English form:*

```
(search control) An estimate of the remaining cost: <formula>; speed matters more than the best plan.
```

*Domain rationale:* A heuristic estimate trades plan quality for speed.

*See:* related L14-049; L14-050

*Source:* selection-world/_flags.soar; selection-world/_flags.soar; agent-world/_flags.soar

**L14-055** (Choice, library: selection-world, capacity: selection-world, status: Accepted) — Keep ^failure-grounding counter (the default). Use explicit only when counter grounding is known to fail for the task; never use none.

*Rationale:* explicit costs one decision per world WME; none lets look-ahead failures outlive their state (the Towers of Hanoi stale worst preference).

*Task supplies:* Flag overrides (^flag-override) when a reason applies

*English form:*

```
(no English: a search setting the generator chooses from the task; see L14-048)
```

*Domain rationale:* Search settings follow from the task, not from the domain.

*See:* related L16-048

*Source:* selection-world/_flags.soar; selection-world/_flags.soar; agent-world/_flags.soar

**L14-056** (Choice, library: selection-world, capacity: selection-world, status: Planned) — Guidance for ^termination progress (with ^progress-threshold) and ^aspiration (with ^aspiration-step) awaits measurements on the families; until then a task should not set them. ^progress-score task makes the task supply the score (^progress-score on the task state and on the evaluate-operator state); without it the library uses minus the number of unachieved desireds.

*Rationale:* No evidence yet on when they help.

*Task supplies:* Flag overrides (^flag-override) when a reason applies

*English form:*

```
(no English: a search setting the generator chooses from the task; see L14-048)
```

*Domain rationale:* Search settings follow from the task, not from the domain.

*Source:* selection-world/_flags.soar; selection-world/_flags.soar; agent-world/_flags.soar

**L14-057** (Choice, library: selection-world, capacity: selection-world, status: Accepted) — Leave ^cost-weight at 1 unless the task has both a state value (^state-value) and path costs; then set it to how many units of cost one unit of value is worth (net value = state value - cost-weight x path cost).

*Rationale:* The weight only matters when value and cost are traded against each other.

*If violated:* Plans that favor value or cost more than the task intends.

*Task supplies:* ^flag-override.cost-weight

*English form:* Value of a situation: &lt;measure&gt;; one unit of value is worth &lt;k&gt; units of cost.

*Domain rationale:* Trading value against cost is part of the task statement.

*See:* related L14-049; L15-020; to-do: benefits design (^better higher)

**L14-071** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly L20-035; W-TIM-014) — The world copy copies every ^future-event as a new structure with its parts: ^type, ^argument1 to ^argument3 re-linked to the copied objects, the counts, the property changes, ^primary-property-change, ^new-desired, and ^completion-time (re-based at the top-level look-ahead). See L14-007, L15-012, L18-005.

*Rationale:* Pending events must finish in look-ahead so desireds are marked achieved at the right time.

*If violated:* events missing in look-ahead

*Source:* selection-world/.../elaborations.soar:selection-world\*elaborate\*evaluate-operator\*default-state-copy-relation\*future-event, \*property-change, \*primary-property-change, \*new-desired

**L14-072** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly L20-036; W-TIM-015) — The copied world gets ^anchored-world from the old world (false if absent).

*Rationale:* Look-ahead time starts from a fixed reference.

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*elaborate\*evaluate-operator\*time\*anchored-world, \*anchored-world\*false, \*initialize-room\*false; selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*elaborate\*evaluate-operator\*time\*copy\*lock-in, \*time\*copy

**L14-073** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly L20-018; W-SCT-012) — An evaluation with ^failure-cutoff true and no numeric value gives its operator a worst preference.

*Rationale:* Prunes branches that are already worse than the best found.

*See:* related L16-030 (overlap)

*Source:* selection-world/Impasse__Operator_Tie/elaborations.soar:selection-world\*compare\*selection\*worse\*failure-cutoff-numeric-value2; selection-world/Impasse__Operator_Tie/evaluate-operator/cutoff-search.soar

### Learning: chunking

**L14-045** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-CHK-007) — exhaustion-failure is created only at quiescence (its rules test ^quiescence t), and so are its preferences and those of no-evaluation (L14-074); no chunk is learned from either.

*Rationale:* Exhaustion depends on the absence of knowledge, which chunking must not capture.

*If violated:* overgeneral chunks

*See:* related L5-024 (general form)

*Source:* _firstload.soar 'Change made for Soar 9.0' (both); selection\*select\*exhaustion-failure-evaluation-becomes-\*

**L14-046** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-CHK-008) — Selection states (^name selection) and evaluate-operator substates call force-learn, so selection and evaluation results are chunked also when learning is restricted to flagged states (chunk only).

*Rationale:* Look-ahead results, and the preferences a selection state creates from them, should be learned.

*Library rules:* selection-world\*elaborate\*selection\*force-learn; selection-world\*elaborate\*evaluate-operator\*evaluate-operator\*internal-actions

*Source:* selection-world/Impasse__Operator_Tie/elaborations.soar:selection-world\*elaborate\*selection\*force-learn (v2.45; was thor-soar Impasse__Operator_Tie\*elaborate\*state\*force-learn); selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*elaborate\*evaluate-operator\*evaluate-operator\*internal-actions

**L14-047** (Library definition, library: selection-world, capacity: selection-world, status: Accepted, formerly W-CHK-009) — selection-world sets multi-attributes evaluation 5 (a matching hint for the multi-valued ^evaluation attribute).

*Rationale:* Improves rete ordering.

*Source:* selection-world/_firstload.soar

**L14-068** (Requirement, library: selection-world, capacity: selection-world, status: Accepted) — A task rule that detects a repeated state compares the look-ahead world with ^ancestor-world and does not test ^quiescence t. The task supplies ^ancestor-world (the library has no rule for it): one rule gives each evaluate-operator state the world of the state the tie arose in, and a second passes the ancestor worlds of the evaluate-operator state above down to it, so a chunk built over the comparison keeps the test on the ancestor world (agentgen familygen and spec_backend/rosiegen write both rules). The comparison leaves out the memory object of L3-021 (the record of the previous operator), so the same position reached by different last moves is recognized as a repeat. The comparison is positive: each object's position, and each property the task names, in the look-ahead world is matched to the same value in the ancestor world, one condition per object and property (generated from the object list). It is never a negated conjunction ('no relation here is missing from the ancestor'), which chunking drops (L0-091), nor one combined signature value (concat), which lags the world by one elaboration wave. A repeated situation ends the evaluation as a failure (^failure on the evaluate-operator state, which becomes a reject preference and is learned), not as depth-exceeded, which is never learned. The water-jug family agents return partial-failure, which becomes a worst preference.

*Rationale:*

```
Testing ^quiescence t would block every chunk whose backtrace reaches the duplicate test (with add-osk on, also chunks whose selection depended on a rejected duplicate). In mac-look-ahead this made the first episode about ten times slower (726 to 7,000-9,900 decisions) and slowed transfer, with no over-general chunk to prevent. gen3 Tower of Hanoi (3 disks), 23 Nov 2026: the negated-conjunction comparison reached the cap under chunk only; with one positive condition per disk it solves in 213-224 decisions (333-374 without chunking), 105-119 in episode 2.
29 Nov 2026, per-object comparison with failure against the concat signature with depth-exceeded (seeds 1-3): bridge-and-torch with learning solved 0/3 before and 3/3 after (2,589-2,794 decisions); blocks-world, eight-puzzle and water-jug within noise; towers-of-hanoi took 1.6-2.2 times as many decisions, because L4-004's random continuation can no longer pick the rejected repeated move, which had ended the path at once (85 of 200 continuations before the first move, seed 3).
```

*If violated:* chunks that keep the ancestor test are lost; look-ahead repeats search

*Example:*

```
(<s> ^ancestor-world <aw>) (<aw> ^objects.object <al>) (<al> ^object-handle $ left ^missionaries <lm> ...)
```

*Task supplies:* yes

*Library rules:* None

*English form:*

```
(search control) Do not return to a situation already reached on the way.
```

*Domain rationale:* Avoiding repeated situations keeps the search from going in circles (river crossings).

*See:* related L14-040; L14-045; L3-100; L5-008; L4-004

*Source:* JEL, 21 Nov 2026 (to-do row 6); agentgen Family/Task.lean ancestorProds; mac-look-ahead and water-jug look-ahead variants; spec_backend.repeat_rules and WorldSpec/Compile.lean repeatRules (29 Nov 2026)

## L15 Substates, search and look-ahead

Substates and search control in general, and look-ahead with its cost when in use.

### Search control

**L15-001** (Library definition, library: all programs, status: Accepted, formerly W-SCT-004) — When an operator with ^task-operator false and one with ^task-operator true are both proposed, the library makes the first better than the second. Among task operators, the library also prefers those marked ^monotonic true over the others (L15-027).

*Rationale:* Internal bookkeeping (grounding, init, desireds management) runs before world actions.

*Library rules:* agent-world\*compare\*task-operator-non-task-operator

*See:* related L9-023 (overlap); L15-027

*Source:* agent-world/elaborations/search-control.soar:agent-world\*compare\*task-operator-non-task-operator

**L15-002** (Choice, library: all programs, status: Accepted, formerly W-SCT-005) — Preferences among desireds are stated on the desireds structure: ^preferred-desired &lt;d&gt; gives best to operators with ^super-desired &lt;d&gt;; ^avoid-desired &lt;d&gt; gives worst; ^preferred-indifferent &lt;d&gt; gives indifferent; ^super-preferred-desired &lt;d1&gt; with ^preferred-desired &lt;d2&gt; makes the operator for &lt;d1&gt; better than the one for &lt;d2&gt;. ^preferred-desired alone is for a desired that only one operator at a time can serve: it gives every operator that serves &lt;d&gt; a best preference, so with several they still tie, and a best preference hides what look-ahead finds (L15-028). When several operators can serve &lt;d&gt; and any of them will do, the task adds ^preferred-indifferent &lt;d&gt;; when the choice matters, it orders them with better/worse preferences. They apply when the structures are present and ^flags.desired-preferences is true (default true; false ignores them, so look-ahead decides).

*Rationale:* Declarative ordering of which desired to pursue.

*Task supplies:* yes

*Library rules:* agent-world\*compare\*preferred-desired\*search-control; \*avoid-desired\*; \*preferred-indifferent\*; \*superpreferred-desired\*; object-world\*compare\*avoid-desired\*search-control\*failed-grounding; default agent-world\*elaborate\*flags\*default\*desired-preferences

*English form:* Work on &lt;precondition&gt; first. / Leave &lt;precondition&gt; for last. / Any of &lt;preconditions&gt; may come first.

*Domain rationale:* Some preconditions are best achieved early (opening a container before carrying things to it) and some late (moving next to it).

*See:* related L5-023; L15-028

*Source:* Thor-Soar Agent Documentation (thor.txt) "Desireds" ^avoid-desired etc.; agent-world/elaborations/search-control.soar

**L15-003** (Library definition, library: all programs, status: Accepted, formerly W-SCT-006) — ^required-desired &lt;d&gt; on a desireds structure makes every operator that serves an unachieved required desired better than every task operator that does not. No flag is needed.

*Rationale:* Force pursuit of required desireds first.

*Library rules:* same

*Source:* agent-world/elaborations/search-control.soar:agent-world\*compare\*required-desired\*ordering\*relations\*better

**L15-004** (Library definition, library: all programs, status: Accepted, formerly W-SCT-007) — Each entry of ^constants.desired-orderings.desired-ordering (^relation &lt;attr&gt; or ^object-property &lt;attr&gt;, with ^value &lt;n&gt;) gives each matching desired ^selection-value &lt;n&gt;. Between two task operators, the one whose ^super-desired has the higher value is worse; equal values (without a disjunction) are indifferent. The ordering applies when the constants are present and ^flags.gps-desired-ordering is true (default true; false: no ordering, so look-ahead decides).

*Rationale:* Table-of-connections ordering of differences.

*Task supplies:* yes

*Library rules:* agent-world\*apply\*desired-selection-value\*relation/object-property; agent-world\*compare\*gps-desired-ordering\*ordering\*relations\*same/better; default agent-world\*elaborate\*flags\*default\*gps-desired-ordering

*English form:* Achieve goals of kind &lt;relation or property&gt; before goals of kind &lt;relation or property&gt;.

*Domain rationale:* A fixed order between kinds of goal avoids undoing earlier work (GPS's table of connections).

*Source:* Thor-Soar Agent Documentation (thor.txt) "Constants" desired-ordering; agent-world/elaborations/search-control.soar (selection-value and gps rules)

**L15-024** (Choice, library: all programs, status: Accepted) — When the task description gives knowledge of the order in which desireds should be achieved, the task supplies it (the order comes from the task statement or from its search-control section, kind desired-order; the generator does not invent it): a fixed order by relation or property as ^constants.desired-orderings (L15-004; GPS's table of connections), and situation-dependent preferences as ^preferred-desired, ^avoid-desired, ^preferred-indifferent or ^super-preferred-desired on the desireds structure (L15-002, which says when ^preferred-desired needs ^preferred-indifferent with it). Without such knowledge the task supplies none and look-ahead decides. The flags gps-desired-ordering and desired-preferences (default true) turn the use of each kind off, to compare with look-ahead. The desired preferences act on operators with ^super-desired, so they take effect only with means-ends selection (L15-025, L9-003).

*Rationale:* Ordering knowledge removes search; the library uses it whenever it is present. Typical cases: some desireds must hold before others can be achieved, or achieving one undoes another (blocks world bottom-up, Towers of Hanoi largest disk first).

*If violated:* More look-ahead than needed, or plans that undo achieved desireds.

*Task supplies:* desired-orderings constants and/or desired preferences, when known

*English form:*

```
(search control) Order of goals: <order>; prefer / avoid working on <goal> when <situation>.
```

*Domain rationale:* Knowledge of the order in which goals should be achieved, when the task statement gives it.

*See:* related L15-002; L15-004; L9-003 (needs ^super-desired, so in practice MEA proposals)

**L15-025** (Choice, library: all programs, status: Accepted) — Set ^mea-operator-selection true (through ^flag-override) when the task's operators can be indexed by the desireds they achieve: each operator's effects name the relation or property a desired asks for, so only operators relevant to an unachieved desired are proposed (L9-009) and unmet preconditions become subgoals (L3-041). Leave it false (forward search) when effects cannot be tied to desireds (every move changes many features, as in the eight puzzle), or when desireds interact (achieving one undoes another) and no order for them is known. When desireds interact but an order is known (L15-024, e.g. blocks world bottom-up, Towers of Hanoi largest disk first), set it true and supply the order: the order removes the interaction, and look-ahead remains only for the ties the order leaves. The depth step stays at its default (L14-051). The library neither reads the flag nor gives it a default, so an agent whose rules test it sets it to true or false itself (L6-020).

*Rationale:* Means-ends proposals cut the operators considered to those that reduce a difference; forward search is needed when differences do not identify operators.

*If violated:* Too many proposals and deep look-ahead (MEA off when it fits), or no relevant operator proposed (MEA on when effects do not match desireds).; or forward search where a known order would remove the interaction (gen3 blocks world: 196 decisions instead of 5)

*Task supplies:* ^flag-override.mea-operator-selection

*English form:* Each action is chosen for the goal it achieves: &lt;yes | no (for example the eight puzzle: every move changes many tiles)&gt;.

*Domain rationale:* Means-ends selection works when effects can be tied to goals.

*See:* related L3-041; L9-003; L9-009; L14-051; L16-038; to-do: conventions for choosing MEA or forward search

**L15-026** (Choice, library: all programs, status: Suspended) — When the task's search control gives a measure of progress for one step, its default use is to order which tied operators the selection space evaluates first. The task marks a proposed operator ^evaluate-first true (promising) or ^evaluate-last true (unpromising); the library turns the marks into best and worst preferences among the evaluate-operator choices. This changes only how soon a solution is found, so it applies whether or not the task asks for the shortest or cheapest solution. Using the measure to choose the real operator, or as a ^numeric-value that ends a look-ahead, is allowed only when the task does not ask for the shortest or cheapest solution. The measure comes from the task's search-control section, not from the generator.

*Rationale:* Iterative deepening completes every tied operator at one depth before going deeper, so evaluation order changes when a solution is found, not how long it is. Evaluating promising operators first finds it sooner. Choosing the real operator by the measure, or ending look-ahead with it, can give a longer plan.

*If violated:* Search in arbitrary order (eight-puzzle 1,100 decisions instead of 470; missionaries-cannibals 5,532 instead of 1,468); or, when the measure picks the real operator, a longer plan than required (eight-puzzle 9 moves instead of 5)

*Example:*

```
sp {eight-puzzle*elaborate*move-tile*evaluate-first
   (state <s> ^name eight-puzzle ^operator <o> + ^external-top-state.desireds.arrangement <a>)
   (<o> ^name move-tile ^argument1.object-handle <th> ^argument2.object-handle <ch>)
   (<a> ^place <p>)
   (<p> ^tile <th> ^cell <ch>)
-->
   (<o> ^evaluate-first true)}
```

*Task supplies:* ^evaluate-first / ^evaluate-last marks on proposed operators, from its search-control items

*Library rules:* None in v2.47 (the v2.46 rules selection-world\*compare\*selection\*evaluate-operator\*evaluate-first and \*evaluate-last are removed; marks are ignored)

*English form:*

```
(search control) A step is promising when <measure improves>; try promising steps first.
```

*Domain rationale:* A measure of progress orders the search without changing its result.

*See:* related L15-023; L15-024; L14-048; L5-013

*Source:* JL decision, 22 Nov 2026; gen3 experiments (eight-puzzle, missionaries-cannibals)

**L15-027** (Requirement, library: all programs, status: Accepted) — An operator is monotonic when its effect follows from the current state, so it adds information and never needs to be undone or compared with alternatives: removing a candidate a constraint rules out, or making the assignment when only one value remains. All other task operators are non-monotonic: they make a choice (such as guessing a value) or an irreversible change. The task marks monotonic operators ^monotonic true (they remain task operators, ^task-operator true, L9-001); the library makes every non-monotonic task operator worst while a monotonic operator is proposed, and makes monotonic operators indifferent among themselves, because their order does not change the result. So a guess, and the look-ahead it brings, comes only when no monotonic operator applies. For constraint satisfaction problems (KenKen, sudoku variants, logic grids), the task supplies a monotonic operator for every kind of constraint it can propagate.

*Rationale:* Inference is cheaper than search; every inference applied before a guess shrinks the ties look-ahead has to resolve. Marking (rather than ^task-operator false) keeps such operators task operators: they change the world, and look-ahead copies their effects.

*If violated:* Look-ahead resolves choices that inference would settle (gen3 KenKen: eliminate as an unmarked task operator, cap 20,000 / 1,077 / 1,662 decisions; marked monotonic, 281 / 285 / 279); with too few kinds of monotonic operator, more guessing (282 decisions and 18 look-aheads against 50 and none)

*Example:*

```
(<s> ^operator <o> +)
(<o> ^name eliminate ^task-operator true ^monotonic true ^argument1 <cell> ^argument2 3)
```

*Task supplies:* ^monotonic true on its monotonic operators, and one such operator for each kind of constraint it can propagate

*Library rules:* agent-world\*elaborate\*monotonic-candidate, agent-world\*compare\*non-monotonic\*worst, agent-world\*compare\*monotonic\*indifferent (v2.48; before: agent-world\*compare\*monotonic-non-monotonic, one binary preference per pair)

*English form:* &lt;Action&gt; follows from the situation and never needs to be undone (for example removing a candidate that a constraint rules out).

*Domain rationale:* Steps that only add information need no search.

*See:* related L9-001; L9-023; L15-001; L3-039; L15-026

*Source:* JL decision, 22 Nov 2026; gen3 KenKen agents

**L15-028** (Requirement, library: all programs, status: Accepted) — In a task whose ties among task operators go to look-ahead, the task's search control gives no best preference to operators that can tie with each other. It orders them with binary better/worse preferences, or with indifferent, or leaves the ordering to the look-ahead. The same holds for ^preferred-desired &lt;d&gt;, which gives best to every operator that serves &lt;d&gt;: with several such operators the task adds ^preferred-indifferent &lt;d&gt; when any of them will do, or orders them with better/worse when the choice matters (L15-002). A best preference from the task on several tied operators hides a success the look-ahead finds: the library returns a success as a best preference (L14-028), and a best cannot beat another best.

*Rationale:* The look-ahead's success must be able to decide among the tied operators.

*If violated:* The look-ahead finds a success but the tie stays: iterative deepening goes on to greater depths, and the real state may apply and undo moves (blocks world with prefer-ontop best on two tied moves: 573 decisions and 11 real moves instead of 3).

*Example:* Instead of (&lt;s&gt; ^operator &lt;o&gt; &gt;) for every move that puts a block on its goal destination, give such a move better than a move that does not: (&lt;s&gt; ^operator &lt;o1&gt; &gt; &lt;o2&gt;).

*Task supplies:* its search-control preferences

*Library rules:* selection-world\*compare\*selection\*select\*success-evaluation-becomes-best-preference (the success it must not hide)

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Generator constraint on search-control preferences.

*See:* related L14-028; L15-002; L15-026; L3-039; L5-023 (general form)

*Source:* JL decision, 24 Nov 2026 (to-do row 50)

### Substates (general)

**L15-006** (Requirement, library: all programs, status: Accepted, formerly W-SUB-002) — A rule that must reach the real top state from a look-ahead state uses ^external-top-state, not ^top-state.

*Rationale:* ^top-state is a copy during look-ahead.

*If violated:* look-ahead reads hypothetical instead of real top state or vice versa

*Library rules:* agent-world\*elaborate\*substate\*external-top-state

*See:* related L7-009 (overlap)

*Source:* agent-world/elaborations/_all.soar:agent-world\*elaborate\*substate\*external-top-state

**L15-007** (Library definition, library: all programs, status: Accepted, formerly W-SUB-003) — ^io is copied to every substate except selection states and states under evaluate-operator. A look-ahead state therefore has no ^io.

*Rationale:* Hypothetical states must not issue output.

*If violated:* look-ahead could write to output-link

*Library rules:* agent-world\*elaborate\*substate\*io

*See:* related L7-003 (overlap)

*Source:* agent-world/elaborations/_all.soar:agent-world\*elaborate\*substate\*io

**L15-008** (Library definition, library: all programs, status: Accepted, formerly W-SUB-004) — An operator no-change substate is an operator-implementation substate when the superoperator has ^pre-conditions-satisfied true. Otherwise it is an MEA subgoal, and its ^desireds is a duplicate (^duplicate-of) of the superoperator's ^desireds.

*Rationale:* The same impasse type serves two roles: achieving preconditions and implementing a composite.

*Library rules:* agent-world\*elaborate\*substate\*operator\*desireds

*Source:* elaborations/_all.soar:agent-world\*elaborate\*substate\*operator\*desireds

**L15-009** (Library definition, library: all programs, status: Accepted, formerly W-SUB-005) — An operator no-change substate receives every attribute of the superstate's selected operator as a state attribute, except ^desireds, ^superstate and ^current-evaluation-depth. This includes ^name, the arguments, ^task-operator, ^pre-conditions-satisfied and ^effect-desireds.

*Rationale:* Substate rules can test operator parameters directly on the state; it also gives the substate its ^name.

*Example:*

```
(state <s> ^impasse no-change ^attribute operator ^superstate.operator.<attr> <v>) --> (<s> ^<attr> <v>)
```

*Library rules:* agent-world\*elaborate\*substate\*super-operator\*attributes

*Source:* agent-world/generic-operator/elaborations.soar:agent-world\*elaborate\*substate\*super-operator\*attributes

### Look-ahead / evaluation

**L15-010** (Library definition, library: selection-world, capacity: look-ahead (agent-world), status: Accepted, formerly W-LAH-019) — In a look-ahead copy, every world, object, relation object and desired has ^duplicate-of pointing to its original.

*Rationale:* Trace back to originals; separate bookkeeping.

*Library rules:* selection-world copy rules (outside A1)

*Source:* Thor-Soar Agent Documentation (thor.txt) "World" ^duplicate-of, "Desireds" ^duplicate-of, "Objects" ^duplicate-of

**L15-011** (Library definition, library: selection-world, capacity: look-ahead (agent-world), status: Accepted, formerly W-LAH-020) — The look-ahead (evaluate-operator) state has two ^name values: evaluate-operator (from the superoperator) and the task state's name. Task proposal and evaluation rules that test the task ^name therefore fire in it.

*Rationale:* Rules for look-ahead test ^name evaluate-operator; task rules test the task name.

*Source:* agent-world/generic-operator/elaborations.soar:agent-world\*elaborate\*substate\*super-operator\*attributes; selection-world selection-world\*elaborate\*evaluate-operator\*state\*name; selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar (tests ^name evaluate-operator)

**L15-012** (Library definition, library: selection-world, capacity: look-ahead (agent-world), status: Accepted, formerly W-LAH-021) — Look-ahead time is relative. In an evaluation state directly under the top selection the copied anchored world starts at ^time 0, and each pending future event's ^completion-time is re-based to the time remaining (completion time minus the source world's ^time, 0 if already due). A deeper evaluation copies ^time from the world of the selection's superstate and copies completion times unchanged, so events created in a look-ahead keep the same clock in nested evaluations. A numeric evaluation under cost-metric time is therefore time from the start of the top-level look-ahead.

*Rationale:* The evaluated plan duration is the elapsed time.

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*elaborate\*evaluate-operator\*time\*copy\*lock-in, \*time\*copy, \*time\*copy-not-from-super-state

**L15-013** (Library definition, library: selection-world, capacity: look-ahead (agent-world), status: Accepted, formerly W-LAH-022) — With ^flags.cost-metric unit or time, a look-ahead state that reaches ^success &lt;its desireds&gt; returns ^symbolic-value success together with ^numeric-value equal to the look-ahead world's ^path-cost (L15-021), so cheaper plans are preferred.

*Rationale:* Optimises for temporally shortest plans.

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*apply\*evaluate-operator\*numeric-evaluation-return\*path-cost; Thor-Soar Agent Documentation (thor.txt) Flags ^cost-metric

**L15-014** (Library definition, library: selection-world, capacity: look-ahead (agent-world), status: Accepted, formerly W-LAH-023) — cutoff-search: in a look-ahead state whose world ^path-cost exceeds the selection state's ^minimum-numeric-value (the best plan so far), when the current evaluation is not that best one, cutoff-search is proposed (best, and better than task operators and find-object). It gives the evaluation ^failure-cutoff true ^value true. It tests ^quiescence t, so no chunk is learned from it.

*Rationale:* Branch-and-bound pruning of longer plans (comment: 'Did not really help').

*Library rules:* selection-world\*propose\*evaluate-operator\*cutoff-search, selection-world\*apply\*cutoff-search

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/cutoff-search.soar

**L15-015** (Library definition, library: selection-world, capacity: look-ahead (agent-world), status: Accepted, formerly W-LAH-024) — The desireds are deep-copied for look-ahead: each desired gets a new desired with ^duplicate-of, and only these parts are copied: ^selection-value, ^object (handle and attributes), ^holding-object, relations (argument handles only), ^learn with ^task, ^executed-action, ^info and ^disjunction. ^self is shared with the original. On the desireds structure, the search-control markers (^preferred-desired, ^avoid-desired, ^super-preferred-desired, ^preferred-indifferent, ^required-desired, ^failed-grounding-desired) point to the copies, and ^world-context and ^next-desireds are shared.

*Rationale:* Grounding (find-object) rewrites object-handles in desireds; changes must be local to the look-ahead.

*Library rules:* selection-world\*elaborate\*evaluate-operator\*copy-desired, \*-selection-value, \*-object, \*-holding-object, \*-relation, \*-learn\*task, \*-executed-action, \*-disjunction, \*-self; \*copy-desireds-preferences, \*copy-desireds-world-context-next; object-world\*elaborate\*evaluate-operator\*copy-desired-info

*See:* related L8-016 (overlap)

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*elaborate\*evaluate-operator\*copy-desired\*

**L15-016** (Library definition, library: selection-world, capacity: look-ahead (agent-world), status: Accepted, formerly W-LAH-025) — The look-ahead state gets ^look-ahead-operator &lt;a shallow copy of the evaluated operator, L14-044&gt; when its ^problem-space.name equals the evaluate-operator's ^super-problem-space.name, and ^external-top-state from the selection's superstate.

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*elaborate\*evaluate-operator\*state\*look-ahead-operator\*copy, \*evaluate-operator\*external-top-state

**L15-017** (Requirement, library: selection-world, capacity: look-ahead (agent-world), status: Accepted, formerly W-LAH-026) — The task gives the look-ahead state a ^problem-space whose ^name equals the task state's problem-space name; agent-world does not create it.

*Rationale:* look-ahead-operator, internal-actions and task proposals depend on it.

*If violated:* no task operators proposed in look-ahead; no ^look-ahead-operator

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*elaborate\*evaluate-operator\*state\*look-ahead-operator\*copy; elaborations/problem-space.soar

**L15-018** (Library definition, library: selection-world, capacity: look-ahead (agent-world), status: Accepted, formerly W-LAH-027) — A look-ahead state marked ^constraint-failure &lt;desireds&gt; with ^failure-string gives its evaluation ^symbolic-value constraint-failure. agent-world then rejects the evaluated operator in the tied state and, at a real state, sends the failure string as a say-sentence message.

*Rationale:* Lets task knowledge veto an operator (e.g. unsafe) and explain why.

*Library rules:* selection-world\*compare\*selection\*select\*constraint-failure-becomes-reject

*Source:* selection-world/Impasse__Operator_Tie/elaborations.soar:selection-world\*compare\*selection\*select\*constraint-failure-becomes-reject, \*constraint-failure-print-out; selection-world selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-subgoal\*constraint-failure

**L15-019** (Requirement, library: selection-world, capacity: look-ahead (agent-world), status: Accepted, formerly W-LAH-028) — A task rule vetoes an operator in look-ahead by adding ^constraint-failure &lt;the state's desireds&gt; and ^failure-string &lt;text&gt; to the look-ahead state.

*Rationale:* The library turns it into a reject preference and a spoken explanation.

*Example:*

```
(<s> ^constraint-failure <desireds> ^failure-string |would burn the toast|)
```

*Task supplies:* yes

*English form:* When planning ahead, rule out &lt;action&gt; when &lt;condition&gt; (for example it would burn the toast).

*Domain rationale:* Some actions are known in advance to be bad in a situation.

*Source:* selection-world/Impasse__Operator_Tie/elaborations.soar

### Look-ahead settings

**L15-029** (Requirement, library: selection-world, status: Accepted) — Look-ahead fits the decision budget of an environment step. A task that looks ahead in an environment that moves on states in its English the budget per step (agent-world: max-nil-output-cycles 100, L6-009) and whether it can be raised (yes in a simulation that waits for its agents, no in real time). The look-ahead is designed to fit: candidates x decisions per evaluation, plus any prediction of other agents (L22-004). Test runs check that no look-ahead was cut off (the library writes 'no longer the tied item' when a tied candidate is removed before its evaluation finishes).

*Rationale:* A look-ahead that outlasts the step sees its candidates change and starts again; the agent acts on nothing.

*If violated:* The agent does nothing for whole steps while its look-ahead restarts.

*Example:* TankSoar look-ahead-bot: 8 candidates x 7 decisions, about 60 of 100

*Task supplies:* yes

*Library rules:* None

*English form:* It may take &lt;n&gt; decisions per step to choose an action.

*Domain rationale:* How long the agent may think before the world moves on is part of the task.

*See:* related L6-009; L14-051; L22-004

*Source:* JL, 9 Dec 2026 (TankSoar look-ahead-bot; SoarGroup/tank-soar docs/opponent-model-conventions-proposal.md)

### Cost

**L15-020** (Choice, library: agent-world, capacity: cost (look-ahead), status: Accepted, formerly W-COS-001) — ^flags.cost-metric (default none) selects the cost of a look-ahead path: none (no cost), unit (each task operator costs its ^step-cost, default 1) or time (elapsed look-ahead time). A task sets it through ^flag-override.

*Rationale:* One definition of cost for all search modes.

*If violated:* With none, evaluations carry only the task state value.

*Task supplies:* yes

*Library rules:* agent-world/_flags.soar:agent-world\*elaborate\*flags\*default\*cost-metric

*English form:* Plans are compared by &lt;nothing | number of steps or step costs | elapsed time&gt;.

*Domain rationale:* How plans are compared is part of the task.

*Source:* agent-world/elaborations/cost.soar; soar-library CHANGES.md (cost metric, v2.2x); World-Conventions-Spec-v6 section 6

**L15-021** (Library definition, library: agent-world, selection-world, capacity: cost (look-ahead), status: Accepted, formerly W-COS-002) — The look-ahead world carries ^path-cost, the cost of the operators applied so far: 0 at the top selection, copied down like ^time, and increased by ^step-cost for each task operator applied (unit) or equal to the look-ahead ^time (time).

*Rationale:* The numeric value an evaluation passes back is the path cost; lower is better.

*If violated:* Evaluations pass back no cost.

*Task supplies:* yes

*Library rules:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar: selection-world\*elaborate\*evaluate-operator\*path-cost\*copy\*lock-in, ...copy, ...copy-not-from-super-state, ...time; agent-world\*apply\*operator\*step-cost

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar; agent-world/elaborations/cost.soar; soar-library CHANGES.md (cost metric, v2.2x); World-Conventions-Spec-v6 section 6

**L15-022** (Library definition, library: agent-world, capacity: cost (look-ahead), status: Accepted, formerly W-COS-003) — Only task operators accrue cost under cost-metric unit; internal operators (evaluate-operator, cutoff-search, finish-future-event) do not. Under cost-metric time the task supplies ^action-time on operators and advances the look-ahead ^time.

*Rationale:* Avoids double counting of composite operators and keeps unit cost a count of task steps.

*If violated:* Costs are wrong or counted twice.

*Task supplies:* yes

*Library rules:* agent-world\*elaborate\*operator\*cost\*stated; agent-world\*elaborate\*operator\*cost\*default; agent-world\*apply\*operator\*step-cost; agent-world\*apply\*operator\*step-cost\*minimum

*English form:* Each action takes &lt;time&gt; (when plans are compared by time).

*Domain rationale:* Durations matter only when plans are compared by time.

*Source:* agent-world/elaborations/cost.soar; soar-library CHANGES.md (cost metric, v2.2x); World-Conventions-Spec-v6 section 6

**L15-023** (Library definition, library: agent-world, selection-world, capacity: cost (look-ahead), status: Accepted, formerly W-COS-004) — Under a cost metric the library adds ^better lower to the top state's desireds unless the task has stated ^better. The rule is o-supported because it tests that ^better is absent. ^better and ^best are copied to the look-ahead, evaluation and operator-implementation-substate desireds. Every library rule that compares costs (path costs, cost bounds, the minimum numeric value and cut-offs, aspiration, cutoff-search) assumes lower is better and tests ^better lower, so under ^better higher (the net-value evaluation) only the plain numeric comparisons apply.

*Rationale:* A cost is minimized by default.

*If violated:* The selection compares costs the wrong way.

*Task supplies:* yes

*Library rules:* agent-world/elaborations/cost.soar:agent-world\*elaborate\*desireds\*better\*lower\*cost-metric

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L15-026

*Source:* agent-world/elaborations/cost.soar; soar-library CHANGES.md (cost metric, v2.2x); World-Conventions-Spec-v6 section 6

### Substates/search control

**L15-030** (Requirement, library: all programs, status: Accepted) — An operator that recovers from or reacts to an event in the real world (look-for, retry, assume-unseen) is proposed only in the real top state (^superstate nil, L6-015) and is preferred over task operators while it applies.

*Rationale:* Proposed in every state, it is re-proposed inside the substates of the operators it should interrupt.

*If violated:* The recovery operator recurses into substates (look-for-broken-egg re-proposed when cook-microwave was selected while it was looking).

*Task supplies:* yes

*Library rules:* thor-soar\*propose\*look-for-broken-egg, thor-soar\*compare\*broken-egg-operators (finish-broken-egg.soar); thor-soar\*compare\*assume-unseen-slices\*over\*task-operator (remove-destroyed-object.soar). In the library since v2.53.

*See:* related L6-015; L7-047

*Source:* THOR-Soar docs/Soar Conventions-1-20-2024.docx section 5 (THOR-Soar PR 33, 18 Dec 2026); drafted 28 Dec 2026

## L16 Iterative deepening

Holds when the iterative-deepening strategy is in use.

### Naming and files

**L16-001** (Choice, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-NAM-010) — Iterative deepening is part of selection-world: its rules are in selection-world's Impasse__Operator_Tie folder and below, with the rest of the selection space (v2.50; before, a strategies/iterative-deepening folder of its own). It is neither chosen nor loaded separately.

*Rationale:* Its rules test structures created only by selection-world (^top-selection, ^selection-superstate, ^evaluation with ^value true and ^desireds.duplicate-of, evaluate-operator proposal/evaluation creation), agent-world (^flags copy, ^success, ^pre-conditions-satisfied, ^unachieved-desireds-count) and simple.soar (state ^name from superoperator).

*If violated:* no evaluations, depth or flags are ever seen; the library's rules never match

*Task supplies:* yes

*Library rules:* selection-world: selection-world\*elaborate\*selection\*top-selection, selection-world\*elaborate\*selection\*selection-substate(\*copy), selection-world\*propose\*selection\*evaluate-operator, selection-world\*apply\*selection\*state\*evaluation; agent-world: agent-world\*elaborate\*substate\*flags

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*Source:* selection-world/Impasse__Operator_Tie (v2.50 restructuring, JL 4 Dec 2026)

**L16-002** (Reserved, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-NAM-011) — Task rules must not use the names iterative deepening reserves. Operator names: exceed-depth, achieved-max-depth, init-current-evaluation-depth, init-remaining-operators, increment-current-evaluation-depth, decrement-remaining-operators, remove-evaluation, all-evaluations-failed, initialize-failure-evaluation, ground-init, ground-wme and ground-finish. Attributes: current-evaluation-depth, max-evaluation-depth, remaining-operators, item-no-evaluation, minimum-numeric-value, applied-lookahead and depth-exceeded.

*Rationale:* Library rules match these operator names in any state, and the attributes drive the library's control logic.

*If violated:* library rules fire on task structures or vice versa; corrupted depth control

*Source:* selection-world/Impasse__Operator_Tie/(all proposals); selection-world/Impasse__Operator_Tie/

### Flags and constants

**L16-003** (Choice, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-FLG-005) — ^flags.iterative-step selects what one step of the depth bound is: operator (one step per task-operator application in look-ahead; the default), tie-impasse (one step per nested tie: each evaluate-operator state's depth is the evaluated operator's depth minus 1) or cost (the bound is a cap on ^path-cost; it implies cost-metric unit when the task states no metric). A task sets it through ^flag-override. The flag controls how far the search goes, not how solutions are compared (L16-034).

*Rationale:* All depth-decrement and depth-cutoff rules are split by this flag, and they test its exact values. It separates search control from solution cost.

*If violated:* with no valid value no evaluate-operator state gets a ^current-evaluation-depth and depth is never cut off; search control and cost conflated

*Example:*

```
(<flags> ^iterative-step tie-impasse)
```

*Task supplies:* yes

*Library rules:* selection-world\*elaborate\*evaluate-operator\*current-evaluate-depth, selection-world\*elaborate\*evaluate-operator\*current-evaluate-depth\*tie-impasse, selection-world\*apply\*operator\*internal\*iterative-deepening

*English form:*

```
(no English: a search setting the generator chooses from the task; see L14-048)
```

*Domain rationale:* Search settings follow from the task, not from the domain.

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*elaborate\*evaluate-operator\*current-evaluate-depth(\*tie-impasse); selection-world/Impasse__Operator_Tie/evaluate-operator/task-operator.soar; selection-world/Impasse__Operator_Tie/exceed-depth.soar; selection-world/Impasse__Operator_Tie/evaluate-operator/exceed-depth.soar; JEL, 12 Nov 2026 (LF-22); selection-iterative-deepening; agent-world evaluate-operator elaborations (numeric-value from time); selection-world/Impasse__Operator_Tie/(grep ^flags.)

**L16-004** (Choice, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-FLG-006) — ^flags.init-evaluation-depth selects the starting depth: unachieved-desireds (the default since v2.45: the number of unachieved desireds of the tied state, and 2 when there are 2 or fewer) or one (depth 1).

*Rationale:* init-current-evaluation-depth is proposed only for these two values (unless ^flags.verify true).

*If violated:* the top selection never gets ^current-evaluation-depth; evaluate-operator is never given a depth and deepening never starts

*Example:*

```
(<flags> ^init-evaluation-depth unachieved-desireds)
```

*Task supplies:* yes

*Library rules:* selection-world\*apply\*init-current-evaluation-depth

*English form:*

```
(no English: a search setting the generator chooses from the task; see L14-048)
```

*Domain rationale:* Search settings follow from the task, not from the domain.

*Source:* selection-world/Impasse__Operator_Tie/init-current-evaluation-depth.soar: selection-world\*propose\*selection\*init-current-evaluation-depth\*top-selection\*one, \*top-selection, \*top-selection\*1

### World/state

**L16-005** (Library definition, library: soar-base, agent-world, selection-world, capacity: iterative deepening, status: Accepted, formerly W-WLD-018) — The real world is marked ^world.real true (initialize-agent-world does this) and every look-ahead world copy ^world.real false (the evaluate-operator copy does this); likewise the real state and its substates have ^real true, and evaluate-operator states and the states below them ^real false (L7-004). A rule that asks whether it is in look-ahead tests the state, ^real false; a rule that already has the world in hand tests the world, (&lt;w&gt; ^real false). Neither uses the negation -^real true.

*Rationale:* Separates look-ahead from real execution.

*If violated:* best preferences for applicable operators would also be given in the real task state

*Library rules:* selection-world\*elaborate\*evaluate-operator\*world\*real\*false; state ^real false: selection-world\*compare\*operator\*maintain-operator\*preconditions-satisfied, selection-world\*apply\*operator\*internal\*iterative-deepening\*tie-impasse-step, object-world\*apply\*failed-grounding\*selection; world ^real false: selection-world\*apply\*world\*local-version\*first, selection-world\*apply\*world\*local-version, object-world\*propose\*evaluate-operator\*assume-successful-grounding and \*in-on

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/task-operator.soar; agent-world/initialize-agent-world.soar

### Desireds bookkeeping

**L16-006** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-DBK-013) — Desireds are copied into each evaluate-operator state (desired objects are created again, with ^duplicate-of) because grounding can change object handles in look-ahead. The search uses ^desireds.duplicate-of to tie each result to its evaluation.

*Rationale:* Look-ahead changes must stay local.

*If violated:* n/a

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*elaborate\*evaluate-operator\*copy-desired\*

**L16-007** (Requirement, library: agent-world, selection-world, capacity: iterative deepening, status: Accepted, formerly W-DBK-014) — The desireds of the state above the top selection must have ^unachieved-desireds-count (agent-world computes it): the depth initialization tests it, also when ^flags.init-evaluation-depth is one.

*Rationale:* Initial depth heuristic = number of unachieved goals.

*If violated:* no depth initialisation

*Library rules:* agent-world/elaborations/achieved-desireds.soar

*Source:* selection-world/Impasse__Operator_Tie/init-current-evaluation-depth.soar

### Task operators

**L16-008** (Requirement, library: agent-world, selection-world, capacity: iterative deepening, status: Accepted, formerly W-TOP-019) — A task operator must have ^pre-conditions-satisfied true when it is applicable (agent-world adds it when the operator's ^desireds are all achieved): the depth decrement and the tie-impasse bookkeeping test it.

*Rationale:* Distinguishes applying an operator from subgoaling on its preconditions (MEA).

*If violated:* operator mode never decrements depth: unbounded look-ahead

*Task supplies:* yes

*Library rules:* agent-world\*elaborate\*operator\*pre-conditions-satisfied

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/task-operator.soar; agent-world/elaborations/achieved-desired-operators.soar:agent-world\*elaborate\*operator\*pre-conditions-satisfied

### Substates (general)

**L16-010** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-SUB-006) — soar max-goal-depth allows the nesting of look-ahead and MEA substates at the maximum search depth; soar-base sets 50.

*Rationale:* Each depth unit can add a selection, evaluate-operator and MEA substates.

*If violated:* goal-stack overflow

*Source:* agent-world/_flags.soar (max-goal-depth 50)

### Selection space

**L16-011** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-SEL-010) — Iterative deepening works on the selection-world selection space: the selection state has ^name selection; an evaluation is (&lt;s&gt; ^evaluation &lt;e&gt;) with (&lt;e&gt; ^super-operator &lt;item&gt; ^desireds &lt;d2&gt;), &lt;d2&gt; ^duplicate-of the tied state's desireds, and ^value true once it has any value.

*Rationale:* ID rules test exactly these selection-world structures.

*If violated:* ID rules never match evaluations

*Library rules:* selection-world\*apply\*selection\*state\*evaluation, selection-world\*elaborate\*selection\*evaluation\*desireds

*Source:* selection-world/Impasse__Operator_Tie/elaborations.soar: selection-world\*elaborate\*selection\*evaluation\*value, selection-world\*elaborate\*selection\*evaluation\*desireds; ID elaborations.soar

**L16-012** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-SEL-011) — Iterative deepening reads the architectural ^item-count of the tie substate (the number of tied operators) for ^remaining-operators and for all-evaluations-failed.

*Rationale:* Architecture provides it.

*If violated:* n/a

*Source:* selection-world/Impasse__Operator_Tie/init-remaining-operators.soar; selection-world/Impasse__Operator_Tie/evaluate-operator/Impasse__Operator_Tie/all-evaluations-failed.soar

**L16-013** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-SEL-012) — An evaluation whose ^super-operator is no longer a tied ^item is removed by the operator remove-evaluation (best, and better than decrement-remaining-operators and init-current-evaluation-depth).

*Rationale:* The ^item set can change during an impasse.

*If violated:* n/a

*Source:* selection-world/Impasse__Operator_Tie/remove-evaluation.soar

**L16-014** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-SEL-013) — Under iterative deepening the selection state counts progress through the tied operators at the current depth: ^remaining-operators is the number not yet evaluated at that depth (set by init-remaining-operators, reduced by decrement-remaining-operators, reset by increment-current-evaluation-depth), and ^item-no-evaluation true holds while any tied operator has no evaluation with ^value true. Ties between equally good operators are broken only once every operator has been evaluated: L16-040, L16-041, L16-042.

*Rationale:* Choosing among equal outcomes before the pass is complete could pick an operator whose evaluation is still pending.

*If violated:* n/a

*Library rules:* selection-world\*propose\*selection\*init-remaining-operators; selection-world\*apply\*decrement-remaining-operators; selection-world\*elaborate\*selection\*item-no-evaluation

*See:* related L14-013; L16-031; L16-040; L16-041; L16-042

*Source:* selection-world/Impasse__Operator_Tie/init-remaining-operators.soar, decrement-remaining-operators.soar, increment-current-evaluation-depth.soar

**L16-040** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted) — When every tied operator has been evaluated at the current depth (^remaining-operators 0), two operators with the same symbolic value are indifferent, unless the value is success (L16-041) or one that means the search was cut off: partial-success, depth-exceeded, random-path-failure, exhaustion-failure, no-evaluation, depth-exhaustion. In practice: failure, lose, constraint-failure, failed-grounding, partial-failure, prohibit-failure, required-success, indifferent. For two required-success the indifference does not help: both operators still get a require preference, which is a constraint failure, so a task gives this value to at most one operator (L14-063). Common to these rules: both evaluations are for the tied state's desireds (^desireds.duplicate-of), and the preference points to an operator with ^task-operator true. partial-success is covered by L14-013 (the general rule, only without ^better); exhaustion-failure and no-evaluation have an indifference rule of their own (L14-013).

*Rationale:* Equal failures give no reason to prefer one operator; a cut-off value instead leads to a deeper iteration.

*Library rules:* selection-world\*compare\*selection\*same-symbolic-evaluations-are-indifferent\*task-operators

*See:* related L16-014; L14-013; L16-031

*Source:* selection-world/Impasse__Operator_Tie/elaborations.soar

**L16-041** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted) — When every tied operator has been evaluated (^remaining-operators 0), two successes are indifferent only when both evaluations are closed (^closed true) and the desireds have no ^better; with ^better, cost decides (L15-020 to L15-023). Common to these rules: both evaluations are for the tied state's desireds (^desireds.duplicate-of), and the preference points to an operator with ^task-operator true.

*Rationale:* Without a cost, any success is as good as another; with a cost, or with an evaluation not yet closed under bounds, the successes must still be compared.

*Library rules:* selection-world\*compare\*selection\*same-symbolic-evaluations-are-indifferent\*success\*no-better

*See:* related L16-014; L14-013; L16-031

*Source:* selection-world/Impasse__Operator_Tie/elaborations.soar

**L16-042** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted) — When ^remaining-operators is still 1 but every tied operator already has an evaluation (no ^item-no-evaluation), typically because chunks supplied them before the counter was decremented, two operators with the same symbolic value are indifferent unless it is a cut-off value. Two successes are indifferent only when both evaluations are closed (^closed true) and the desireds have no ^better, as in L16-041. Common to these rules: both evaluations are for the tied state's desireds (^desireds.duplicate-of), and the preference points to an operator with ^task-operator true.

*Rationale:* Lets the choice be made as soon as all evaluations exist, without waiting for the counter.

*Library rules:* selection-world\*compare\*selection\*same-symbolic-evaluations-are-indifferent\*no-eval; selection-world\*compare\*selection\*same-symbolic-evaluations-are-indifferent\*no-eval\*success\*no-better

*See:* related L16-014; L14-013; L16-031

*Source:* selection-world/Impasse__Operator_Tie/elaborations.soar

### Look-ahead / evaluation

**L16-015** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-LAH-029) — depth-exceeded, random-path-failure and depth-exhaustion evaluations are excluded from the indifference rules and create no preference by themselves; only achieved-max-depth turns them into worst preferences.

*Rationale:* They are provisional until the deepest iteration.

*If violated:* n/a

*Source:* selection-world/Impasse__Operator_Tie/elaborations.soar; selection-world/Impasse__Operator_Tie/elaborations.soar:selection-world\*compare\*selection\*same-symbolic-evaluations-are-indifferent; selection-world/Impasse__Operator_Tie/achieved-max-depth.soar

**L16-016** (Library definition, library: agent-world, selection-world, capacity: iterative deepening, status: Accepted, formerly W-LAH-030) — A look-ahead state with ^success &lt;d2&gt;, where &lt;d2&gt; has ^duplicate-of the evaluation's ^desireds, gives the evaluation ^symbolic-value success. A success (or partial-success) becomes a best preference for the tied operator only when the selection has ^unary-success-best true (optimize false, cost-metric none, or iterative-step cost) and the desireds have no ^better (L14-034); otherwise successes win only by pairwise comparison of their costs (L16-036, L16-041).

*Rationale:* Standard selection-world flow, unchanged by ID.

*If violated:* n/a

*Library rules:* agent-world\*elaborate\*desired-count1\*achieved-1 to \*achieved-all-desired6 (^success &lt;desireds&gt;); selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-subgoal\*success; selection-world\*compare\*selection\*select\*success-evaluation-becomes-best-preference; selection-world\*elaborate\*selection\*unary-success-best\*optimize, \*cost-metric, \*iterative-step

*Source:* agent-world/elaborations/achieved-desireds.soar; selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar; selection-world/Impasse__Operator_Tie/elaborations.soar; selection-world/Impasse__Operator_Tie/elaborations.soar

**L16-017** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-LAH-031) — Success is not passed back from a nested selection to its parent evaluation directly; the parent evaluation succeeds only when its own evaluate-operator state reaches ^success after the nested tie is resolved.

*Rationale:* Avoids chunking problems with iterative deepening.

*If violated:* n/a

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/Impasse__Operator_Tie/elaborations.soar (commented selection\*pass-back-success\*iterative, \*iterative2)

**L16-018** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-LAH-032) — Failure is passed up from a nested selection only when it is not the top selection, has ^remaining-operators 0 and ^item-count from 2 to 10, and every one of its evaluations has ^symbolic-value failure; then all-evaluations-failed marks the parent evaluation ^symbolic-value failure. A tie of more than 10 operators only prints a warning.

*Rationale:* A state whose every option fails is itself a failure.

*If violated:* n/a

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/Impasse__Operator_Tie/all-evaluations-failed.soar

**L16-019** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-LAH-033) — A state no-change in look-ahead proposes initialize-failure-evaluation. While a ^world.future-event is pending it is proposed only when the dead end is below a selected operator that cannot apply (an operator no-change other than evaluate-operator); a dead end in the look-ahead state itself waits for the event (L18-017). At quiescence it marks the evaluation of the nearest selection's selected evaluate-operator as failure, or as depth-exhaustion if some evaluation in that selection is depth-exceeded, random-path-failure or depth-exhaustion, or was cut off by the cost bound (^failure-cutoff true). On a random path (^random-path) it marks the evaluation random-path-failure (L16-047). If that selection has no selected evaluate-operator, the next selection up is used.

*Rationale:* A dead end is a real failure only if no sibling evaluation was depth-limited.

*If violated:* n/a

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/task-operator/Impasse__State_No-Change/initialize-failure-evaluation.soar

**L16-020** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-LAH-034) — Each selection keeps ^minimum-numeric-value, the smallest ^numeric-value (other than no-value) of its evaluations; a nested selection inherits its parent's minimum. Larger or out-of-date values are removed (o-support). The minimum assumes lower is better (^better lower, the default under a cost metric, L15-023): it is the best value found so far and the bound for cut-offs. Under ^better higher there is no maximum counterpart yet (to-do: benefits design).

*Rationale:* Branch-and-bound on the cost metric (path cost under unit, time under time) across look-ahead levels.

*If violated:* n/a

*See:* related L15-023

*Source:* selection-world/Impasse__Operator_Tie/elaborations.soar:selection-world\*elaborate\*selection\*minimum\*numeric-value(\*pass-down, \*remove-invalid-\*)

**L16-021** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-LAH-035) — The ^duplicate-look-ahead-operator gets a require preference while depth remains: under iterative-step operator while ^current-evaluation-depth.value &gt; 0, under tie-impasse while it is &gt;= 0. Once depth is used up, exceed-depth is selected.

*Rationale:* Ensures the evaluated operator is applied first.

*If violated:* n/a

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/task-operator.soar:selection-world\*compare\*evaluate-operator\*select\*duplicate-look-ahead(\*tie-impasse); selection-world/Impasse__Operator_Tie/evaluate-operator/exceed-depth.soar:selection-world\*compare\*evaluate-operator\*exceed-depth\*duplicate

**L16-022** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-LAH-036) — Removed in v2.50 (4 Dec 2026): the failure-evaluation counting operators (count-object, count-relation, count-desired-object, count-desired-relation, count-name-finish) and the three elaborations of a state named failure-evaluation, 14 rules from the original selection-iterative-deepening library. They applied only in a state named failure-evaluation with ^feature-count, which no rule creates, so they never fired. State grounding (L16-048) replaced what they were for in v2.24. Copies are kept in selection-world/docs. A task must not use the state name failure-evaluation expecting them.

*Rationale:* Remnant of a domain-specific feature-count heuristic evaluation.

*If violated:* n/a

*Source:* selection-world/docs/strategies__iterative-deepening__...__Impasse__State_No-Change__count-\*.soar and __elaborations.soar (not sourced)

### Evaluation values

**L16-043** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted) — Evaluation value depth-exceeded: Under iterative deepening an evaluation is depth-exceeded when its look-ahead used up the current depth (remaining depth 0: the exceed-depth operator) without reaching success or failure; under bounds it carries a lower bound or ^numeric-value for the cost so far. It is provisional: it creates no preference by itself and is left out of the indifference rules (L16-015, L16-040); success is better than it; a deeper iteration re-evaluates it; at the maximum depth achieved-max-depth makes it worst (L16-031). Its result rules test ^quiescence t, so no chunk is learned from it (library v2.46): it holds only because the state reached is neither a failure nor a success, an absence no rule tests, and a chunk built from it fired where the same move fails (gen3 missionaries-cannibals, 22 Nov 2026; L3-062). Recomputed after a depth increment (L16-030).

*Rationale:* Defines when the value is produced and what it means for selection.

*Library rules:* selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-tie-subgoal\*depth-exceeded and \*numeric, \*numeric\*remaining; selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-subgoal\*depth-exceeded\*

*See:* related L14-013; L16-040; L16-031; L3-062

**L16-044** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted) — Evaluation value depth-exhaustion: Under iterative deepening an evaluation is depth-exhaustion when the look-ahead reaches a dead end but a sibling evaluation of the nearest tie is depth-limited (depth-exceeded or depth-exhaustion), so a deeper search may still change the outcome (initialize-failure-evaluation1, 3). Provisional like depth-exceeded: no preference by itself, success better, worst at the maximum depth. Its rules test ^quiescence t, so no chunk is learned from it. Recomputed after a depth increment (L16-030). A dead end on a random path is random-path-failure instead (L16-047).

*Rationale:* Defines when the value is produced and what it means for selection.

*Library rules:* selection-world\*apply\*initialize-failure-evaluation1, \*3

*See:* related L14-013; L16-040; L16-031

**L16-047** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted) — Evaluation value random-path-failure: a failure (partial-failure, exhaustion-failure, no-evaluation, failure, lose, prohibit-failure, constraint-failure) or a dead end found on a look-ahead path that continued with a random choice (^random-continuation, ^random-path; L4-004). It shows only that one random path failed, not that the evaluated operator fails. It behaves as depth-exceeded (L16-043): it creates no preference by itself and is left out of the indifference rules; a success is better than it; it is evaluated again at the next depth; a dead end beside it gives depth-exhaustion (L16-019); at the maximum depth achieved-max-depth makes it worst (L16-031). Its rules test ^quiescence t, so no chunk is learned from it. It has no cost bound (random continuation occurs only without a cost metric), so the cost-bound rules for depth-exceeded do not test it.

*Rationale:* No depth is exceeded on a random path. Until 4 Dec 2026 the result was depth-exceeded marked ^random-failure true, borrowed because depth-exceeded makes no preference and no chunk; no rule read the mark.

*Library rules:* selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-subgoal\*failure\*random-continuation; selection-world\*apply\*initialize-failure-evaluation\*random-continuation

*See:* related L4-004, L16-043, L16-019

*Source:* JL, 4 Dec 2026 (selection-world review)

### Iterative deepening

**L16-023** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-IDP-001) — Several iterative-deepening searches can be active at once, one for each top selection (a tie that is not below a selection state).

*Rationale:* Top-selection is defined per tie, so ties in different MEA substates each run their own deepening.

*If violated:* n/a

*Library rules:* selection-world\*elaborate\*selection\*top-selection

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar comment 'Can have multiple active iterative deepening going for different intermediate goals/states'

**L16-024** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-IDP-002) — The top selection holds the current depth as an object, (&lt;sel&gt; ^current-evaluation-depth &lt;ced&gt;) (&lt;ced&gt; ^value &lt;n&gt;), created with o-support by the operator init-current-evaluation-depth. A nested selection state shares the ^current-evaluation-depth identifier of its superstate (an i-supported copy of the pointer), so it does not run init-current-evaluation-depth. Because the depth state is held on the top selection substate, it is lost when the tie is resolved: the next tie starts again from the initial depth.

*Rationale:* An object (not a constant) lets the value be shared and changed in place by lower states. Depth remaining is inherited from the evaluate-operator (or MEA) state containing the nested tie. Substate WMEs are removed with the impasse.

*If violated:* n/a

*Example:*

```
(S5 ^current-evaluation-depth C1) (C1 ^value 3)
```

*Source:* selection-world/Impasse__Operator_Tie/init-current-evaluation-depth.soar:selection-world\*apply\*init-current-evaluation-depth; selection-world/Impasse__Operator_Tie/elaborations.soar:selection-world\*elaborate\*selection\*current-evaluate-depth; selection-world/Impasse__Operator_Tie/init-current-evaluation-depth.soar

**L16-025** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-IDP-003) — Each evaluate-operator operator is elaborated with ^current-evaluation-depth.value &lt;v&gt; and ^remaining-operators &lt;r&gt; from the selection state, unless an evaluation already has a value at this depth for the same item or for the same remaining count. When evaluate-operator is selected, its evaluation is stamped (o-support) with the same two values.

*Rationale:* Tags each evaluation with the depth and slot it was computed for; decrement-remaining-operators matches evaluations by depth and remaining count.

*If violated:* n/a

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator.soar:selection-world\*elaborate\*selection\*evaluate-operator\*current-evaluation-depth; selection-world/Impasse__Operator_Tie/evaluate-operator.soar:selection-world\*apply\*selection\*evaluate-operator\*remaining-operators\*current-evaluation-depth, \*2

**L16-026** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-IDP-004) — How depth is charged. Under iterative-step operator: the evaluate-operator state gets a new ^current-evaluation-depth object with the same value as the evaluate-operator's; applying a selected operator with ^pre-conditions-satisfied true in a state that has ^current-evaluation-depth decrements that object's ^value by 1 and marks the state ^applied-lookahead true, at most once per state. The decrement removes an i-supported ^value (created by an elaboration) with an o-supported reject, leaving the depth object with an o-supported value (confirmed with a 3-rule test agent in Soar 9.6.5). Under iterative-step tie-impasse: the evaluate-operator state gets its own ^current-evaluation-depth object whose ^value is the evaluate-operator's value minus 1; in a state whose world is not real, a proposed operator with ^pre-conditions-satisfied true gets a best preference, and applying it marks the state ^applied-lookahead true.

*Rationale:* Operator mode charges one depth unit per applied look-ahead operator, with a once-per-state guard against repeated decrements. Tie mode charges one unit per look-ahead level and prefers directly applicable operators over operators needing MEA subgoaling. Mixed support on the depth object is fragile if the elaboration re-fires.

*If violated:* a second operator applied in the same state is not charged

*Example:*

```
(<ced> ^value <v> - (- <v> 1))
```

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*elaborate\*evaluate-operator\*current-evaluate-depth, \*tie-impasse; selection-world/Impasse__Operator_Tie/evaluate-operator/task-operator.soar:selection-world\*apply\*operator\*internal\*iterative-deepening; runtime check (this extraction) of the pattern in selection-world/Impasse__Operator_Tie/evaluate-operator/task-operator.soar:selection-world\*apply\*operator\*internal\*iterative-deepening; selection-world/Impasse__Operator_Tie/evaluate-operator/task-operator.soar:selection-world\*compare\*operator\*maintain-operator\*preconditions-satisfied, selection-world\*apply\*operator\*internal\*iterative-deepening\*tie-impasse-step

**L16-027** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-IDP-005) — The top selection's ^remaining-operators counts the tied items still to be evaluated at the current depth. init-remaining-operators (best) sets it to ^item-count; it is decremented once for each evaluation that gets a value at this depth, and reset to ^item-count on each depth increment.

*Rationale:* Detects when a full pass over the tied operators at this depth is complete.

*If violated:* n/a

*Source:* selection-world/Impasse__Operator_Tie/init-remaining-operators.soar; selection-world/Impasse__Operator_Tie/decrement-remaining-operators.soar; selection-world/Impasse__Operator_Tie/increment-current-evaluation-depth.soar:selection-world\*apply\*increment-current-evaluation-depth

**L16-028** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-IDP-006) — decrement-remaining-operators (best, and better than the depth increment) applies when an evaluation stamped with the current depth and remaining count has ^value true, or when a success evaluation from this or a shallower depth matches the remaining count.

*Rationale:* Counts evaluations completed in this pass.

*If violated:* n/a

*Source:* selection-world/Impasse__Operator_Tie/decrement-remaining-operators.soar

**L16-029** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-IDP-007) — When the top selection has ^remaining-operators 0, or every tied item has an evaluation with ^value true, increment-current-evaluation-depth (best) adds 1 to ^current-evaluation-depth.value and resets ^remaining-operators to ^item-count. The second condition is needed because a chunk learned at a shallower depth can resolve a tie without decrementing ^remaining-operators.

*Rationale:* One iteration of iterative deepening per pass over all tied operators; keeps deepening progressing when chunks short-circuit evaluation.

*If violated:* n/a

*Source:* selection-world/Impasse__Operator_Tie/increment-current-evaluation-depth.soar; selection-world/Impasse__Operator_Tie/increment-current-evaluation-depth.soar comment 'Can arise from chunks applying without a decrement of remaining-operators'

**L16-030** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-IDP-008) — On a depth increment, every evaluation with ^value true is removed unless its symbolic value is a verdict on the state the evaluated operator produces (failure, lose, prohibit-failure, partial-failure, constraint-failure, exhaustion-failure, no-evaluation, required-success, indifferent or success), or it has a ^numeric-value; a deeper search cannot change a verdict. depth-exceeded, random-path-failure, depth-exhaustion, partial-success, failed-grounding and failure-cutoff evaluations (^failure-cutoff true is set by cutoff-search, L15-014) are therefore computed again at the new depth. Also, when evaluate-operator is selected for an item, an older evaluation of that item that was computed at another depth and has neither success nor a numeric value is removed, so that a new evaluation is created.

*Rationale:* Only depth-independent results are kept between iterations, and stale depth-limited values must not block re-evaluation.

*If violated:* n/a

*Library rules:* selection-world\*apply\*selection\*state\*evaluation

*See:* related L14-073 (overlap)

*Source:* selection-world/Impasse__Operator_Tie/increment-current-evaluation-depth.soar:selection-world\*apply\*increment-current-evaluation\*clean-up-evaluations; selection-world/Impasse__Operator_Tie/evaluate-operator.soar:selection-world\*apply\*evaluate-operator\*clean-up-evaluations; selection-world/Impasse__Operator_Tie/evaluate-operator/cutoff-search.soar; selection-world/Impasse__Operator_Tie/increment-current-evaluation-depth.soar

**L16-031** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-IDP-009) — The depth bound stops at ^flags.max-evaluation-depth (default 12). When ^current-evaluation-depth.value reaches it, achieved-max-depth is proposed (worse than evaluate-operator); applied, it gives best to tied operators with success evaluations, and worst to operators with depth-exceeded, random-path-failure, depth-exhaustion, exhaustion-failure or no-evaluation evaluations and to unevaluated items.

*Rationale:* Bounds the deepening and commits to the best known choice.

*If violated:* n/a

*Source:* selection-world/Impasse__Operator_Tie/achieved-max-depth.soar; selection-world/Impasse__Operator_Tie/init-current-evaluation-depth.soar

**L16-032** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-IDP-010) — When the depth is used up, exceed-depth ends the branch. Under iterative-step tie-impasse: in a selection state (^impasse tie, ^quiescence t) whose ^current-evaluation-depth.value is &lt;= 0 and that has no ^depth-exceeded, exceed-depth is proposed with a best preference; applying it puts ^depth-exceeded &lt;d&gt; on the selection state, where &lt;d&gt; is the parent evaluation's ^desireds, and the parent evaluation (the one on the selection-superstate's selected evaluate-operator, with ^desireds &lt;d&gt;) gets ^symbolic-value depth-exceeded. Under iterative-step operator: in an evaluate-operator state whose ^current-evaluation-depth.value is &lt;= 0, exceed-depth is proposed best and better than every other proposed operator; applying it puts ^depth-exceeded &lt;desireds&gt; on that state, and the evaluation whose ^desireds is &lt;desireds&gt;.duplicate-of gets ^symbolic-value depth-exceeded.

*Rationale:* A tie at zero remaining depth, or a look-ahead whose operator budget is spent, ends that branch and returns 'not decided at this depth' plus an optional lower-bound time.

*If violated:* n/a

*Source:* selection-world/Impasse__Operator_Tie/exceed-depth.soar:selection-world\*propose\*selection\*exceed-depth\*tie-impasse, selection-world\*apply\*exceed-depth\*tie-impasse; selection-world/Impasse__Operator_Tie/exceed-depth.soar:selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-tie-subgoal\*depth-exceeded(\*numeric); selection-world/Impasse__Operator_Tie/evaluate-operator/exceed-depth.soar; selection-world/Impasse__Operator_Tie/evaluate-operator/elaborations.soar:selection-world\*apply\*evaluate-operator\*symbolic-evaluation\*from-subgoal\*depth-exceeded

**L16-033** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-IDP-011) — Iterative deepening returns a solution with the fewest steps (of the kind selected by ^iterative-step) when ^cost-metric is none. It gives no bound on the number of states searched, with or without chunking.

*Rationale:* Iterative deepening explores depth d fully before d+1.

*If violated:* n/a

*Source:* selection-world/_firstload.soar header

**L16-034** (Choice, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-IDP-012) — Solutions are compared by a task-defined cost. A task operator may carry ^step-cost (a positive number); under cost-metric unit the library uses 1 when it has none (^effective-step-cost), so the default cost is the number of task operators. With cost-metric none (the default, L15-020) no cost is computed. Thor-Soar uses no ^step-cost: it sets cost-metric time, so the cost is the look-ahead clock, advanced by each operator's ^action-time (L18-012).

*Rationale:* One general cost for any task: operator count, time, or anything else.

*If violated:* all tasks compare by time (zero when none passes), so shortest plans are not found

*Example:*

```
(<op> ^step-cost 1)
```

*Task supplies:* yes

*English form:* Each action costs &lt;cost&gt; (default: 1 per action).

*Domain rationale:* Costs decide which solution is best.

*Source:* JEL, 12 Nov 2026 (LF-22); selection-iterative-deepening; agent-world evaluate-operator elaborations (numeric-value from time)

**L16-035** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-IDP-013) — Under a cost metric the library keeps ^path-cost on the look-ahead world (0 at the top selection, copied down like ^time). Under unit it adds the ^step-cost of each task operator applied; under time it equals the look-ahead ^time, which includes waits (L15-021). ^step-cost must be positive: a zero-cost operator can keep a cut-off branch below the solution's cost at every depth, and the search need not end.

*Rationale:* Gives every look-ahead a cost without task-written arithmetic.

*If violated:* numeric values missing or time-only

*Task supplies:* yes

*English form:* Every action costs more than nothing.

*Domain rationale:* Zero-cost actions can keep the search from ending.

*Source:* JEL, 12 Nov 2026 (LF-22); selection-iterative-deepening; agent-world evaluate-operator elaborations (numeric-value from time)

**L16-036** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-IDP-014) — A success of path-cost c is accepted (it wins the cost comparison; with a cost metric it gets no best preference, L14-028) only when every depth-exceeded branch at the current bound has a path-cost of at least c at its cut-off; otherwise the bound is incremented and the search continues. With unit costs this is the first success at a depth; with unequal costs it gives the cheapest solution.

*Rationale:* Deepening by tie depth finds the cheapest solution only if cutoff branches cannot be cheaper.

*If violated:* a solution within the depth bound can cost more than an unfinished cutoff branch

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Library search behaviour.

*See:* related L16-049; L14-028

*Source:* JEL, 12 Nov 2026 (LF-22); selection-iterative-deepening; agent-world evaluate-operator elaborations (numeric-value from time)

**L16-037** (Reserved, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-IDP-015) — ^step-cost (an operator attribute) and ^path-cost (a world attribute) are reserved names. ^path-cost must not be an operator attribute: every operator attribute is copied onto the operator's no-change substate.

*Rationale:* Avoids collision between operator and state attributes (L6-004).

*If violated:* path-cost on a substate overwritten by the operator copy

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*Source:* JEL, 12 Nov 2026 (LF-22); selection-iterative-deepening; agent-world evaluate-operator elaborations (numeric-value from time)

**L16-045** (Guidance, library: selection-world, capacity: iterative deepening, status: Accepted) — When a task's description states the length of its solution ("The solution has N steps"), the generator sets ^flag-override.max-evaluation-depth to N when N is above the library default (12), so iterative deepening may search as deep as the stated solution. The statement is used only as a lower bound on the depth limit, never to lower it, since a stated length can be wrong.

*Rationale:* At the depth limit the selection picks among the moves not ruled out without a success in sight; where moves cannot be undone, such a guess can make the task unsolvable.

*If violated:* irreversible tasks longer than the limit commit to dead ends

*Task supplies:* yes (the statement)

*Library rules:* selection-world\*elaborate\*flags\*default\*max-evaluation-depth; achieved-max-depth.soar

*English form:* The solution has &lt;N&gt; steps.

*Domain rationale:* A stated solution length bounds the search from below.

*See:* related L16-001; L16-051

*Source:* JL, 24 Nov 2026; Soar – To-do row 7. Generator: Tasks/From-English/rosie-teaching/tools/solution_length.py (through RosieTask.write)

**L16-046** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted) — Each look-ahead world counts the operators applied on its look-ahead path (^look-ahead-steps, starting from the count of the world it was copied from). With iterative-step tie-impasse or cost, an evaluation whose count reaches ^flags.max-look-ahead-steps (default 1000) ends as depth-exceeded. With iterative-step operator the depth limit already counts every operator, so the defined limit is the bound and the step count is not used. A task that knows how many operators one evaluation may need sets ^flag-override.max-look-ahead-steps.

*Rationale:* With tie-impasse the depth limit counts only ties, so an evaluation that never ties again (a means-ends subgoal loop) ran without bound. Legitimate inference inside one evaluation can be long (KenKen 6x6: 233 operators after one guess), so the default is a backstop far above it, not a search limit.

*If violated:* a runaway evaluation never returns

*Library rules:* selection-world\*propose\*evaluate-operator\*exceed-depth\*look-ahead-steps; selection-world\*apply\*world\*local-version (\*first); selection-world\*elaborate\*evaluate-operator\*default-state-copy-steps (\*zero); selection-world\*elaborate\*flags\*default\*max-look-ahead-steps

*See:* related L16-045

*Source:* JL, 24 Nov 2026; Soar – To-do rows 5 and 42; library v2.47 candidate

**L16-048** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted) — State grounding (^flags.failure-grounding, L14-055). Two kinds of result wait for ^state-grounded true: the dead-end failure (both initialize-failure-evaluation proposals, L16-019) and the depth-limit preferences (the achieved-max-depth proposal and its worst, worst2 and best rules, L16-031). Without grounding such a result's justification tests only the operator and the desireds; an operator keeps its identifier across decisions, so the preference outlived the state it was computed for (Towers of Hanoi stale worst preference). counter (the default): the real world keeps ^applied-count, set to 0 by initialize-agent-world and increased once for each operator applied in the top state with ^pre-conditions-satisfied true. Every world has one ^stamp, elaborated only by the state that owns the world: the real world's stamp is its count; a look-ahead world's is ^parent-stamp until an operator is applied to it, then a fresh ^local-version symbol made each time an operator with ^version-tag is applied (the same rules count ^look-ahead-steps, L16-046). A state no-change substate, the state no-change of a selection state, and a selection state get ^state-grounded true by testing ^superstate.world.stamp $ &lt;n&gt;; the $ keeps the stamp as a constant in a chunk, so the chunk matches only that world version. With an external environment the count changes when the operator is applied, not when its action completes. explicit: operators ground-init, ground-wme and ground-finish read every WME reachable from the world and the desireds (never ^duplicate-of, nor the count and stamp attributes), then set ^state-grounded true. A task may declare ^ground-object-attribute &lt;att&gt; on its problem space so that only ^object-handle and the declared attributes are read of each object (the artists programs declare side). none: ^state-grounded true at once (reproduces the stale preference). Results not grounded: cutoff-search's ^failure-cutoff, and failures or other values returned from a look-ahead state's marks (exhaustion-failure, partial-failure, no-evaluation, random-path-failure after a random continuation).

*Rationale:* Grounding makes a search-limit result depend on the world version it was computed for, so its justification retracts and its chunk does not transfer when the world changes.

*If violated:* With none: 78 of the 396 library test programs change (4 Dec 2026): Towers of Hanoi takes up to 25 times more decisions or does not finish, blocks world 2 to 8 times more, the blocks-world means-ends failure variant with look-ahead stops halting. Thor's 66 tests are unchanged.

*Task supplies:* Optional: ^ground-object-attribute &lt;att&gt; on the problem space (explicit only); ^flag-override.failure-grounding

*Library rules:* selection-world/Impasse__Operator_Tie/.../Impasse__State_No-Change/ground-\*.soar (grounding): selection-world\*apply\*world\*applied-count\*first, \*applied-count; selection-world\*elaborate\*world\*stamp\*real, \*local, \*parent; selection-world\*elaborate\*operator\*version-tag; selection-world\*apply\*world\*local-version\*first, \*local-version; selection-world\*elaborate\*failure-evaluation\*state-grounded\*counter, \*counter\*selection, \*none; selection-world\*elaborate\*selection\*state-grounded\*counter, \*none; ground-init, ground-wme, ground-finish (explicit); selection-world\*propose\*selection\*ground-init\*max-depth

*English form:*

```
(no English: a search setting the generator chooses from the task; see L14-048)
```

*Domain rationale:* Search settings follow from the task, not from the domain.

*See:* related L14-055, L16-019, L16-031, L5-024, L16-046

*Source:* Library v2.24 (14 Nov 2026, fix for FINDING-stale-worst-preference); v2.26 (no ^duplicate-of), v2.27 (^ground-object-attribute), v2.28 (counter, default), v2.29 to v2.33, v2.45, v2.47, v2.50

**L16-049** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted) — Lower bounds and closed evaluations. ^bound-check true is set only in the top selection when ^flags.iterative-step is tie-impasse or operator, ^flags.optimize is true and there is a cost metric (unit or time); every other selection, including every nested one, has ^bound-check false. Every evaluation starts with ^lower-bound none (applying evaluate-operator) and holds one lower bound: none while no branch below it was cut off by the depth, otherwise the lowest estimated total cost of such a branch. A depth-exceeded evaluation is bounded by its ^estimated-total-cost; a bound in a nested selection is passed up to the evaluation of the operator whose look-ahead holds it; a lower bound replaces a higher one and any bound replaces none (the bound is replaced, never negated). An evaluation is ^closed true when the selection has ^bound-check false, when its lower bound is none, or when its lower bound is not below the selection's ^minimum-numeric-value (the best value found, when lower is better). The compare rules that make an operator lose to another (worse, reject, the success comparisons) test ^closed true on the losing evaluation, so under bound checking an evaluation whose cut-off branch might still hold a cheaper path cannot lose; the tie stays and the depth is incremented. At a depth increment the top selection removes every evaluation that is not closed, so it is evaluated again at the new depth. Every rule that writes a value into an evaluation tests its ^lower-bound with $, so the chunk built from the value tests the bound as a constant: a value computed with no cut-off below it (none) holds at any depth, while one computed below a cut-off never fires in a fresh evaluation, which starts with none.

*Rationale:* With tie-impasse depth a look-ahead path's nested choices are made on partial information, so a success on it is an upper bound on the operator's cost and a failure or cut-off does not prove the operator worse; only a closed evaluation can lose.

*Library rules:* selection-world/Impasse__Operator_Tie/elaborations.soar: selection-world\*elaborate\*selection\*bound-check\*true, \*bound-check\*false\*optimize, \*false\*cost-metric, \*false\*iterative-step, \*false\*nested; selection-world\*elaborate\*selection\*evaluation\*closed\*no-bound-check, \*closed\*no-bound, \*closed\*bound. Impasse__Operator_Tie (lower-bound sections): selection-world\*elaborate\*evaluation\*lower-bound\*keep-lowest, \*replace-none; selection-world\*elaborate\*evaluation\*lower-bound\*depth-exceeded, \*depth-exceeded\*lower, \*pass-up\*none, \*pass-up\*lower; selection-world\*apply\*increment-current-evaluation-depth\*remove-open-evaluations

*See:* related L16-036, L16-043, L16-030

*Source:* Library v2.30 (lower-bound.soar); v2.40 (operator depth checks bounds); v2.45 (closed by bound only when lower is better)

**L16-050** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted) — Iterative deepening on cost (^flags.iterative-step cost; IDA\*). The depth counter becomes an iteration index, not decremented per operator, and iterations are not limited by depth (^max-evaluation-depth 1000). Each iteration has a cost cap, ^cost-cap on the top selection, starting at 0, so the first iteration cuts every branch and returns its bound; a nested selection takes the cap from the selection above, and each evaluate-operator gets it on its operator. In a look-ahead state the cost bound (^cost-bound) is the world's ^path-cost, plus the task's optional admissible ^estimated-remaining-cost times ^flags.heuristic-weight. When the bound passes the cap the state gets ^cost-exceeded true and exceed-depth ends the branch (depth-exceeded, with ^estimated-total-cost); otherwise it gets ^cost-within-cap true, and a success is passed back only under that mark. At the next iteration the cap becomes the smallest cut-off bound above the current cap; with ^flags.cost-quantum q it becomes the cap plus q; when no cut-off bound above the cap is known it becomes the cap plus 1. Evaluations whose ^numeric-value lies above the cap just finished are dropped and evaluated again, since a cheaper path in the same subtree may exist (the last operator of a path can pass the cap and still succeed). A success becomes a best preference (^unary-success-best true, L14-028) when the desireds have no ^better; with ^better the ^numeric-value decides, and bounds are not checked (^bound-check false, L16-049). Used only by the generated cost-graph test programs (32 programs in the library test set, 4 Dec 2026); no world-convention task, Rosie task or Thor-Soar uses it. When to choose it: L14-051.

*Rationale:* With costs that vary widely, a cap on cost reaches the cheapest plan in fewer iterations than a cap on the number of steps.

*Task supplies:* Optional: ^estimated-remaining-cost on the world (admissible); ^flag-override.cost-quantum, ^flag-override.heuristic-weight

*Library rules:* Impasse__Operator_Tie (cost-cap sections): selection-world\*elaborate\*selection\*cost-cap, \*selection\*evaluate-operator\*cost-cap, \*evaluate-operator\*cost-bound, \*cost-bound\*remaining, \*cost-exceeded, \*cost-within-cap; selection-world\*propose\*evaluate-operator\*exceed-depth\*cost; selection-world\*apply\*init-current-evaluation-depth\*cost-cap, \*max\*cost; selection-world\*apply\*increment-current-evaluation-depth\*cost-cap\*bound, \*fallback, \*quantum, \*drop-over-cap

*English form:*

```
(search control) An estimate of the remaining cost: <formula>.
```

*Domain rationale:* An estimate lets a cost-bounded search cut branches early.

*See:* related L14-050, L14-051, L16-049, L16-043

*Source:* Library v2.16 (14 Nov 2026, plan Phase 3); v2.20 and v2.22 (cap iteration returns the optimum)

**L16-051** (Requirement, library: selection-world, capacity: iterative deepening, status: Accepted) — Soar's goal limit (soar max-goal-depth) is at least twice the look-ahead depth (^flags.max-evaluation-depth) plus 10. The library sets 50, enough for a depth of 20. A task that sets a greater depth also raises max-goal-depth in its own files, loaded after the library; generators write the command when they write the depth (L16-045).

*Rationale:* Look-ahead adds about two states for each step: the evaluate-operator state and the selection state of the next tie. At the goal limit Soar adds no more states, so the search stops short of the depth it was given.

*If violated:* Look-ahead fails at a depth that the depth flag allows, and nothing in the agent's rules shows why.

*Example:* ^max-evaluation-depth 24: soar max-goal-depth 58

*Task supplies:* yes, when it sets ^max-evaluation-depth above 20

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L16-045; L14-053; L16-001

*Source:* JL, 29 Dec 2026 (review of the conventions, gap G5). Generators: Tasks/From-English/rosie-teaching/tools/solution_length.py; SoarLean worldgen/spec_backend.py and agentgen/WorldSpec/Compile.lean

### MEA operator subgoaling

**L16-038** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-MEA-001) — A substate whose ^problem-space.name equals its superstate's (an MEA subgoal) shares the superstate's ^current-evaluation-depth identifier; an MEA subgoal therefore keeps the ^problem-space.name of the state that created it. An operator-implementation substate has the problem-space name the task gives it (the operator's name, L9-022) and does not share it.

*Rationale:* Depth spent inside MEA subgoals during look-ahead is charged to the same counter as the evaluate-operator state; the copy rule requires equal problem-space names.

*If violated:* MEA substates in look-ahead would have no depth bound

*Library rules:* task problem-space rules (L7-008, L9-022)

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/task-operator/elaborations.soar:selection-world\*elaborate\*task\*current-evaluation\*depth

### Learning: chunking

**L16-039** (Library definition, library: selection-world, capacity: iterative deepening, status: Accepted, formerly W-CHK-010) — Depth-limited outcomes (exceed-depth in a tie, initialize-failure-evaluation) are computed only at ^quiescence t, so no chunk is learned from them.

*Rationale:* A depth-limited result is not a property of the task and must not be cached.

*If violated:* chunks would encode depth-cutoff results as real evaluations

*See:* related L5-024 (general form)

*Source:* selection-world/Impasse__Operator_Tie/exceed-depth.soar:selection-world\*propose\*selection\*exceed-depth\*tie-impasse; selection-world/Impasse__Operator_Tie/evaluate-operator/task-operator/Impasse__State_No-Change/initialize-failure-evaluation.soar

## L17 MEA operator subgoaling

Holds when means-ends (MEA) operator subgoaling is in use.

### Task operators

**L17-005** (Requirement, library: thor-soar, capacity: MEA operator subgoaling, status: Accepted) — A means-ends subgoal that restores a general condition (for example mobility: close open containers before moving) does not undo a condition that the super-operator's target depends on: it does not close the container that holds the object the super-operator is going to.

*Rationale:* The super-operator re-achieves the condition at once, and the two alternate forever.

*If violated:* go-to closes Drawer29 to be mobile, get-object reopens it, forever.

*Task supplies:* yes

*Library rules:* thor-soar\*propose\*close-container\*open-object-in-the-way (negated test on the super-operator's target; close-container.soar). In the library since v2.53.

*See:* related L17-001

*Source:* THOR-Soar docs/Soar Conventions-1-20-2024.docx section 5 (THOR-Soar PR 33, 18 Dec 2026); drafted 28 Dec 2026

### MEA operator subgoaling

**L17-001** (Library definition, library: agent-world, capacity: MEA operator subgoaling, status: Accepted, formerly W-MEA-002) — In an operator no-change substate whose superoperator has ^desireds and no ^pre-conditions-satisfied true, the library creates a local ^desireds with ^duplicate-of &lt;the operator's desireds&gt;, the same ^desired-count, the same ^desired identifiers, and ^world-context. ^preferred-desired and ^avoid-desired are copied when present.

*Rationale:* The substate's goal is the superoperator's preconditions; achieved marks stay local (no o-supported results on the operator).

*Library rules:* same

*Source:* agent-world/elaborations/_all.soar:agent-world\*elaborate\*substate\*operator\*desireds, ...\*desired, ...\*world-context, ...\*preferred-desired, ...\*avoid-desired

**L17-002** (Library definition, library: agent-world, capacity: MEA operator subgoaling, status: Accepted, formerly W-MEA-003) — An operator selected while its preconditions are unsatisfied has no application; the resulting operator no-change substate has those preconditions as its desireds (means-ends operator subgoaling).

*Rationale:* Achieves preconditions recursively.

*Library rules:* agent-world\*elaborate\*substate\*operator\*desireds

*Source:* Thor-Soar Agent Documentation (thor.txt) "Simple Composite Task Operators", "Task Action Operator"; agent-world/elaborations/_all.soar:agent-world\*elaborate\*substate\*operator\*desireds

**L17-003** (Library definition, library: agent-world, selection-world, capacity: MEA operator subgoaling, status: Accepted, formerly W-MEA-004) — A failure in a means-ends subgoal rejects only the operator the subgoal serves. When an operator substate (an MEA substate, L17-001, or any operator substate declared stuck, L19-007; not a look-ahead state) has ^failure &lt;its desireds&gt;, the library rejects every other operator there and selects fail-subgoal, which rejects the superoperator in the state above. In a real state the rejection is a failed-operator record (L10-019, ^reason failure): it lasts until the world changes, with the same retry limit. In a look-ahead state the state above is marked ^failed-subgoal-operator &lt;operator&gt; and rejects it while that state exists; when the operator is the one being evaluated, the look-ahead state is marked ^failure instead, so the evaluation is a failure. On a random path (^random-path, L4-004) the operator is not rejected; the substate reaches a dead end, which iterative deepening evaluates as random-path-failure (L16-047). The failure is not passed further up. A dead end (no operator left) in a look-ahead means-ends substate is still a failure of the operator being evaluated (initialize-failure-evaluation), which is over-general.

*Rationale:* The failure shows only that this operator cannot be made applicable from here; the state above may still reach its goal with another operator. Passing the failure up made it a failure of every goal above, and in look-ahead a reject of the operator being evaluated, whatever alternatives remained.

*If violated:* Over-general failures: an operator, or the operator being evaluated, rejected (and in look-ahead learned as a reject) although another path to its goal existed.

*Library rules:* agent-world\*elaborate\*operator-substate\*failed; agent-world\*compare\*operator-substate\*failed\*reject-others; agent-world\*propose\*fail-subgoal; agent-world\*apply\*fail-subgoal\*record, \*repeat; selection-world\*propose\*fail-subgoal\*look-ahead; selection-world\*apply\*fail-subgoal\*look-ahead, \*look-ahead\*evaluated-operator; selection-world\*compare\*failed-subgoal-operator\*reject

*See:* related L17-001; L17-004; L10-019; L19-007; L4-004; L3-025

*Source:* agent-world/generic-operator/fail-subgoal.soar; selection-world/Impasse__Operator_Tie/evaluate-operator/task-operator/fail-subgoal.soar; JL, 2 Dec 2026 (review of the pass-back rules)

**L17-004** (Requirement, library: agent-world, capacity: MEA operator subgoaling, status: Accepted, formerly W-MEA-005) — A task rule that detects a dead end in means-ends subgoaling marks the substate with ^failure &lt;its desireds&gt; (L3-025); agent-world then rejects the operator that the substate serves (L17-003).

*Rationale:* The task knows the dead end; the library decides what it rejects.

*Example:*

```
(<s> ^failure <desireds>)
```

*Task supplies:* yes

*Library rules:* agent-world\*elaborate\*operator-substate\*failed (L17-003)

*English form:* &lt;Action&gt; cannot be achieved when &lt;condition&gt; (a dead end).

*Domain rationale:* Knowing a dead end saves searching it.

*Source:* agent-world/generic-operator/fail-subgoal.soar

## L18 Time and future events

Holds when time, future events or idle waiting are in use.

### Desireds bookkeeping

**L18-001** (Choice, library: agent-world, capacity: time and future events, status: Accepted, formerly W-DBK-015) — A future event may carry ^new-desired &lt;d&gt;. At completion &lt;d&gt; is added to the top state's desireds as ^desired and ^required-desired, and ^desired-count is incremented (one per decision).

*Rationale:* Lets a process create a follow-up goal (e.g. remove the food when cooked).

*Task supplies:* yes

*Library rules:* agent-world\*elaborate\*complete\*future-event\*add-desired\*real

*English form:* When &lt;timed process&gt; finishes, a new goal arises: &lt;goal&gt;.

*Domain rationale:* Some processes create new goals when they finish.

*Source:* agent-world/elaborations/future-event.soar

### Output and events

**L18-002** (Library definition, library: agent-world, capacity: idle (wait), status: Accepted, formerly W-OUT-009) — dispatch-agent-event-idle: in a state no-change directly under the external top state, when the top state has no ^desireds, dispatch-agent-event-idle is proposed (worst, and better than wait). It applies at quiescence by adding ^agent-event.name idle to the output-link, and is not proposed again while that event is present.

*Rationale:* Tells the environment/interaction layer that the agent is idle.

*Example:*

```
(<out> ^agent-event.name idle)
```

*Library rules:* agent-world\*propose\*top\*state-no-change\*propose\*dispatch-agent-event-idle, agent-world\*apply\*top\*state-no-change\*apply\*wait\*dispatch\*agent-event\*idle

*Source:* agent-world/Impasse__State_No-Change/dispatch-agent-event-idle.soar

### Time and future events

**L18-003** (Library definition, library: agent-world, capacity: time and future events, status: Accepted, formerly W-TIM-001) — The real world's ^time is an i-supported copy of ^io.input-link.time.ms. In look-ahead, time is computed from models of operator durations.

*Rationale:* Time-based planning needs a current time.

*Library rules:* agent-world\*elaborate\*state\*time

*Source:* agent-world/elaborations/time.soar:agent-world\*elaborate\*state\*time; Thor-Soar Agent Documentation (thor.txt) 'World'

**L18-004** (Requirement, library: agent-world, capacity: time and future events, status: Accepted, formerly W-TIM-002) — The environment supplies ^io.input-link.time.ms when its timers are on: simulated milliseconds since the run started (not wall-clock time), advanced by fixed amounts the environment's configuration sets, one per input phase and one per executed action (the Thor connector: ms_per_decision_cycle and ms_per_action). It is required only by tasks that use time (timed look-ahead, future events, appliance timers); with timers off the input-link has no ^time.

*Rationale:* Source of world time.

*If violated:* world has no time; timed look-ahead breaks

*Task supplies:* yes

*Library rules:* agent-world\*elaborate\*state\*time

*English form:*

```
(no English: the environment specification gives it)
```

*Domain rationale:* The clock is part of the environment interface.

*Source:* agent-world/elaborations/time.soar

**L18-005** (Requirement, library: agent-world, capacity: time and future events, status: Accepted, formerly W-TIM-003) — A future event is (&lt;world&gt; ^future-event &lt;e&gt;) with (&lt;e&gt; ^type &lt;t&gt; ^completion-time &lt;ms&gt; [^property-change &lt;pc&gt;] [^primary-property-change &lt;pc&gt;] [^new-desired &lt;d&gt;] [^argument1 &lt;obj&gt;] [^argument2 &lt;obj&gt;] [^argument3 &lt;obj&gt;] [^argument-count &lt;n&gt;] [^property-change-count &lt;n&gt;]) and (&lt;pc&gt; ^object &lt;obj&gt; ^property-handle &lt;attr&gt; ^original-property-value &lt;v&gt; or no-value ^new-property-value &lt;v2&gt;). Every such event is copied into look-ahead (L14-007).

*Rationale:* agent-world completes events generically from this structure.

*If violated:* events never complete, or complete with wrong values

*Example:*

```
(<e> ^type cook ^completion-time 15950 ^argument1 <microwave> ^property-change <pc>) (<pc> ^object <potato> ^property-handle cook-state ^original-property-value raw ^new-property-value cooked)
```

*Task supplies:* yes

*Library rules:* agent-world\*elaborate\*complete\*future-event\*change-property\*look-ahead, \*look-ahead\*no-value; agent-world\*elaborate\*complete\*future-event\*change-property\*real, \*real\*property-not-exist, \*real\*no-value

*English form:* &lt;Action&gt; starts a process that takes &lt;time&gt;; when it finishes, &lt;object&gt; becomes &lt;value&gt; (for example the potato is cooked after 15 s).

*Domain rationale:* Some effects arrive later than the action that causes them.

*Source:* agent-world/elaborations/future-event.soar; agent-world/finish-future-event.soar; Thor-Soar Agent Documentation (thor.txt) 'Turn-on', 'cCTO' (future-event)

**L18-006** (Requirement, library: agent-world, capacity: time and future events, status: Accepted, formerly W-TIM-004) — ^property-change.object is the identifier of the world object (in look-ahead, of the copied object) and ^property-handle is the attribute name. ^original-property-value no-value means the attribute is absent now and the change only adds the new value.

*Rationale:* Completion rules match (&lt;object&gt; ^&lt;property-handle&gt; &lt;original-property-value&gt;) by identity.

*If violated:* the change is never applied

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*Source:* agent-world/elaborations/future-event.soar:agent-world\*elaborate\*complete\*future-event\*change-property\*look-ahead\*no-value; thor-soar/elaborations/future-event.soar:thor-soar\*elaborate\*complete\*future-event\*change-property\*external-not-visible\*no-value

**L18-007** (Library definition, library: agent-world, capacity: time and future events, status: Accepted, formerly W-TIM-005) — The objects a pending future event locks are its ^argument1 and ^argument2. agent-world rejects any task operator that has a locked object as an argument, except go-to: moving to the object does not disturb the event. An operator marked ^future-event-disruption true is made worst. Thor sets that mark on operators that use a locked object, except go-to; agent-world does not set it.

*Rationale:* Objects in an ongoing process (e.g. a potato cooking in the microwave) are unavailable until it ends.

*Library rules:* agent-world\*compare\*reject\*operators\*disturbing\*future-event2; agent-world\*compare\*future-event; Thor: thor-soar\*elaborate\*reject\*operators\*disturbing\*future-event; thor-soar\*compare\*future-event2

*Source:* agent-world/elaborations/future-event.soar; thor-soar/elaborations/future-event.soar

**L18-008** (Library definition, library: agent-world, capacity: time and future events, status: Accepted, formerly W-TIM-006) — On a state that is its own ^top-state (the real top state and the top of a look-ahead), a ^future-event whose completion-time is not later than the world's ^time is removed, except an event with ^completed-by-task true, which the task's own operator removes (L18-014).

*Library rules:* agent-world\*elaborate\*clear\*future-event

*Source:* agent-world/elaborations/future-event.soar

**L18-009** (Library definition, library: agent-world, capacity: time and future events, status: Accepted, formerly W-TIM-007) — In the real world (^superstate nil, anchored world), agent-world applies a completed future event's property change to the object: it replaces the original value, or adds the new value when the object lacks the attribute or the event's original value is no-value. A value is replaced, or added for a missing attribute, only when the environment does not supply that property for the object now (no ^derived-from-input.&lt;attr&gt;): a perceived value stands. A no-value change, for a property that the agent itself keeps (such as ^cooked-by), is added in either case. A task may check a predicted value before it ends on it: Thor-Soar does so for food that cooked in a closed container, which it opens and looks into; it cooks the food again when it is still raw.

*Rationale:* Predicts changes to objects the agent cannot see (e.g. inside a closed microwave). A prediction for something the agent can perceive is redundant when right, and when wrong it can end the task: food seen to be raw was reported as cooked.

*Library rules:* agent-world\*elaborate\*complete\*future-event\*change-property\*real, \*real\*property-not-exist, \*real\*no-value; thor-soar check-unseen-food.soar

*Source:* agent-world/elaborations/future-event.soar

**L18-010** (Library definition, library: agent-world, capacity: time and future events, status: Accepted, formerly W-TIM-008) — If an event's ^primary-property-change already holds in the world before its completion-time, the completion-time is reset to the current time.

*Rationale:* Handles processes that finished earlier than predicted.

*Source:* agent-world/elaborations/future-event.soar:agent-world\*elaborate\*future-event\*unexpected-completion

**L18-011** (Library definition, library: agent-world, capacity: time and future events, status: Accepted, formerly W-TIM-009) — In look-ahead (^internal-actions true) a completed future event's property change is applied to any object, visible or not.

*Source:* agent-world/elaborations/future-event.soar:agent-world\*elaborate\*complete\*future-event\*change-property\*look-ahead, \*look-ahead\*no-value

**L18-012** (Requirement, library: agent-world, capacity: grounding, time and future events, status: Accepted, formerly W-TIM-010) — For time-based evaluation, internal application rules (or the time model) advance the world's ^time in look-ahead; an operator may state its duration as ^action-time (in ms).

*Rationale:* The numeric evaluation is the world time at success.

*If violated:* all plans evaluate to the same time

*Example:* ^action-time 2000

*Task supplies:* yes

*English form:* &lt;Action&gt; takes &lt;time&gt;.

*Domain rationale:* Durations matter when plans are compared by time.

*Source:* object-world/find-object/assume-successful-grounding.soar; Thor-Soar Agent Documentation (thor.txt) Constants ^action-time; World ^time

**L18-013** (Guidance, library: agent-world, capacity: time and future events, status: Accepted) — The environment's input code may put ^io.input-link.decision-count on the input-link: the number of decisions since the last init-soar, updated every input phase. Optional: no library rule reads it, and the Thor connector does not supply it.

*Rationale:* Gives rules a count of decisions in the current run (alongside ^time.ms for real time).

*If violated:* Rules that use the decision count never match.

*Task supplies:* ^io.input-link.decision-count

*English form:*

```
(no English: the environment specification gives it)
```

*Domain rationale:* Part of the environment interface.

*See:* related L18-004

**L18-014** (Requirement, library: agent-world, capacity: time and future events, status: Accepted) — A future event that the task finishes with its own operator (rather than through its property changes and new desireds) carries ^completed-by-task true. The library then does not remove it when it is due (L18-008); the task's operator removes it.

*Rationale:* Some events need task reasoning at completion (Thor: a broken egg in a closed microwave becomes a cracked egg on the plate), which a property change cannot express.

*If violated:* The library removes the event before the task's operator can act on it.

*Example:*

```
(<e> ^type broken-egg ^completed-by-task true ^completion-time <t> ...)
```

*Task supplies:* yes

*Library rules:* agent-world\*elaborate\*clear\*future-event (tests -^completed-by-task true); thor-soar\*apply\*break-object (creates it); thor-soar\*propose\*finish-broken-egg

*English form:* When &lt;process&gt; finishes, &lt;what happens&gt; (for example the egg is broken in the microwave), done by &lt;operator&gt;.

*Domain rationale:* Some timed effects need their own step when they complete.

*See:* related L18-008; L18-005

*Source:* JL, 4 Dec 2026 (agent-world review)

**L18-015** (Library definition, library: agent-world, capacity: time and future events, status: Accepted, formerly L20-033; W-TIM-012) — skip-wait: in a state no-change in the real world with a ^future-event pending, skip-wait is proposed (worst, indifferent, the soonest completion preferred, better than wait). It puts ^manipulate-time (^command advance-time ^ms &lt;completion time minus now plus 200&gt;) on the output-link.

*Rationale:* Fast-forwards the simulator instead of idling until a machine finishes.

*Example:*

```
(<output> ^manipulate-time <mt>) (<mt> ^command advance-time ^ms 15200)
```

*Library rules:* agent-world\*propose\*state-no-change\*skip-wait, agent-world\*apply\*skip-wait

*Source:* agent-world/Impasse__State_No-Change/skip-wait.soar

**L18-016** (Library definition, library: agent-world, capacity: time and future events, status: Accepted, formerly L20-034; W-TIM-013) — Whenever the state has ^internal-actions true (look-ahead, and the real state of a task with ^environment none) and its world has a ^future-event, finish-future-event is proposed for each event (worst, indifferent; the soonest completion is better). An event whose completion time is already past the world's ^time gets a best preference (top state or evaluation state, anchored world). Applying it removes the event, applies its property changes, and advances the world's ^time to the completion time; the clock never moves back.

*Rationale:* Lets look-ahead simulate waiting for a temporally extended action.

*Library rules:* agent-world\*propose\*finish-future-event; agent-world\*compare\*finish-future-event\*sooner; agent-world\*compare\*finish-future-event\*past-completion\*best; agent-world\*apply\*finish-future-event\*future-event\*remove-future-event, \*advance-time, \*property, \*property\*no-value

*Source:* agent-world/finish-future-event.soar (back in agent-world, v2.50, 4 Dec 2026)

**L18-017** (Library definition, library: agent-world, selection-world, capacity: time and future events, status: Accepted, formerly L20-037; W-TIM-016) — While the look-ahead world has a ^future-event, a dead end in the look-ahead state itself is not a failure: initialize-failure-evaluation is not proposed, and finish-future-event advances time instead. A dead end below a selected operator that cannot apply is a failure even with an event pending, because waiting would not let it apply (L16-019).

*Rationale:* Waiting for a pending event is not a dead end.

*If violated:* n/a

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/task-operator/Impasse__State_No-Change/initialize-failure-evaluation.soar; agent-world/finish-future-event.soar

## L19 Goal completion and memory storage

Holds when goal completion or semantic-memory storage is in use.

### Desireds bookkeeping

**L19-001** (Library definition, library: agent-world, capacity: goal completion, status: Accepted, formerly W-DBK-016) — goal-completed is proposed at the top state (worst, indifferent, and better than every task operator) when the world is real and anchored and either the state has ^success or ^required-success &lt;desireds&gt;, the desireds have no ^next-desireds (last phase) and the state has no ^failure &lt;desireds&gt;; or the state's ^termination-desireds are achieved (L8-028); or its ^repeat-count is 0 (L8-029); or the state has ^failure &lt;desireds&gt; (then with ^result failure). With ^flags.run-mode environment-end it is rejected until the environment's end signal, and that signal proposes it too when the task has neither succeeded nor failed (L8-031). Only ^failure ends a task as failed: ^partial-failure, ^prohibit-failure, ^exhaustion-failure, ^no-evaluation and ^lose are look-ahead outcomes and have no effect on a real state. The operator carries ^completed-desireds (the desireds or the termination desireds), and ^ending termination or repeat-count for those two cases (environment when the environment's signal ends the task). In an operator-implementation substate the same success conditions (the last phase only after a phase change) propose implementation-completed, which marks the superstate ^completed-operator &lt;op&gt;; the superstate then rejects that operator.

*Rationale:* Ends a task in the real world.

*Library rules:* agent-world\*propose\*goal-completed, \*goal-completed\*termination, \*goal-completed\*repeat-count, \*goal-completed\*failure; agent-world\*compare\*goal-completed\*task-operator; agent-world/generic-operator/implementation-completed.soar

*See:* related L8-028, L8-029; L19-007; L3-093

*Source:* agent-world/goal-completed.soar; agent-world/generic-operator/implementation-completed.soar

**L19-002** (Library definition, library: agent-world, object-world, capacity: goal completion, smem storage, status: Accepted, formerly W-DBK-017) — When goal-completed is selected: with ^flags.agent-mode testing agent-world outputs ^report-test-result.result success, or failure when the operator has ^result failure (an ongoing agent whose goal failed, L8-031, L19-001). With ^flags.smem-store true, object-world's own application rules for goal-completed store the scene and the smem-storage-structure in semantic memory (L19-008, L19-009, L6-016).

*Library rules:* agent-world\*apply\*goal-completed\*report-test-result, \*report-test-result\*failure; object-world\*apply\*goal-completed\*store-smem\*

*Source:* agent-world/goal-completed.soar:agent-world\*apply\*goal-completed\*log\*achievement, \*report-test-result, \*store-smem\*

**L19-003** (Library definition, library: agent-world, capacity: goal completion, status: Accepted, formerly W-DBK-018) — goal-completed is implemented in a substate by clean-up-topstate (best, indifferent). With ^flags.desireds-source language it removes the completed desireds from the top state; it marks the interaction's top segment satisfied when its satisfaction is achieved-desireds, and removes the task-goal learning events and all executed-action and failed-action events.

*Library rules:* agent-world\*propose\*goal-completed\*clean-up-topstate, agent-world\*apply\*goal-completed\*clean-up-topstate\*

*Source:* agent-world/goal-completed/clean-up-topstate.soar

**L19-004** (Library definition, library: agent-world, capacity: goal completion, status: Accepted, formerly W-DBK-019) — With ^flags.desireds-source elaboration the agent has no next task, so goal-completed halts the run in both run modes (L8-031): the last step of clean-up-topstate halts when the run is single-task or the desireds come from elaboration.

*Library rules:* agent-world\*apply\*goal-completed\*clean-up-topstate\*halt\*desireds-elaboration (v2.49; before: agent-world\*apply\*goal-completed\*interrupt, an interrupt on the wait under goal-completed)

*Source:* agent-world/goal-completed/clean-up-topstate.soar:agent-world\*apply\*goal-completed\*clean-up-topstate\*halt\*desireds-elaboration

**L19-007** (Library definition, library: agent-world, capacity: goal completion, status: Accepted) — Stuck detection. A real state (^real true) is stuck when it has a state no-change impasse, its ^desireds are not achieved (or it is an operator substate with no ^desireds, as for an operator that is not a task operator), no command is on the output-link (a command whose ^status is one of the output map's error statuses does not count: it is finished; nor does an attribute that the top state names as ^standing-output, such as Thor-Soar's agent-version), its world has no ^future-event, and this has lasted ^flags.stuck-wait-limit decisions (default 10): while the conditions hold, the no-change substate selects stuck-wait in place of wait, and each stuck-wait adds one to its ^stuck-count. At the limit the library selects declare-stuck in the no-change substate. When the stuck state is an operator substate, declare-stuck marks the substate ^failure &lt;its desireds&gt; (^failure stuck when it has no ^desireds), and fail-subgoal (L17-003) adds a ^failed-operator record (L10-019, ^reason failure) for the operator that the substate implements; that operator, and only that operator, is rejected in the state above until the world changes (L10-019), which then selects another operator if it has one, and becomes stuck in turn if it has none. The task does not fail. When the stuck state is the top state, declare-stuck marks it ^stuck &lt;desireds&gt;, the top-state operator fail-task then marks it ^failure &lt;desireds&gt;, and goal-completed ends the task with ^result failure (L19-001, L8-031). Look-ahead states are never declared stuck; selection-world evaluates them. With ^flags.run-mode environment-end the top state is not declared stuck either: the environment ends the task (L8-031).

*Rationale:* A task that runs out of operators must end through goal-completed like every other task. Rejecting only the operator of the stuck subgoal lets each level above try another way before the task fails.

*If violated:* An agent with no operator left waits without end, and a test run reports no result.

*Example:*

```
(<f> ^operator-name put-in ^argument1 Pan49 ^argument2 Potato55 ^reason stuck)
```

*Task supplies:* no

*Library rules:* agent-world/Impasse__State_No-Change/declare-stuck.soar: agent-world\*elaborate\*state-no-change\*stuck-candidate\*operator-substate, \*operator-substate\*no-desireds, \*top-state, \*stuck-count; agent-world\*propose\*stuck-wait, agent-world\*apply\*stuck-wait; agent-world\*propose\*declare-stuck\*operator-substate, \*top-state; agent-world\*apply\*declare-stuck\*operator-substate, \*operator-substate\*no-desireds, \*top-state; agent-world\*elaborate\*operator-substate\*failed\*no-desireds; fail-subgoal (L17-003); agent-world\*propose\*fail-task, agent-world\*apply\*fail-task

*See:* related L10-019; L19-001; L8-031; L3-025; L6-007; L17-003

*Source:* JL, 1 Dec 2026 (review of agent-world); Proposals/Proposal-Output-Errors-and-Task-Failure.docx

### Search control

**L19-005** (Library definition, library: agent-world, capacity: smem storage, status: Accepted, formerly W-SCT-009) — An operator named smem-query is better than every task operator.

*Rationale:* Retrieve knowledge before acting.

*Library rules:* agent-world\*compare\*task-operator-smem-query

*Source:* agent-world/elaborations/search-control.soar:agent-world\*compare\*task-operator-smem-query

### Other

**L19-006** (Library definition, library: object-world, capacity: smem storage, status: Accepted, formerly W-OTH-003) — object-world cleans the smem command link: a ^retrieve or ^query command is removed once ^smem.result has success or failure, and a ^store &lt;id&gt; once ^result.success &lt;id&gt; appears. It never changes the ^result structure.

*Rationale:* Lets the next command be issued without per-task cleanup.

*Library rules:* object-world\*elaborate\*smem\*clean-up\*retrieve, \*query, \*store

*Source:* object-world/elaborations/smem.soar:object-world\*elaborate\*smem\*clean-up\*retrieve, \*query, \*store

**L19-008** (Library definition, library: object-world, capacity: smem storage, status: Accepted, formerly W-OTH-005; L20-039) — With ^flags.smem-store true (L12-008), every top-state scene object and every relation object on the scene (any relation; an attribute of the scene whose value has an ^argument1 that is a scene object) is stored in smem once during the run (marked ^smem-stored true), and every identifier child of a stored structure is stored recursively except via ^duplicate-of, ^info, ^future-event, ^derived-from-input, ^percept-handle and ^percept-id. At goal-completed the scene itself is stored, and so everything under it.

*Rationale:* Builds a semantic memory of the environment for later retrieval.

*Library rules:* object-world\*elaborate\*smem-store-object, object-world\*elaborate\*smem-store-object\*in-location\*first-time, object-world\*elaborate\*store-scene\*smem\*recur

*Source:* object-world/elaborations/smem-store-object.soar, smem-store-in.soar, smem-store-scene.soar:object-world\*elaborate\*store-scene\*smem\*recur

**L19-009** (Library definition, library: agent-world, object-world, capacity: goal completion, smem storage, status: Accepted, formerly W-OTH-006; L20-040) — goal-completed's smem storage needs smem enabled and ^smem-storage-structure.initial-in-relations on the top state (initialize-agent-world creates it); with ^flags.explore false the scene's ^in relations are added to it.

*Source:* object-world/goal-completed.soar:object-world\*apply\*goal-completed\*store-smem\*; object-world/initialize-agent-world.soar

## L20 Thor-Soar

Applies only to Thor-Soar (the Thor-specific sheet).

### Flags and constants

**L20-001** (Requirement, library: thor-soar, status: Accepted, formerly W-FLG-007) — ^constants holds values used in reasoning, not switches. thor-soar builds it on every state whose problem space is thor-world, so that chunks need fewer conditions. Times are in ms: ^action-time, ^complex-action-time, ^move-time, ^food-cook-time (one value per food class), ^brew-time, ^dishwasher-time. Class maps and sets: ^transformations (sliced class -&gt; source class), ^break-transformations (broken class -&gt; source class), ^background-class, ^unexplored-class, ^surface-class (L20-052). Goals: ^desired-object-states, ^desired-orderings.

*Rationale:* Separate parameters from processing switches.

*Task supplies:* yes

*Library rules:* thor-soar/elaborations/constants.soar

*English form:* Durations and orderings: &lt;action&gt; takes &lt;time&gt;; &lt;food&gt; cooks in &lt;time&gt;; ...; slicing &lt;class&gt; gives &lt;sliced class&gt;; goals are achieved in the order &lt;order&gt;.

*Domain rationale:* Domain facts the agent reasons with, kept apart from settings.

*See:* related L20-052; L13-027

*Source:* Thor-Soar Agent Documentation (thor.txt) "Constants"

**L20-002** (Choice, library: thor-soar, status: Accepted, formerly W-FLG-008) — Thor flags also include clean-up-on-success, desireds-source, desired-selection, mea-operator-selection (always true: thor-soar has no forward-search proposals since library v2.66), cost-metric and close-doors-desired (default true: add a desired that every container opened during the task is closed, through add-close-doors-desired, L8-003).

*Rationale:* Experiment configuration.

*Task supplies:* yes

*English form:* Settings: &lt;clean up after success: yes | no&gt;; &lt;close the doors opened during the task: yes | no&gt;; ...

*Domain rationale:* Experiment settings, not facts about the kitchen.

*See:* related L20-053; L20-054

*Source:* Thor-Soar Agent Documentation (thor.txt) "Flags"

**L20-052** (Requirement, library: thor-soar, status: Accepted) — Thor's class sets (L7-031) are in ^constants: ^transformations (sliced class -&gt; unsliced class; also the set of sliced classes), ^background-class floor (never attended, located, approached or treated as a surface or receptacle), ^unexplored-class soapbottle houseplant floor (skipped by explore-new-class and visit-all-objects), ^surface-class countertop shelf stoveburner sink sinkbasin plate.

*Rationale:* One place for each set.

*Example:* -{(&lt;object&gt; ^class &lt;c&gt;) (&lt;ets&gt; ^constants.background-class &lt;c&gt;)}

*Task supplies:* yes

*Library rules:* thor-soar\*elaborate\*state\*constants\*problem-space; read by attended-objects.soar, sliced.soar, on-location.soar, surface.soar, open-closed.soar, go-to.soar, explore-new-class.soar, visit-all-objects.soar

*English form:* Slicing &lt;class&gt; gives &lt;sliced class&gt;; &lt;class&gt; is never a task object (the floor); &lt;classes&gt; are not explored; &lt;classes&gt; are surfaces.

*Domain rationale:* Class facts stated once, as data.

*See:* related L7-031; L20-001

*Source:* JL, 4 Dec 2026 (Thor-Soar conventions analysis; project doc claude/thor-soar-conventions-analysis-2026-12-04.md)

**L20-053** (Choice, library: thor-soar, status: Accepted) — ^flags.task-search-control (default true) switches on Thor-Soar's hand-written search control for its task operators: four elaborations that give a proposed operator ^expected-distance from the agent's pose to its target (real state only), and 16 comparisons that use reachability, distance and order between particular operators (put-on, put-in, dirty-object, cook-microwave, cook-stove, open-container, toast, close-container). With false, these 20 rules do not fire and selection among task operators is left to the libraries' search control and look-ahead. The flag is for testing and comparisons. The rules that keep the selected operator (thor-soar\*compare\*maintain-selected-op\*over-desired-ordering and \*look-ahead, thor-soar\*elaborate\*preferred-maintain\*selected-op) do not test it.

*Rationale:* Keeps search control that is not derived from the problem space apart from it and switchable, so runs with and without it can be compared (L9-004).

*If violated:* task search control that cannot be switched off, or that is mistaken for part of the problem space

*Example:*

```
(<s> ^operator <o1> + ^flags.task-search-control true) ... --> (<s> ^operator <o1> > <o2>)
```

*Task supplies:* no (thor-soar)

*Library rules:* thor-soar elaborations/search-control.soar (compute-distances, 4); compare rules in put-on (4), put-in (2), dirty-object (2), close-container (4), cook-microwave, cook-stove, open-container, toast; default set in elaborations/flags-initialization.soar

*English form:*

```
(search-control section) Thor-Soar's own preferences among actions: prefer targets within reach and nearer to the agent; ... (the rules gated by this flag).
```

*Domain rationale:* Search control is kept apart from the task so it can be switched off and compared.

*See:* related L20-002; L9-004

*Source:* thor-soar rules (4 Dec 2026, English-generation pilot finding 2); JL, 4 Dec 2026

**L20-054** (Choice, library: thor-soar, status: Accepted) — ^flags.view-frustum says whether the agent sees only what is in its field of view. Thor-Soar sets it from ^io.input-link.view-frustum, which the connector takes from its configuration (use_frustum_culling); without that input it is false. false: every object of the scene is perceived, so the agent goes straight to an object (go-to ...\*mea) and can visit all objects (visit-all-objects). true: an object not in view must be looked for, so scan-room and the frustum go-to proposals (one from memory, after look-at) are used, closed receptacles are searched, because the connector does not list what is in them (L20-059), and in- and on-relations are kept for objects out of view (in-container frustum elaborations; put-in, break-object, broken-egg, on-location and reachability rules that differ by the flag).

*Rationale:* One agent for both a fully and a partly observable kitchen; the flag selects the rules that depend on observability.

*If violated:* with view-frustum true the agent assumes it knows objects it cannot see, or with false it searches for objects it already perceives

*Example:*

```
(state <s> ^flags.view-frustum true ...) --> scan-room proposed for an object of unknown location
```

*Task supplies:* no (thor-soar; set by the experiment)

*Library rules:* thor-soar\*elaborate\*init-thor-soar\*flags\*view-frustum\*from\*input-link, \*view-frustum\*default (elaborations/flags-initialization.soar); rules that test the flag are in go-to, visit-all-objects, scan-room, put-in, break-object, finish-broken-egg, search-closed-receptacles, find-object/clear-searched, find-object/clear-searched-hidden, scene-creation, scene-update, update-scene-smem-object-visible, elaborations/in-container, elaborations/on-location and elaborations/reachable

*English form:* The agent &lt;sees everything in the kitchen | sees only what is in view and must look for the rest&gt;.

*Domain rationale:* Observability decides whether the agent must search for objects.

*See:* related L20-002

*Source:* thor-soar rules (4 Dec 2026, English-generation pilot finding 2); JL, 4 Dec 2026

**L20-059** (Requirement, library: thor-soar, status: Accepted) — With the view frustum on (use_frustum_culling in the connector's configuration, reported as ^io.input-link.view-frustum and copied to ^flags.view-frustum), the connector does not list the contents of a closed container (^contains-object-handle), and the agent opens containers to find what is inside. No separate flag says that contents are hidden. The scene keeps what a container listed while it was open; a closed container that lists nothing is not known to be empty.

*Rationale:* A real robot cannot see into a closed container; THOR metadata reports contained objects whether or not they are visible. Hiding them in the connector keeps the agent's rules free of information that they would have to ignore.

*If violated:* The agent knows where unseen objects are without searching (contents reported), or never opens a container to look for an object stored in it (search rules not enabled; get-carrot-in-fridge fails).

*Task supplies:* no (set by the connector's configuration)

*Library rules:* thor-soar elaborations/flags-initialization.soar (^view-frustum from the input-link, default false); search-closed-receptacles.soar; update-scene-smem-object-visible.soar

*See:* related L20-054

*Source:* THOR-Soar docs/Soar Conventions-1-20-2024.docx section 5 (THOR-Soar PR 33, 18 Dec 2026); drafted 28 Dec 2026

### World/state

**L20-004** (Requirement, library: thor-soar, capacity: attention (attend/remove), status: Accepted, formerly W-WLD-019) — Which handles to attend is task knowledge. In Thor: the objects named in desireds (^object, ^holding-object, the arguments of ^in, ^on and ^stored, completed-task arguments, and objects derived from a desired object); the tools a desired kind needs (microwave, stove knobs and burners, oven, toaster and pan for cooking; coffee machine; knife for slicing; garbage can for discarding; dishwasher; sink basin and faucet for cleaning; reachable surfaces to empty the hand); slices when a sliced object is wanted; scene objects of the classes in an unanchored world (grounding candidates); the container of an attended object (^contains-object-handle); the container, surface or controller of every world object (its ^in, ^on and ^controlled-by relations on the scene); and the held object. The floor is never attended.

*Rationale:* Attention is domain-specific.

*If violated:* needed objects missing from world

*Task supplies:* yes

*English form:* The agent attends to the objects named in its goals and the tools each kind of goal needs: &lt;tools per goal kind&gt;.

*Domain rationale:* The agent reasons only about the objects relevant to its goals.

*Source:* Thor-Soar Agent Documentation (thor.txt) 'Attends.attend' (elaborations/attend-objects in Thor)

**L20-005** (Library definition, library: thor-soar, capacity: selection-world, status: Accepted, formerly W-WLD-020) — Of the world's ^self, the world copy copies only ^mobile. A full copy of ^self is planned (L7-046).

*Rationale:* Only those self properties matter in look-ahead.

*See:* related L7-015; L7-046

*Source:* selection-world/.../elaborations.soar:selection-world\*elaborate\*evaluate-operator\*default-state-copy-self, \*self\*io\*pose, \*self\*pose

**L20-060** (Requirement, library: thor-soar, status: Accepted) — thor-soar\*elaborate\*update-scene-object-visible\*remove-changed-feature (and its variants) removes any scene-object attribute that the input-link object lacks, unless it is on the rule's list of internal attributes. ^contains-object-handle has a variant of its own: with the view frustum on, a closed container keeps what it listed while it was open (L20-059). Every attribute the agent adds to a scene object itself (a search mark, ^looked-at, ^memory-reach-failed, ^approached-for-action ...) is added to that list in every variant of the rule.

*Rationale:* The rule keeps perceived features in step with input; it cannot tell an internal mark from a stale perceived one.

*If violated:* The mark disappears on the next input cycle and the behavior that depends on it repeats forever.

*Task supplies:* yes

*Library rules:* thor-soar update-scene-smem-object-visible.soar

*See:* related L12-010; L13-032

*Source:* THOR-Soar docs/Soar Conventions-1-20-2024.docx section 5 (THOR-Soar PR 33, 18 Dec 2026); drafted 28 Dec 2026

**L20-062** (Library definition, library: thor-soar, status: Accepted) — Re-identification mode (input-link ^reidentify-objects true, set by the connector): perception gives an object a new handle each time it comes back into view. The scene object keeps a permanent ^object-handle and records the current ^percept-handle; a new percept is bound to the nearest unbound scene object of the same class within a distance threshold (0.15 m fixed, 0.6 m openable, 0.5 m graspable), otherwise it becomes a new scene object. The agent sends its handle map on the output-link. Rules that join input-link and scene objects by handle cover both modes, some of them through \*reidentify variants.

*Rationale:* A real vision system does not give stable identities; the agent must track objects itself.

*If violated:* Without the mode, handles come from the simulator's ground truth and the identity problem is hidden.

*Library rules:* reidentify-objects.soar and the \*reidentify rules in smem-copy-retrieved-in.soar and remove-destroyed-object.soar. In the library since v2.53 (container matching changed in v2.54), behind ^flags.reidentify-objects (default false). Reachability and scene updates use one rule for both modes, not \*reidentify copies.

*See:* related L12-001; L12-010

*Source:* THOR-Soar docs/Soar Conventions-1-20-2024.docx section 5 (THOR-Soar PR 33, 18 Dec 2026); drafted 28 Dec 2026

### Objects

**L20-006** (Requirement, library: thor-soar, status: Accepted, formerly W-OBJ-005) — Object capability properties (activatable, breakable, cookable, cooks, dirtyable, fillable, graspable, openable, receptacle, sliceable) are tested as true; state properties (activated, broken, dirty, open, reachable, sliced, cook-state raw/cooked/burnt, fill-amount empty/full, liquid-contents water/coffee/wine) hold the current value.

*Rationale:* Thor's object vocabulary derived from input by task elaborations.

*Task supplies:* yes

*English form:* Objects can be &lt;capability&gt; (for example openable, graspable, cookable); their state is &lt;state property: values&gt; (for example open, dirty, cook-state raw / cooked / burnt).

*Domain rationale:* Capabilities say which actions apply; state properties change with actions.

*Source:* Thor-Soar Agent Documentation (thor.txt) "Objects.object"

**L20-007** (Requirement, library: thor-soar, status: Accepted, formerly W-OBJ-006) — Objects may also have ^class, ^type (location/container), ^receptacle, ^material, ^mass, ^temperature, ^ms-remaining (ms an activated object stays on), ^derived-from-input (the link from a scene object to its input object, used only by the input-interpretation rules, L20-049) and ^duplicate-of (original in look-ahead).

*Rationale:* Descriptive object attributes.

*Task supplies:* yes

*English form:* Objects also have a class, a type (location or container), material, mass and temperature; a running appliance stays on for &lt;time&gt;.

*Domain rationale:* Further object facts the task may use.

*Source:* Thor-Soar Agent Documentation (thor.txt) "Objects.object"

**L20-045** (Requirement, library: thor-soar, status: Accepted) — Thor-Soar's type is its class (L7-029). Every world object with a ^class is also held in the set of its class, ^objects.&lt;class&gt;, beside ^objects.object, and so is every scene object, in ^scene.objects.&lt;class&gt;. The sets are elaborated from ^object (thor-soar\*elaborate\*world\*objects\*class-set, in the state that holds the world; thor-soar\*elaborate\*scene\*objects\*class-set, on the top state), because Thor objects enter and leave through ^object (scene copies, slicing, cracking, removal). The class "object" (the wildcard class of unanchored objects) has no set. A rule that needs an object of a known class finds it through the class set and leaves out the ^class test. Negated class tests, exclusions written with braces and class tests through a variable stay on ^object.

*Rationale:* A rule matches only objects of the class it needs. The scene is not a world, so the scene sets extend L7-029 to Thor's scene. Thor objects keep ^class and get no ^type, so the library's type-set rules do not apply to them.

*If violated:* A rule that tests ^objects.&lt;class&gt; through a variable attribute is unindexed (L7-029); a class set written by hand would go stale when objects are replaced

*Example:*

```
(<w> ^objects.egg <egg>)
(<ets> ^scene.objects.toaster <t>)
```

*Task supplies:* yes (Thor-Soar)

*Library rules:* thor-soar\*elaborate\*world\*objects\*class-set; thor-soar\*elaborate\*scene\*objects\*class-set (thor-soar/elaborations/class-sets.soar)

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*See:* related L7-029; L20-007

*Source:* JL, 30 Nov 2026 (Thor-Soar conversion, step 1)

### Desireds

**L20-046** (Library definition, library: thor-soar, status: Accepted) — Thor-specific desired kinds: ^stored, ^dishes-clean, ^clean-counters, ^close-doors, ^explore-receptacles and ^visited-all-objects. Each is pursued by its own Thor operator or attention rules and achieved by Thor achievement rules. They are not among the forms the look-ahead copy preserves (L8-016), so a task that uses them is not planned by look-ahead for that desired.

*Rationale:* Thor tasks that are procedures (store, clean the counters, close the doors, explore) rather than object states.

*If violated:* a look-ahead evaluation does not see these desireds

*Task supplies:* yes (thor-tasks)

*Library rules:* thor-soar achieved-desireds.soar (container\*stored, handle\*object\*dishes-clean ...); clean-counters, clean-dishwasher, explore-receptacles, visit-all-objects, close-doors

*English form:* Goals: &lt;objects&gt; are stored; the dishes are clean; the counters are clean; the doors are closed; the receptacles are explored; every object has been visited.

*Domain rationale:* Thor goal kinds that are procedures rather than object states.

*See:* related L8-016; L8-005

*Source:* JL, 30 Nov 2026 (Thor-Soar conversion, desireds item 3)

**L20-047** (Requirement, library: thor-soar, status: Accepted) — A goal that an object of class X be sliced is (&lt;d&gt; ^object &lt;o&gt;) (&lt;o&gt; ^object-handle &lt;h&gt; ^sliced true), with the world-context naming the unsliced class to find, (&lt;wc-o&gt; ^object-handle &lt;h&gt; ^class X ^anchored false). The desired never carries the sliced class (L8-005). The slicing proposals take the sliced class from ^constants.transformations (Xsliced -&gt; X). An unanchored X whose goal is ^sliced true may also anchor to an existing slice of X (class Xsliced), which is preferred to anchoring to a whole X and achieves the desired at once. A goal on a bread slice (toast) names breadsliced in the world-context, and the desired carries only its property (^cook-state cooked).

*Rationale:* One property per desired (L8-005). The world-context describes what can be found: before slicing no object of class Xsliced exists, so a world-context class Xsliced sent the agent looking for one (semantic-memory query for potatosliced failed).

*If violated:* the agent searches for a slice that does not exist yet; or slices a whole X when a slice already exists

*Example:*

```
(<o> ^object-handle |unanchored-potato-handle| ^sliced true)
(<wc> ^objects.object <p>) (<p> ^object-handle |unanchored-potato-handle| ^class potato ^anchored false)
```

*Task supplies:* yes (thor-tasks)

*Library rules:* thor-soar\*propose\*slice-object\*no-knife-yet\*mea, \*mea-b; thor-soar\*propose\*toast\*mea; thor-soar\*propose\*anchor-info-existing-object\*sliced-form; thor-soar\*compare\*anchor-info-existing-object\*sliced-form\*better

*English form:* Goal: a &lt;class&gt; is sliced (any &lt;class&gt;; an existing slice of one also counts).

*Domain rationale:* Slicing makes new objects; the goal is stated on the object to slice.

*See:* related L8-005; L8-010; L20-001

*Source:* JL, 30 Nov 2026 (Thor-Soar conversion, desireds item 1, option A)

### Task operators

**L20-010** (Requirement, library: thor-soar, status: Accepted, formerly W-TOP-020) — An operator may have several MEA proposal rules when it achieves different kinds of desireds (for example toggle on and off, or fill with a named liquid or any liquid).

*Rationale:* Different differences reduced by the same action.

*Task supplies:* yes

*English form:* &lt;Action&gt; can achieve several kinds of goal: &lt;kind 1&gt;; &lt;kind 2&gt; (for example fill with water, or with any liquid).

*Domain rationale:* One action may serve different goals.

*Source:* Thor-Soar Agent Documentation (thor.txt) "Task Operator Rules", Fill-object, Toggle-object

**L20-011** (Requirement, library: thor-soar, status: Accepted, formerly W-TOP-021) — A task-action operator has no operator-implementation substate. An operator that needs special external handling (go-to) omits ^action-handle, or is excluded by name from the generic rules, and supplies its own external application rules (L20-043).

*Rationale:* The generic rules only cover the action-handle/argument scheme.

*If violated:* the generic and custom rules both issue commands, or none do

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*Source:* Thor-Soar Agent Documentation (thor.txt) 'Go-to', 'Break'; agent-world/elaborations/external-operator-application.soar header comment ('Will not work for operators not in the constant-map')

**L20-012** (Library definition, library: thor-soar, status: Accepted, formerly W-TOP-022) — Thor-Soar's task operators (proposed with ^task-operator true): actions: break-object, clean-object, close-container, dirty-object, empty-object, fill-object, get-object, go-to, look-at, open-container, put-in, put-on, slice-object, turn-on, turn-off; composite cooking operators (L20-013): cook-microwave, cook-stove, make-coffee, toast; complex actions (timed with ^constants.complex-action-time): clean-dishwasher, discard, store; navigation and search: drive, turn, turn-90, turn-180, turn-270, turn-360 (named for their angle, which overrides L2-007), look, search-closed-receptacles, search-open-surfaces (L20-058), visit-all-objects; exploration: explore-new-class, explore-receptacles, explore-test-action-success-undo; grounding in look-ahead: assume-successful-grounding (proposed by object-world, L13-016). toggle-object, named in thor.txt, does not exist.

*Rationale:* Defines the innate Thor action vocabulary.

*Task supplies:* yes

*English form:* The actions are: &lt;actions&gt;; composite cooking actions: &lt;list&gt;; complex actions: &lt;list&gt;; navigation and search: &lt;list&gt;; exploration: &lt;list&gt;.

*Domain rationale:* The agent's action vocabulary.

*See:* related L2-007 (this row overrides it for the turns)

*Source:* Thor-Soar Agent Documentation (thor.txt) 'Innate Task-Action Operators'; thor-soar/\*.soar (operators proposed with ^task-operator true, library v2.45 candidate)

**L20-048** (Library definition, library: thor-soar, status: Accepted) — How long a machine runs after turn-on is not part of any desired or operator argument. Elaborations on a proposed turn-on give it ^duration from what the machine holds and the top state's ^constants: a microwave or toaster, the food-cook-time of the cookable object in it; a stove knob, the food-cook-time of the food on its burner or in a pan on it; a coffee machine, the brew-time; a dishwasher, the dishwasher-time. The future-event applications read ^duration. A composite operator's effect desired is (&lt;o&gt; ^object-handle &lt;machine&gt; ^activated true) alone. Every turn-on is sent as (&lt;p&gt; ^name turn-on ^argument1 &lt;handle&gt;), with ^argument2 &lt;duration&gt; when the operator has a ^duration (L20-043). Exception (overrides L8-005 for this case): a time that an instruction states ("turn on the microwave for 40 seconds") is obeyed. The desired of the taught or commanded action then has ^event-time &lt;duration&gt; beside ^activated true, and the turn-on gets its ^duration from there instead of from the elaborations above. Without a stated time, no desired has ^event-time.

*Rationale:* One property per desired (L8-005); the run time is knowledge about the machine and its contents, found where it is needed rather than passed from the composite operator through its effect desired and the turn-on proposal. The environment ignores a time on the turn-on command (the connector toggles the object on; cooking time is simulated by the connector).

*If violated:* a duration carried in a desired is a second goal property; a turn-on in a substate without ^constants finds no time

*Task supplies:* no

*Library rules:* thor-soar\*elaborate\*operator\*turn-on\*duration\*cook, \*stove\*direct, \*stove\*indirect, \*coffee, \*dishwasher; propose\*turn-on\*mea; thor-soar\*apply\*turn-on\*future-event\*microwave\*toaster, \*stove\*direct, \*stove\*indirect, \*coffee, \*dishwasher; thor-soar\*elaborate\*operator\*turn-on\*duration\*requested

*See:* related L20-013; L8-005; L20-032; L20-043

*Source:* JL, 30 Nov 2026 (Thor-Soar conversion, desireds item 2)

**L20-063** (Library definition, library: thor-soar, status: Accepted) — Approach before acting. Before open or close, the agent walks up to the object unless the input-link says it is well positioned for it (^well-positioned true: in front of its usable side, object in view); being within reach is not enough. An object without ^well-positioned (for example one retrieved from memory) is not gated. If an approach fails, go-to retries once with the other planner (approach by object or by bounding box).

*Rationale:* From the side of a fridge the agent cannot see inside once it is open, so it cannot perceive what it opened the fridge to find.

*If violated:* The agent opens a container it cannot see into and never finds the object inside.

*Library rules:* approach-before-acting.soar; go-to.soar: thor-soar\*apply\*go-to\*approach-error\*retry-with-bbox, thor-soar\*apply\*go-to\*approach-bbox-error\*retry-with-object, thor-soar\*elaborate\*go-to\*clear\*approach-retried. In the library since v2.53.

*See:* related L20-043

*Source:* THOR-Soar docs/Soar Conventions-1-20-2024.docx section 5 (THOR-Soar PR 33, 18 Dec 2026); drafted 28 Dec 2026

### Composite operators

**L20-013** (Library definition, library: thor-soar, status: Accepted, formerly W-COP-008) — For the current cCTOs (cook-microwave, toast, make-coffee, cook-stove) the effect desired is that the machine is ^activated true, achieved by the single implementation operator turn-on.

*Task supplies:* yes

*English form:* Cooking with &lt;machine&gt; is done by putting the food in or on it and turning it on.

*Domain rationale:* Each cooking action ends by turning the machine on.

*Source:* Thor-Soar Agent Documentation (thor.txt) 'cCTO'

### Non-task operators

**L20-015** (Choice, library: thor-soar, capacity: goal completion, status: Accepted, formerly W-NOP-006) — With ^flags.clean-up-on-success true, after the desireds succeed create-object-state-desired creates new desireds from ^constants.desired-object-states (close open containers, deactivate objects except lights).

*Rationale:* Tidy world after tasks.

*Task supplies:* yes

*Library rules:* goal-completed (outside A1)

*English form:* After the task succeeds, clean up: close open containers and turn off what is on (except lights).

*Domain rationale:* An optional final stage of every task.

*Source:* Thor-Soar Agent Documentation (thor.txt) "Create-object-state-desired", "Constants", "Flags"

### Search control

**L20-016** (Library definition, library: thor-soar, capacity: grounding, status: Accepted, formerly W-SCT-010) — While a find-object is proposed, most other task operators without ^argument2 are rejected (except slice-object, toast, turn-off, find-object-direct), unless a failed-grounding desired exists; while world ^info.unanchored-object names a handle, all non-grounding operators are rejected in favour of a find-object for that handle.

*Rationale:* Forces grounding before acting.

*Source:* thor-soar/find-object.soar:thor-soar\*compare\*find-object\*worse2 (### BUG); object-world/find-object.soar:object-world\*compare\*find-object\*reject-other

**L20-017** (Requirement, library: thor-soar, capacity: grounding, status: Accepted, formerly W-SCT-011) — Thor's search control for find-object-direct (the library has only L13-021): all other operators are worse (select immediately); candidates with the same argument2 are indifferent; reachable, accessible and (in the real world) nearer candidates are better, the distance computed from ^external-top-state.scene.self.pose (L20-049).

*Library rules:* thor-soar\*compare\*find-object-direct\*anchored-reachable, \*accessible, \*distance; thor-soar\*elaborate\*compute-distances\*find-object-direct

*See:* related L13-021

*Source:* object-world/find-object-direct.soar:object-world\*compare\*find-object-direct\*smem-query; thor-soar/find-object-direct.soar

**L20-051** (Library definition, library: thor-soar, status: Accepted) — Keep the operator in progress. A selected task operator gets a best preference (thor-soar\*elaborate\*preferred-maintain\*selected-op). While a task operator is selected, a competing task operator whose super-desired has a lower selection value is rejected (thor-soar\*compare\*maintain-selected-op\*over-desired-ordering). In look-ahead (^real false), every other task operator is rejected while a task operator is selected (thor-soar\*compare\*maintain-selected-op\*look-ahead). All three are :i-support.

*Rationale:* A desired that the selected operator's own subgoal undoes (the knife put down to close a drawer) otherwise takes over and the agent loops.

*If violated:* Loops: the knife picked up and put down again; mug-on-plate-make-coffee 3,054 decisions instead of 85.

*Library rules:* thor-soar/elaborations/search-control.soar

*See:* related L15-001; L20-016

*Source:* JL, 3 Dec 2026; JL, 4 Dec 2026 (Thor-Soar conventions analysis; project doc claude/thor-soar-conventions-analysis-2026-12-04.md)

### Operator application (internal/external)

**L20-021** (Library definition, library: thor-soar, status: Accepted, formerly W-APP-012) — An operator with ^argument-count 3 is sent with two arguments. When ^argument1 and ^argument3 have handles and ^argument2 has none, argument1 (its handle) and argument2 are sent and argument3 is dropped; cook-microwave, make-coffee and toast are excluded by name. When only ^argument3 has no handle, it is a look-ahead object and arguments 1 and 2 are sent (L20-057).

*Rationale:* Special case for turning on the microwave.

*Library rules:* thor-soar\*apply\*operator\*external\*perform-action\*argument3\*no-handle2 (moved from agent-world in v2.47)

*Source:* thor-soar/external-operator-application.soar:thor-soar\*apply\*operator\*external\*perform-action\*argument3\*no-handle2 (marked ## BUG)

**L20-022** (Requirement, library: thor-soar, capacity: iterative deepening, status: Accepted, formerly W-APP-013) — The task (or the Thor rules) supplies the look-ahead application of task operators. The search only adds depth bookkeeping to an application that tests ^operator.pre-conditions-satisfied true.

*Rationale:* agent-world has only external application rules; the internal ones are 'in thor-soar for now'.

*If violated:* look-ahead never changes the world; evaluations never succeed

*Task supplies:* yes

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*Source:* selection-world/Impasse__Operator_Tie/evaluate-operator/task-operator.soar comment 'See in files in thor-soar for now. Tied to internal operator application rules'

**L20-057** (Library definition, library: thor-soar, status: Accepted) — A Thor-Soar action operator may carry an argument that exists only for look-ahead: an object with no ^object-handle that the internal application builds (the cracked egg that break-object makes on ^argument3). It counts in ^argument-count (L9-010) but is not output: an action with ^argument-count 3 whose ^argument1 and ^argument2 have handles and whose ^argument3 has none is output as perform-action with argument1 and argument2 only. An exception to L10-004 for Thor-Soar.

*Rationale:* The internal and external applications share one operator; the look-ahead object needs an argument slot so the internal rules can build it, and AI2-THOR's actions take object handles only.

*If violated:* With the look-ahead object not counted, worldcheck reports W-TOP-013 (L9-010); with it counted and no output rule, no command is written and the operator is reselected until the decision limit (the four egg-breaking tasks).

*Example:*

```
(<o> ^name break-object ^action-handle break ^argument1 <egg> ^argument2 <broken> ^argument3 <cracked> ^argument-count 3) with (<egg> ^object-handle Egg36) (<broken> ^object-handle |Egg36-broken|) and <cracked> without a handle gives (<perform> ^name break ^argument1 Egg36 ^argument2 |Egg36-broken|)
```

*Task supplies:* no

*Library rules:* thor-soar\*apply\*operator\*external\*perform-action\*argument3\*no-handle3

*English form:*

```
(no English: the action interface of the environment gives it)
```

*Domain rationale:* Which arguments an environment action takes is part of the environment interface.

*See:* related L10-004; L9-010; L9-004; L14-007

*Source:* JL decision, 8 Dec 2026 (W-TOP-013 on the break-object egg proposals; library v2.51)

### Output and events

**L20-042** (Requirement, library: thor-soar, status: Accepted, formerly L10-012; W-OUT-003) — In Thor-Soar, the real-world output of a task-action operator is (&lt;output-link&gt; ^perform-action &lt;p&gt;) (&lt;p&gt; ^name &lt;action-handle&gt; ^argument1 &lt;handle&gt; [^argument2 &lt;handle&gt;]), with ^status success or error reported on it; an error also carries ^error-info (a message) and ^error-source AI2-THOR. Thor-Soar declares this as its output map with ^rules environment and writes the commands with its own rules (thor-soar/external-operator-application.soar, moved from agent-world in v2.47). The form is specific to Thor-Soar; it is also the library's default map, so agents that declare no map keep it (L10-018).

*Rationale:* Generic rules translate the uniform operator structure into the environment command.

*Example:*

```
(<ol> ^perform-action <p>) (<p> ^name put-in ^argument1 Apple1 ^argument2 Fridge40)
```

*Library rules:* thor-soar\*elaborate\*top-state\*environment-output-map; thor-soar\*apply\*operator\*external\*perform-action\*argument0..3 (+ variants)

*See:* related L10-018; L10-002

*Source:* agent-world/elaborations/external-operator-application.soar; Thor-Soar Agent Documentation (thor.txt) 'Innate Task-Action Operators' (generic operator-independent rules)

**L20-043** (Library definition, library: thor-soar, status: Accepted) — Thor-Soar commands that do not follow the generic form (L10-002, L20-042), each with its own external application rule: go-to has no ^action-handle and sends approach (^object &lt;handle&gt;) when the object is in view or in a container, and approach-bbox (^x ^y ^z ^size-x ^size-y ^size-z) when it is not in view; look-at sends look-at-point (^object &lt;handle&gt; and the point); turn-off sends ^argument1 only; turn-on sends ^argument1 and, when the operator has a ^duration, the run time as ^argument2 (L20-048); a two-argument operator whose arguments have no ^object-handle (turn: direction, degrees) sends them in the operator's order.

*Rationale:* The Thor interface needs commands that the generic rules cannot build from the operator's arguments (positions, bounding boxes, timed events).

*If violated:* The generic rule and the special rule both fire, or the command is malformed and Thor reports error or failure.

*Library rules:* thor-soar/go-to.soar: thor-soar\*apply\*go-to\*external\*in-view, \*in-view\*false, \*in-container; thor-soar/external-operator-application.soar: thor-soar\*apply\*operator\*external\*argument1\*look-at, \*look-at\*support, thor-soar\*elaborate\*operator\*external\*argument1\*look-at2, thor-soar\*apply\*operator\*external\*perform-action\*argument1\*turn-on, \*argument1\*turn-on\*duration, \*argument1\*turn-off, thor-soar\*apply\*operator\*external\*argument2\*no-handle1\*no-handle2

*See:* related L10-002, L20-042

### Look-ahead / evaluation

**L20-024** (Library definition, library: thor-soar, capacity: look-ahead (agent-world), status: Accepted, formerly W-LAH-037) — The Thor problem space turns off the classic selection-space copying (^default-state-copy no ^default-operator-copy no ^default-desired-copy no ^dont-copy top-state): dedicated rules copy the world and the desireds.

*Rationale:* Custom deep copy of world/desireds.

*If violated:* default copy shares world objects with real state

*Task supplies:* yes

*Library rules:* selection-world (outside A1)

*English form:*

```
(no English: the generator writes this)
```

*Domain rationale:* Representation convention; no domain content.

*Source:* Thor-Soar Agent Documentation (thor.txt) "Problem-space" (P508 example)

### Grounding

**L20-026** (Requirement, library: thor-soar, capacity: grounding, status: Accepted, formerly W-GRD-011) — Thor grounds stove knobs and burners only in pairs: it names them with ^grounding-paired-class (L13-015), so they are excluded from class-only grounding and grounded together through an existing world ^controlled-by relation.

*Source:* object-world/find-object-direct.soar:\*controlled-by

**L20-028** (Library definition, library: thor-soar, capacity: grounding, status: Accepted, formerly W-GRD-013) — Thor's part of assume-successful-grounding (the operator and the placeholder are object-world's, L13-016): Thor adds the placeholder's properties (reachable, accessible, openable, open, temperature room-temp) and builds its own placeholder for slices (classes in ^constants.transformations, listed as ^grounding-task-placeholder-class).

*Rationale:* Lets planning continue with an assumed grounding.

*Library rules:* thor-soar\*apply\*assume-successful-grounding\*placeholder-properties, \*sliced; thor-soar\*elaborate\*grounding-task-placeholder-class

*See:* related L13-016; L13-020

*Source:* thor-soar/find-object/assume-successful-grounding.soar

**L20-029** (Library definition, library: thor-soar, capacity: selection-world, status: Accepted, formerly W-GRD-014) — An evaluation with ^symbolic-value failed-grounding and ^failed-grounding-info &lt;info&gt; adds a new ^desired (with ^info &lt;info&gt;) to the original task desireds and marks it ^preferred-desired. The rule is object-world's (L14-067).

*Rationale:* A failed grounding becomes a sub-goal (e.g. explore closed receptacles).

*Source:* selection-world/Impasse__Operator_Tie/elaborations.soar:object-world\*elaborate\*selection\*failed-grounding\*preferred-desired; object-world/Impasse__Operator_Tie/evaluate-operator/failed-grounding.soar

**L20-031** (Library definition, library: thor-soar, capacity: iterative deepening, status: Replaced, formerly W-GRD-016) — agent-world failed-grounding: in an anchored look-ahead where a desired refers to an unanchored object class not present in the scene, failed-grounding (worst, task-operator) gives the evaluation ^symbolic-value failed-grounding; selection-world then adds a ^preferred-desired to the superstate desireds. ID's depth-increment cleanup removes such evaluations.

*Rationale:* Pushes the need to find an object up to the top level.

*If violated:* n/a

*Source:* object-world/Impasse__Operator_Tie/evaluate-operator/failed-grounding.soar; selection-world/Impasse__Operator_Tie/elaborations.soar; selection-world/Impasse__Operator_Tie/increment-current-evaluation-depth.soar

**L20-050** (Library definition, library: thor-soar, status: Accepted) — Destroyed objects. In the real world, when an object named in desireds is destroyed (sliced, broken), remove-destroyed-object rewrites those desireds, in every phase, to one of the objects made from it (^replacement-handle, ^replacement-class from the input's ^category), and the world context of the current phase too. In look-ahead, Thor's internal slice and break change the object in place and it keeps its handle. This replaces matching through ^origin-object-handle (L7-014).

*Rationale:* The desireds keep naming an object that exists; look-ahead needs no new objects.

*If violated:* Desireds name a destroyed object and are never achieved.

*Library rules:* thor-soar\*propose\*remove-destroyed-object; thor-soar\*apply\*remove-destroyed-object\*reground\*desired-object, \*desired-relation, \*world-context; thor-soar\*apply\*slice-object\*internal; thor-soar/break-object.soar

*See:* related L7-014; L7-024; L8-037

*Source:* JL, 3 Dec 2026 (claude/slicing-grounding-review-2026-12-03.md); JL, 4 Dec 2026 (Thor-Soar conventions analysis; project doc claude/thor-soar-conventions-analysis-2026-12-04.md)

**L20-058** (Choice, library: thor-soar, status: Accepted) — ^flags.search-open-surfaces (default false; set true with a trained detector): when an object of the wanted class is not perceived, find-object's substate walks to an open surface (countertop, table, shelf, stove burner) that is attended and not yet searched and looks at it, marking it ^surface-searched (L13-032). When every surface is searched, search-closed-receptacles gets its turn.

*Rationale:* A small object across the room is a few pixels and goes undetected; close up it is detected, and moving gives scan-room a new position.

*If violated:* With a detector, find-object fails on objects in plain view but far away (cook-potato-microwave 0/3).

*Task supplies:* no (thor-soar; set by the experiment)

*Library rules:* search-open-surfaces.soar (whole file). In the library since v2.53, behind ^flags.search-open-surfaces (default false).

*See:* related L13-030; L13-032; L20-054

*Source:* THOR-Soar docs/Soar Conventions-1-20-2024.docx section 5 (THOR-Soar PR 33, 18 Dec 2026); drafted 28 Dec 2026

**L20-061** (Library definition, library: thor-soar, status: Accepted) — Unseen slices. When the agent's slice succeeded but it perceives neither the object nor any slice of it, assume-unseen-slices replaces the object with one slice where the object was (it takes the object's features and relations), so the task goes on; a slice perceived later is matched to it like any remembered object.

*Rationale:* Small slices on a counter are often missed by the detector; without this the agent tries to slice again, the environment refuses, and it waits forever.

*If violated:* make-toast-slice-potato stalls after the slice.

*Library rules:* remove-destroyed-object.soar: thor-soar\*propose\*assume-unseen-slices, thor-soar\*apply\*assume-unseen-slices\*..., thor-soar\*elaborate\*slice\*success\*mark-slice-succeeded. In the library since v2.53.

*See:* related L20-050; L10-022; L13-031

*Source:* THOR-Soar docs/Soar Conventions-1-20-2024.docx section 5 (THOR-Soar PR 33, 18 Dec 2026); drafted 28 Dec 2026

### Time and future events

**L20-032** (Requirement, library: thor-soar, capacity: time and future events, status: Accepted, formerly W-TIM-011) — A temporally extended action creates a ^future-event on the world only in the implementation of the operator that starts it (in Thor, turn-on). A composite operator learned by instruction needs to know only that the machine must be activated. Exception: when the instruction states how long the machine is to run, the composite operator also passes on that time (L20-048); the future event is still created only by turn-on.

*Rationale:* Keeps timing knowledge out of learned operators.

*Task supplies:* yes

*Library rules:* thor-soar\*apply\*turn-on\*future-event\*microwave\*toaster, \*stove\*direct, \*stove\*indirect, \*coffee, \*dishwasher

*English form:* Turning on &lt;machine&gt; starts a process that takes &lt;time&gt;.

*Domain rationale:* Timed effects start with the action that starts them.

*See:* related L20-048

*Source:* Thor-Soar Agent Documentation (thor.txt) "Complex Composite...", "Turn-on"

### Other

**L20-038** (Library definition, library: thor-soar, capacity: attention (attend/remove), status: Rejected, formerly W-OTH-004) — Shortcomings acknowledged in the Thor-Soar documentation: task knowledge (achievement elaborations, attention rules) is spread over elaborations; navigation may leave the agent not facing an object; reachability after go-to may miss unattended objects.

*Rationale:* Known limitations.

*Task supplies:* yes

*English form:*

```
(no English: known limitations of the agent, not facts about the task)
```

*Domain rationale:* Implementation limitations.

*Source:* Thor-Soar Agent Documentation (thor.txt) intro, "Go-to", "Attends"

**L20-041** (Library definition, library: object-world, thor-soar, capacity: iterative deepening, status: Accepted, formerly W-OTH-007) — The shared libraries test no Thor object class. Two relation names from Thor remain: selection-world copies ^controlled-by into look-ahead by name (L14-007), and two find-object proposals of object-world test ^discarded. Elsewhere grounding reads the relation names from ^grounding-relation (L7-032) and the classes that are grounded only in pairs from ^grounding-paired-class (L13-015); Thor-Soar declares both (stoveknob and stoveburner are its paired classes).

*Rationale:* The libraries serve every environment; names from one environment stay in its own project.

*If violated:* Relations other than on, in, above and under are never counted; a three-argument operator of another task named cook-microwave, make-coffee or toast gets no output command.

*Library rules:* object-world\*propose\*find-object-direct\*object-handle\*paired-relation; thor-soar\*elaborate\*grounding-paired-class

*See:* related L7-032

*Source:* object-world/find-object-direct.soar

### Scene

**L20-044** (Requirement, library: object-world, thor-soar, status: Accepted) — Thor's scene relations (L12-007): ^in, ^on and ^controlled-by, created from input or retrieved from smem or epmem, and ^room-name. Thor attends the container, surface or controller of every world object so that the library puts these relations on the world (L12-005, L20-004), and never attends background classes (the floor, L20-052), so relations to the floor stay on the scene.

*Rationale:* The world is built from the scene (L12-001); Thor perceives containment and support, not only objects.

*If violated:* In and on facts never reach the world, so desireds on them are never achieved and look-ahead plans without them.

*Library rules:* object-world\*elaborate\*world-from-scene\*attended-relation; thor-soar\*elaborate\*attend\*container-of-world-object; thor-soar/elaborations/world-from-scene.soar (holding-object, room); anchor-relation-class.soar; smem-copy-retrieved-in.soar; anchor-epmem-retrieve.soar

*See:* related L12-001; L12-005; L7-016; L20-004

**L20-049** (Requirement, library: thor-soar, status: Accepted) — Only Thor's input-interpretation rules test the input-link or read an input object through ^derived-from-input: scene creation and maintenance (scene-creation, scene-update, update-scene-smem-object-visible, remove-destroyed-object), the scene properties and relations derived from input (in-view, activated, fillable, in-container, on-location, open-closed, holding, reachable), the flags taken from ^task-name and ^agent-mode, and initialize-thor-soar (^room-name). Input objects carry ^category; scene creation gives the scene object its ^class from it, and ^category itself is not kept on scene (or world) objects, nor copied from semantic memory. No rule writes to the input-link. The agent's pose is on the scene, ^scene.self.pose (^x ^y ^z), copied from ^io.input-link.self.pose with a new identifier; every other rule reads it as ^external-top-state.scene.self.pose.

*Rationale:* L3-092: interpreted input lands on the state and all other task rules test the state; L1-021: copies get new identifiers. Gathering the input reads in a known set of rules keeps the rest of the agent independent of the environment's input format.

*If violated:* task rules depend on the input format; a rule that writes to the input-link changes what the environment's structure means to other rules

*Example:*

```
(<scene> ^self <self>) (<self> ^pose <pose>) (<pose> ^x 1.25 ^y 0.9 ^z -0.5)
```

*Task supplies:* no

*Library rules:* thor-soar\*elaborate\*scene-creation\*self-pose, \*self-pose\*value; scene-creation\*hidden, \*not-hidden, \*not-hidden\*visible-again (^category)

*See:* related L3-092; L1-021; L12-001; L20-007; L20-044

*Source:* JL, 30 Nov 2026 (Thor-Soar conversion, input to world, piece 1)

**L20-055** (Requirement, library: thor-soar, status: Accepted) — The Thor connector reports whether the agent stands where it can use an object (^well-positioned), but no reach, affordances, surface or receptacle marks, or on and in relations. A property the agent needs and the connector does not report is elaborated on the scene object by the input-interpretation rules (L20-049), from reported attributes, and the interface description says how: an object is ^reachable when the input object has ^in-view true (the simulator's own check) and it is within the agent's reach (2.19 m in Thor-Soar). With the view frustum on, an object that is not in view is also reachable from memory: when it was last known to be in a reachable open container and the agent has looked at it, or on a reachable surface when the agent has looked at it or at the surface and is within 2 m of where it was seen (L13-031). If a pick-up from memory is refused, the object is unreachable until the agent has approached it. Open and close need more than reach: when the object has ^well-positioned false, the agent approaches it first (L20-063). An object can be picked up when the input object has ^grabbed, whatever the value; surfaces and receptacles come from class sets in ^constants (L7-031).

*Rationale:* The connector reports what AI2-THOR reports, plus ^well-positioned, which needs its navigation grid; anything more is the agent's interpretation. In view is not enough: from the side of a fridge the agent can't see inside it once it is open. In view is also not always needed: vision can miss an object right in front of the agent. Stating each derivation once keeps generated agents and Thor-Soar consistent.

*If violated:* Rules that test an unreported attribute never match, or two agents derive the same property in different ways.

*Example:*

```
(<input-obj> ^in-view true), within reach, gives (<scene-obj> ^reachable true); (<input-obj> ^grabbed <any>) gives (<scene-obj> ^graspable true)
```

*Task supplies:* no

*English form:*

```
(no English: the environment specification gives it)
```

*Domain rationale:* What the robot can do with an object is interpreted from what it perceives.

*See:* related L20-049; L10-021; L7-031; L20-056; L13-031; L20-063

*Source:* JL, 7 Dec 2026 (evaluation of the stage 1 clean-room agent)

**L20-056** (Requirement, library: thor-soar, status: Accepted) — The Thor connector reports containment as ^contains-object-handle on the container (AI2-THOR's receptacleObjectIds), without saying on or in. With the view frustum on it does not list the contents of a closed container (L20-059). The input-interpretation rules write the scene relation (L12-007, L20-044) as ^on when the container's class is in the surface class set in ^constants (L7-031), and as ^in otherwise.

*Rationale:* Thor-Soar and the generated stage 1 agent both make this split; one row keeps them the same.

*If violated:* An apple on a countertop is recorded as in it, or a potato in a cabinet as on it, and desireds stated with the other relation are never achieved.

*Example:*

```
(<countertop> ^contains-object-handle Apple1) gives on(Apple1, CounterTop1); (<cabinet> ^contains-object-handle Potato54) gives in(Potato54, Cabinet14)
```

*Task supplies:* no

*English form:* Objects in or on a &lt;surface class&gt; are on it; objects in any other container are in it.

*Domain rationale:* Whether a container is a surface is knowledge about its class.

*See:* related L12-007; L20-044; L7-031; L20-055; L12-009

*Source:* JL, 7 Dec 2026 (evaluation of the stage 1 clean-room agent)

## L21 Strategy selection

How a task description determines which problem-solving strategies an agent uses (for example look-ahead, iterative deepening, means-ends analysis, reinforcement learning) and how their flags are set. Added 21 Nov 2026; to be populated, and some existing rows may move here; its place in the order may change.

### Search control

**L21-001** (Choice, library: task, status: Accepted) — When a task description is a set of slots that are each filled once and whose fills commute, the generators propose the fill operators only for the first unfilled slot, in the order of the objects in the initial world; the English need not state an order, and the description does not carry one. The structure is recognized from the description, never from the task's name (WorldSpec/SlotOrder.lean, Task.slots?; worldgen/spec_backend.py, slots): (1) a maintained relation M(x) holds of an unfilled slot, defined as 'x of type T lacks property p' or 'x is in no tuple of R as first argument'; (2) every operator has a slot parameter x of type T with M(x) among its preconditions, no binding condition, and exactly two effects, the fill (set x.p, or add R(x, ...)) and del M(x); (3) apart from M(x), no precondition, step cost or fill value reads p, R, M, a derived relation or a sum, so a fill stays legal whatever the other slots hold; (4) every losing condition is existential and tests neither M nor a derived relation, so (conditions are positive, Task.wellFormed's W-CHK-009 check and L11-003, and fills are never undone) a state that loses still loses after more fills; (5) the goal is universal over T and tests the fill of every slot; (6) no phases or termination desireds. The generated rules keep a static chain &lt;M&gt;-next(x, y) over the slots unfilled in the initial world and a relation &lt;M&gt;-first(x) on the first of them; each fill proposal also tests &lt;M&gt;-first(x), and its application moves &lt;M&gt;-first to the successor. All tests are positive (L11-003). A description whose English fixes an order tests the previous slot in its preconditions, fails check 3 and keeps its own order. The Task field slotOrder := false (JSON slotOrder: false) turns it off, to compare runs with and without it.

*Rationale:* Every order of commuting fills reaches the same states, so look-ahead over all orders repeats the same work up to k! times. By 5 a goal state has every slot filled; by 2 its fills can be made in the fixed order; by 3 each is legal when made; by 4 no state on the way loses: no solution is lost. This is not a desired order (L15-024): it removes duplicate orderings and changes no evaluation.

*If violated:* Without it, a hand-written order in the description (Instant Insanity's former assumption A-II2), or ties over every slot: KenKen (color-ken-ken, Lean paths A and B, library v2.47) 459 / 473 / 459 decisions on seeds 1-3, 73 / 73 / 81 with it.

*Example:*

```
(<w> ^unplaced-first <r2>) (<r2> ^argument1 <c>) in the proposal of place; apply: (<w> ^unplaced-first <e3> -) and, for (<w> ^unplaced-next <r1>) (<r1> ^argument1 <c> ^argument2 <nextslot>), (<w> ^unplaced-first <new-2>) (<new-2> ^argument1 <nextslot>)
```

*Task supplies:* nothing (generated); slotOrder := false to turn it off

*Library rules:* None

*See:* related L15-024; L15-027; L3-039; L11-003; L14-068; L3-111 (general form)

*Source:* JL decision, 24 Nov 2026 (Mastermind search-structure hand-off, proposal 2); Instant Insanity, KenKen

## L22 Multi-agent

Holds when an agent models other agents (the Multi-agent sheet). Added 9 Dec 2026.

### World/state

**L22-001** (Requirement, library: agent-world, status: Accepted) — The point of view in a model of another agent. In a model of another agent (L22-002) the state's ^self is that agent's object and ^other is the world's ^self (the modelling agent); with several other agents, ^other is each of the others. The model's copy of the world (L22-002) keeps the world's ^self.

*Rationale:* With L7-045 and L7-046 the agent's own rules then decide from the other agent's point of view with no extra rules.

*If violated:* Egocentric elaborations in the model describe the modelling agent, not the modelled one.

*Example:* look-ahead-bot (to be renamed): ^self-tank the enemy, ^other-tank the tank

*Task supplies:* no

*Library rules:* Planned (with L22-002)

*English form:*

```
(no English)
```

*Domain rationale:* How an agent represents and predicts other agents.

*See:* related L7-046; L22-002

*Source:* JL, 9 Dec 2026 (TankSoar look-ahead-bot; SoarGroup/tank-soar docs/opponent-model-conventions-proposal.md)

### Rule: operator evaluation/selection

**L22-003** (Requirement, library: agent-world, status: Accepted) — A model can always act and never looks ahead itself. In a substate with ^agent-model true every proposal gets a numeric-indifferent preference (a library rule), so the model chooses at random among the actions the agent's own preferences leave best, and never ties. So L3-073 applies to its choices, and the row needs no rule of its own about learning. The task declares the other agent's default action, which the model proposes with a worst preference; the English states it. Models that look ahead themselves are a possible later extension, not part of this row.

*Rationale:* Without a default action a model with nothing to do falls into nested state no-changes; a tie in a model would start a look-ahead within the look-ahead.

*If violated:* The run halts at the goal-depth limit (look-ahead-bot, first version), or look-ahead nests without bound.

*Example:* TankSoar: When nothing else applies, the other tank waits.

*Task supplies:* yes (the default action)

*Library rules:* Planned: agent-world numeric-indifferent preferences in ^agent-model substates (Soar – To-do row 73)

*English form:* When nothing else applies, &lt;other agent&gt; &lt;default action&gt;.

*Domain rationale:* How an agent represents and predicts other agents.

*See:* related L22-002; L15-029; L3-073

*Source:* JL, 9 Dec 2026 (TankSoar look-ahead-bot; SoarGroup/tank-soar docs/opponent-model-conventions-proposal.md)

### Substates (general)

**L22-002** (Requirement, library: soar-base, agent-world, status: Accepted) — A model of another agent is a substate. Another agent's action is predicted by an operator other-agent-action, whose operator-no-change substate models that agent: named like the agent (so the agent's own decision rules run in it), marked ^agent-model true, with ^self and ^other as in L22-001, its own desireds and its own memory, and ^real false, ^internal-actions true and its own copy of the world whether or not it is in look-ahead (the library is to give all three wherever the substate is created; until it does, the program gives them). So the model's actions change only its copy, and none is sent as a command of the agent. It never shares the real state's desireds object. It knows only what the agent believes: the world copy and the stated assumptions (L7-048).

*Rationale:* The agent's own knowledge predicts the other agent ('itself as the model'); a shared desireds object would mix the two agents' achieved and unachieved marks.

*If violated:* Mixed goals, or a model that records or commands as if it were real.

*Example:* look-ahead-bot (to be renamed): opponent-reply, ^opponent-model true

*Task supplies:* yes

*Library rules:* Planned: soar-base gives an other-agent-action substate ^real false instead of copying ^real (Soar – To-do row 73); agent-world gives it ^internal-actions true and a copied world. The library has no rules for models yet

*English form:* It predicts what &lt;other agent&gt; will do by putting itself in its place.

*Domain rationale:* How an agent represents and predicts other agents.

*See:* related L7-047; L7-048; L22-001; L22-003; L22-004; L7-003 (overrides: the model's world is a copy); L10-003, L10-009 (override: internal actions also below a real state)

*Source:* JL, 9 Dec 2026 (TankSoar look-ahead-bot; SoarGroup/tank-soar docs/opponent-model-conventions-proposal.md)

### Look-ahead / evaluation

**L22-004** (Requirement, library: selection-world, status: Accepted) — The world model says who moves when. A task declares whether agents act simultaneously or in turn. Simultaneous: the other agent's action is predicted from the world as it was before the agent's own action, and both are applied together; clashes are resolved by the task's action model following the environment's rules (both entering one cell is a collision). One step ahead the prediction does not depend on the candidate, so it can be made once per step. In turn: the other agent's action is predicted from the world after the agent's action.

*Rationale:* Predicting a simultaneous reply after the agent's move misses clashes.

*If violated:* look-ahead-bot predicted the enemy's reply after its own move: 6 collisions a game against obscure-bot (mea-bot3: 0.3).

*Example:* TankSoar: simultaneous (both tanks' commands take effect in the same turn)

*Task supplies:* yes

*Library rules:* None

*English form:* &lt;Agents&gt; act at the same time. / &lt;Agents&gt; take turns.

*Domain rationale:* Who acts when is part of the environment.

*See:* related L22-002; L14-076; L15-029

*Source:* JL, 9 Dec 2026 (TankSoar look-ahead-bot; SoarGroup/tank-soar docs/opponent-model-conventions-proposal.md)
