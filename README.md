# Agent Permission Sandbox

A first lesson in AI agent permissions. An agent may suggest an action, but your application should decide whether that action is allowed.

## What you will learn

- What a tool-using AI agent is.
- Why “the model asked for it” is not authorization.
- How an allowlist and an approval gate work.
- Why the permission check belongs in ordinary application code.

## Start here

Requires Python 3.10 or newer. No packages or internet connection.

```sh
python main.py
```

The script prints simulated decisions. It does not open files or send messages.

## The scenario

Suppose an assistant can use tools. The demo gives it three proposed actions:

1. Read `public-help.md`, which is on the allowlist.
2. Read `private-notes.txt`, which is not on the allowlist.
3. Send a message to an outside recipient, which is marked as requiring approval.

An **allowlist** is a short list of specific actions or targets that code permits. **Least privilege** means giving a tool only the access it needs. **Human approval** is an explicit checkpoint before a sensitive action.

## Read the result

The public help file is allowed. The private file is blocked because its target is not allowed. The message is blocked in the default pass, then the script shows the result after simulated approval. No message is actually sent.

The approval in this demo is just a boolean passed to `Policy.check()`; a real app would need a trustworthy approval flow tied to the exact action and recipient.

## Guided exercise

Open `main.py` and look at `Policy.check()`. Add another harmless public filename to `read_allowlist`, then change one sample action to use it. Run the script and observe the decision.

Next, try adding a new action name without a policy rule. It should remain blocked. This illustrates a useful default: unknown actions should not become allowed automatically.

## When this lesson is useful

Use this pattern when an AI feature can read files, call APIs, make changes, or contact people. The model can propose an action; application code should validate the action, target, permissions, and approval before execution.

## Limits and safe use

All actions here are mock objects. There are no real files, accounts, or messages. A production permission system needs careful identity, access control, logging, and review. Test only in systems you own or are authorized to assess.
