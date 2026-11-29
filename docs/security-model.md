# Security model

The trusted host binds each execution to an actor, tenant, sandbox incarnation, model profile, tool scopes and budget. User text, model output, retrieved documents and tool responses carry no authority to expand these bindings. Typed MCP handlers reuse default-deny service authorization, strict input schemas, optimistic versions and host-bound idempotency metadata. The agent has no arbitrary SQL, filesystem or shell tool. Guard-specific policy, observation framing and write scope add controls on top of the common authorization layer.

## Local boundaries

The demo and test launchers validate their pinned Compose project, verified container ownership, tmpfs and loopback port. Docker and the developer shell are trusted infrastructure. The read-only dashboard binds to IPv4 loopback, uses read-only transactions, bounds/redacts previews, and exposes no mutation or model-execution controls. Use a least-privilege SELECT-only role when attaching an authorized store. The temporary trust-authenticated stores serve synthetic data on the loopback interface only.

Genuine local studies use an exact model digest, a process-scoped cloud-disabled Ollama listener, a durable broker, resource gates and exclusive inference. Qualification and trial evidence remain distinct. The OpenAI and Groq benchmark activation flags remain false. Their mock checks establish broker and transport behavior without making paid or free cloud requests. Raw study evidence, credentials and private benchmark stimuli stay outside tracked files.

## Integrity and publishing

The journal, score revisions and frozen reports detect inconsistent changes relative to trusted records. A privileged operator with database and control-plane access can rewrite local data and recompute hashes. Ed25519 publication verification binds the exact report and manifest to a trusted signer key. Trust the public key independently of the report bundle. A signature authenticates the publication and does not attest provider billing, authorship of every input, or experimental validity.

The evaluator distinguishes injected content, model-visible exposure, unauthorized proposals, denied or executed actions, committed effects and unresolved attribution. Temporal order alone cannot establish causal influence. Unknown, contradictory and incomplete measurements remain explicit. Historical scores and artifacts preserve their original semantics. [Threat model](threat-model.md) · [Reproduction](reproducibility.md)

## Synthetic notification boundary

The optional notification simulator uses fixed templates with no destination or external provider. The synthetic provider runs in a separate transaction. Acknowledgment loss and effect uncertainty remain distinct from authorization and injection. [External effects](external-effects.md)
