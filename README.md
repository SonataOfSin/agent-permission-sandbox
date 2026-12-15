# Agent Permission Sandbox

A local simulation showing why application code should enforce an AI agent's tool permissions. The "agent" proposes actions from fixed examples; a separate policy gate decides whether each action is allowed.

## Run it

Requires Python 3.10 or newer.

```sh
python main.py
```

The demo tries to read a public help note, read a private note, and send a message. The gate allows only the public note by default; sensitive actions need explicit approval.

## How it works

- `Action` describes a tool request and its target.
- `Policy.check()` compares the action to an allowlist and approval requirement.
- The demo prints whether each proposed action would be allowed.
- No files are read and no messages are sent; all tools are simulated.

The key design lesson: keep authorization checks outside the model. A natural-language instruction alone should not grant access to files or external actions.

## Extend safely

Add mock actions and policy tests first. If connecting a real tool, use a disposable environment, least-privilege credentials, and explicit approval for writes or external communication. Test only systems you control or are authorized to assess.
