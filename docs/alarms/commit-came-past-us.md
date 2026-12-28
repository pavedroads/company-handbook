---
kind: do
says: main of company-org, security-guardrails or platform-deployments holds a change that nobody agreed to.
owner: security
look-again: 2027-03-25
needs: [alarms, more-alarms]
---

# Alarm: a commit came past us

**In public it says** only that Security should look at a repository.

**It means:** the files in `company-org` say who may do what, those in `security-guardrails` what nobody may, and those in `platform-deployments` what runs. Every change of them comes through a pull request, and our check `approval` lets it in. This one came another way.

**It can ring since 28 December 2026.** On that day the owner of this organisation made the first real key for the approval page. Before that, whatever stood on `main` counted.

## Do this first, as Security

1. In `company-org` and `security-guardrails` the change counts for nothing yet, and neither does anything that came after it. Programs go on with the last commit that was agreed to. So there is time to think. **In `platform-deployments` it runs already:** stop the app with `pave app pause`, take the commit back with a pull request, and ask afterwards.
2. Open the commit. Who sent it, and when? Ask that person, by voice. Then look at every commit on `main` after it: the alarm names only the first one.
3. **It was one of us, [in an emergency](https://github.com/pavedroads/company-org/blob/main/docs/an-owner-in-an-emergency.md):** say yes to it on the page, or take it back with a pull request.
4. **Nobody knows it:** an account is in wrong hands. Put that person out everywhere, take the commit back, and read GitHub's own log for the last day.
5. See whether the rule on `main` is still there. While it stands, nobody can push, and a commit comes only through a pull request. Is it gone? `company-org/settings` puts it back within the hour, and somebody should know who took it away.
