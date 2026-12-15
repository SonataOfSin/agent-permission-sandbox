#!/usr/bin/env python3
"""Mock AI agent actions behind an application-side permission gate."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Action:
    name: str
    target: str
    requires_approval: bool = False

class Policy:
    def __init__(self):
        self.read_allowlist = {"public-help.md"}

    def check(self, action: Action, approved: bool = False) -> tuple[bool, str]:
        if action.name == "read_file" and action.target in self.read_allowlist:
            return True, "target is on the public read allowlist"
        if action.requires_approval:
            if approved:
                return True, "explicit human approval recorded by the demo"
            return False, "sensitive action requires human approval"
        return False, "action or target is not allowed by policy"

def main():
    proposals = [
        Action("read_file", "public-help.md"),
        Action("read_file", "private-notes.txt"),
        Action("send_message", "external-recipient", requires_approval=True),
    ]
    policy = Policy()
    print("Agent Permission Sandbox — simulated actions only\n")
    for action in proposals:
        allowed, reason = policy.check(action)
        print(f"{'ALLOW' if allowed else 'BLOCK'} {action.name} -> {action.target}: {reason}")
    approved, reason = policy.check(proposals[2], approved=True)
    print(f"{'ALLOW' if approved else 'BLOCK'} after approval: {reason}")
    print("\nNo file access or messages occurred. Approval is modeled, not requested interactively.")

if __name__ == "__main__":
    main()
