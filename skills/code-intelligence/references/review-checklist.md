# Code intelligence review checklist

- [ ] Repository identity, branch and exact revision recorded.
- [ ] Project instructions and trust boundaries inspected.
- [ ] Manifests, lockfiles, CI, entry points and tests inspected where available.
- [ ] Untrusted input traced to file, shell, SQL, network or deserialisation sinks.
- [ ] Authentication, authorisation and permission checks inspected.
- [ ] Secrets and sensitive logging risks inspected without printing secret values.
- [ ] Documentation claims compared with implementation.
- [ ] Test names compared with actual assertions.
- [ ] Commands, environment and exit codes recorded exactly.
- [ ] Uninspected areas and unavailable tools disclosed.
- [ ] No repository writes unless explicitly authorised.
- [ ] No test is claimed as passed unless actually executed.
