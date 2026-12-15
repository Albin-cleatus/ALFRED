# Security and publication boundaries

ALFRED is a local-first experimental assistant with separate model proposals, consent and tool execution paths. Local inference is not a guarantee that every operation is offline or that data is protected against a hostile process running as the same user.

- Memory and task-history storage are opt-in. Existing private SQLite stores are owner-only plaintext, not necessarily encrypted.
- Scoped workspaces and explicit approvals constrain selected task actions. Launched desktop applications have their usual OS permissions.
- Authorized managed browser tasks can access the network. Retrieved documents and web content are untrusted inputs.
- Cancellation, revocation, source checks and task journals are implemented for selected paths; universal prompt-injection immunity and instantaneous cancellation are not established.
- Public artifacts use synthetic data or selected owner-reviewed captures. Do not publish raw logs, recovery archives, memory databases, model weights, tokens, credentials or private conversation history.
- The full runnable source, vendored dependencies and original requirement directives remain outside this documentation preview. No application source license is asserted. Upstream components retain their respective terms.

Report suspected security issues without including private payloads in a public issue.
