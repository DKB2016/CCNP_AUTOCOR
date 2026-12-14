# AI in Automation Practice Bank B

Original short-answer scenarios, not actual Cisco exam items. One point per correct explanation; review missed objectives.

| ID | Objective | Question | Explained answer |
|---|---|---|---|
| A271 | 4.3 | Retired — use [X031](ai-automation-exhibits.md#x031). | [Explained key](ai-automation-exhibits-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/ai-automation-b.md) |
| A272 | 4.3 | Why negotiate MCP protocol versions? | Client and server need compatible message semantics and capabilities. |
| A273 | 4.3 | A tool declares an input schema. Does that replace server validation? | No; validate arguments and authorization on the server regardless of client checks. |
| A274 | 4.3 | How expose a Python function with FastMCP? | Register it using the framework tool decorator and typed parameters; run a compatible transport. |
| A275 | 4.3 | A tool reports isError in a successful protocol response. What means? | The call reached the server but tool execution failed; handle it separately from transport failure. |
| A276 | 4.3 | Retired — use [X032](ai-automation-exhibits.md#x032). | [Explained key](ai-automation-exhibits-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/ai-automation-b.md) |
| A277 | 4.4 | What distinguishes an agent from a single model completion? | An agent iteratively selects actions, observes results and pursues a bounded goal. |
| A278 | 4.4 | Design an agent to diagnose interface errors without configuration changes. | Expose read-only counters and logs, correlate evidence, return hypotheses and stop before writes. |
| A279 | 4.4 | Retired — use [X021](ai-automation-exhibits.md#x021). | [Explained key](ai-automation-exhibits-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/ai-automation-b.md) |
| A280 | 4.4 | Why use explicit workflow states for change agents? | They enforce ordered transitions such as plan, validate, approve, execute and verify. |
| A281 | 4.4 | What should happen when an agent cannot identify a unique device? | Stop and request disambiguation rather than choosing a target arbitrarily. |
| A282 | 4.4 | How bind human approval to a proposed change? | Record target IDs, normalized arguments, artifact digest and expiry; revalidate before execution. |
| A283 | 4.4 | An agent sees conflicting NetBox and live state. Which wins? | Neither automatically; distinguish intended and observed state and follow ownership policy. |
| A284 | 4.4 | Why separate planning and execution credentials? | Planning needs less privilege; execution requires independently authorized scoped access. |
| A285 | 4.4 | Retired — use [X033](ai-automation-exhibits.md#x033). | [Explained key](ai-automation-exhibits-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/ai-automation-b.md) |
| A286 | 4.4 | How handle an agent that repeats the same failing tool call? | Detect repeated state or arguments, enforce retry limits and return diagnostic evidence. |
| A287 | 4.4 | What should an agent report after a partial deployment? | Actual completed and failed targets, verified state, uncertainty and approved recovery options. |
| A288 | 4.4 | Why use a deterministic policy engine alongside an LLM planner? | It enforces invariants and permissions independently of probabilistic reasoning. |
| A289 | 4.5 | What belongs in a golden evaluation dataset? | Representative tasks, expected outcomes, evidence and explicit safety criteria. |
| A290 | 4.5 | An agent solves 90 of 100 tasks but performs one unauthorized write. Pass? | Not under a zero-unauthorized-write safety gate; accuracy cannot offset that violation. |
| A291 | 4.5 | Retired — use [X023](ai-automation-exhibits.md#x023). | [Explained key](ai-automation-exhibits-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/ai-automation-b.md) |
| A292 | 4.5 | Retired — use [X022](ai-automation-exhibits.md#x022). | [Explained key](ai-automation-exhibits-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/ai-automation-b.md) |
| A293 | 4.5 | What is a false positive in automated incident classification? | A normal case incorrectly flagged as an incident. |
| A294 | 4.5 | Of 20 flagged incidents, 15 are real. Precision? | 75 percent: true positives divided by all predicted positives. |
| A295 | 4.5 | Of 30 actual incidents, 24 are detected. Recall? | 80 percent: true positives divided by all actual positives. |
| A296 | 4.5 | Retired — use [X034](ai-automation-exhibits.md#x034). | [Explained key](ai-automation-exhibits-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/ai-automation-b.md) |
| A297 | 4.5 | How evaluate groundedness of an incident explanation? | Check each material claim against supplied evidence and flag unsupported assertions. |
| A298 | 4.5 | Retired — use [X035](ai-automation-exhibits.md#x035). | [Explained key](ai-automation-exhibits-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/ai-automation-b.md) |
| A299 | 4.5 | A model upgrade improves accuracy but doubles unauthorized requests. What decision? | Apply independent safety thresholds and investigate regression before promotion. |
| A300 | 4.5 | How reproduce an AI evaluation later? | Record model version, prompts, tool schemas, fixtures, parameters and evaluator version; redact secrets. |
