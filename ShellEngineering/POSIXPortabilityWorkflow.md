---
title: POSIX Portability Without Bashisms
title_pt: Portabilidade POSIX Sem Bashismos
layer: shell_engineering
type: process
priority: high
version: 1.0.0
tags:
  - POSIX
  - Shell
  - Portability
  - AI
description: Workflow for small teams using AI agents to write shell that stays portable POSIX sh, verified on independent implementations.
description_pt: Workflow para times pequenos usando agentes de IA escreverem shell que permanece POSIX sh portável, verificado em implementações independentes.
prerequisites:
  - POSIXShell
---

# POSIX Portability Without Bashisms

**For small teams building with AI.** Your agent writes shell fast — and
introduces bashisms silently. The script works on the machine where `sh` is
Bash and breaks where `sh` is Dash or ash: the CI image, the Alpine
container, the customer's BSD box. This workflow makes the agent decide
like a conservative senior engineer, and proves it with evidence instead of
confidence.

Distilled from the ShVautt laboratory's accepted POSIX shell engineering
rules and its reproducible portability baselines.

## When to use

- An AI agent writes or modifies any shell script that must run beyond one
  known machine.
- A script declares `#!/bin/sh` and someone — human or agent — is about to
  trust that declaration.
- A pipeline, installer, hook or CI step must survive Dash, ash and Bash.

Do not use it to force POSIX on a script that honestly requires Bash.
Declaring Bash is a valid decision; pretending Bash is POSIX is the failure.

## Inputs

1. The script, generated or modified, exactly as it will be committed.
2. Its declared portability scope: portable `/bin/sh`, or Bash-required.
3. The target environments, named: distributions, containers, BSD or not.

If the scope is not declared, declare it before reviewing anything else.
Every later check depends on that one decision.

## The rules

1. Default to POSIX `/bin/sh` with the `#!/bin/sh` shebang.
2. POSIX syntax and standard utilities only in portable scripts.
3. Quoting, expansion, word splitting, pathname expansion, redirections
   and exit-status handling stay explicit and correct.
4. Simple, readable constructions over clever or compressed syntax.
5. No unnecessary colors, ANSI escapes or terminal assumptions.
6. Avoid unnecessary dependencies; prefer POSIX utilities when they suffice.
7. Do not assume GNU-specific options when a portable alternative exists.
8. Every script declares interpreter and scope. Bash-required scripts say
   so and are never presented as POSIX-portable.
9. AI-generated shell code follows the same rules and is never accepted
   without review and verification.
10. Verify on independent implementations: Dash, POSH, Bash in POSIX mode.
11. `checkbashisms` is additional static analysis, never proof.
12. Record commands, environment, failures and results. A missing required
    test tool fails the run; it never becomes a silent skip.
13. Never claim POSIX compliance from one shell or one operating system.

## Workflow

### Step 1 — Declare the scope

Write it in the script header and in the review: portable `/bin/sh`, or
Bash-required with the reason. An undeclared script is reviewed as portable
and fails on the first bashism.

### Step 2 — Brief the agent before it writes

Paste this into the agent's instructions, or keep it in `AGENTS.md`:

```text
Shell scripts in this project are portable POSIX /bin/sh unless a script
explicitly declares Bash. In portable scripts: no [[ ]], arrays, local,
source, process substitution, pipefail, echo -e or GNU-only flags. Quote
every expansion. Use printf, $() and $(( )). After generating, show the
exact file content; escaping from your generation layer must not leak
into the source. State how you verified portability, naming the shells.
Never claim POSIX compliance from a single shell.
```

### Step 3 — Inspect the exact artifact

Read the committed file, not the agent's summary of it. Generation layers
leak escaping: a literal `\${VAR}` where `${VAR}` belongs is a recorded
real failure. Diff review is part of portability, not bureaucracy.

### Step 4 — Static check

```sh
checkbashisms script.sh
```

Treat findings as defects in portable scope. Treat a clean result as
absence of known bashisms, not as proof of compliance.

### Step 5 — Syntax and runtime on independent shells

```sh
for sh in dash posh "bash --posix"; do
    $sh -n script.sh || exit 1
    $sh script.sh || exit 1
done
```

A required shell that is missing fails the verification. Skipping it and
reporting success is a recorded real failure: the runner once did exactly
that, and the green result meant nothing.

### Step 6 — Test the failure paths, not only the happy path

- Redirection tests capture stdout and stderr independently and assert each
  stream is absent from the wrong destination. Checking only the destination
  file once produced a false-positive test that proved nothing about the
  file descriptor.
- Missing prerequisites, missing files and failing pipeline stages produce
  a non-zero exit and a diagnostic on stderr, with no partial stdout.
- Filenames with spaces survive quoting end to end.

### Step 7 — Record the evidence

Note the shells and versions, the commands, the results and the limits:
which environments were actually tested, and which were not. "Tested on
Dash 0.5.12, POSH 0.14.1 and Bash 5.2 in POSIX mode on Debian 13; BSD not
tested" is a claim a senior signs. "POSIX compliant" alone is not.

## Review checklist

- [ ] Scope declared: portable `/bin/sh` or Bash-required, with reason
- [ ] Shebang matches the declared scope
- [ ] No `[[ ]]`, arrays, `local`, `source`, process substitution or
      `pipefail` in portable scope
- [ ] Every expansion quoted; filenames with spaces tested
- [ ] `printf` instead of `echo -e`; `$()` instead of backticks
- [ ] No GNU-only flags without a portable alternative or a declaration
- [ ] Exit status of critical commands checked; cleanup via `trap`
- [ ] Exact committed file inspected after AI generation
- [ ] `checkbashisms` clean, with its limits understood
- [ ] Syntax and runtime verified on Dash, POSH and Bash POSIX mode
- [ ] Missing tool or prerequisite fails loudly, never skips silently
- [ ] Evidence recorded with versions and untested environments named

## Known AI failure modes

| Failure | Symptom | Prevention |
|---|---|---|
| Escaping leak | `\${VAR}` literal in the source | Inspect the exact committed file after generation |
| Silent bashism | `local`, `[[ ]]` or `pipefail` in a `#!/bin/sh` script | Brief the agent with the rules; static check; independent shells |
| False-positive test | Test passes without proving the descriptor or behavior | Assert absence in the wrong destination, not only presence in the right one |
| Optional prerequisite | Runner skips a missing shell and reports success | Required tools fail the run before execution |
| Unverified claim | "POSIX compliant" from one Bash run | Evidence record with versions and limits |

## Evidence behind this workflow

The ShVautt POSIX shell baseline — ten focused tests covering variables,
quoting, parameters, substitution, control flow, functions, redirections,
pipelines, exit status and traps — passes 30/30 runtime and 30/30 syntax
checks across Dash, POSH and Bash in POSIX mode, 11/11 `checkbashisms`
checks, and 30/30 runtime and syntax checks in Docker pre-validation across
Dash, BusyBox ash and BusyBox sh. A companion baseline tests 21 POSIX
utilities individually. Limits, declared: Linux environments and current
coverage; no universal portability claim.

## Acceptance criteria

The workflow is done when a reviewer who was not present can answer, from
the record alone: what scope was declared, which shells and versions
verified it, which failure paths were tested, and what remains untested.
If any answer is "the agent said it works", the workflow has not run.
