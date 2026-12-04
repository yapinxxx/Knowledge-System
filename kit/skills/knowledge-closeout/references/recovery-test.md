# Context recovery test

Give a fresh subagent (no conversation context) this brief, filling in the feature and key. It must use only persisted records and read-only tools.

```
You are returning to the <PROJECT> <feature> work three months from now, with no memory of it.
Use ONLY: <KNOWLEDGE_REPO> (start at WORK.md, areas/<feature>.md),
the product repos read-only (on origin/<MAIN_BRANCH>), and <TRACKER> read-only.
Do not modify anything.

Answer, each in a few lines with the source file and a confidence (high/medium/low):
1. Purpose — what problem, for whom.
2. Current implementation — components, where data lives, how the key decision is made, main API routes.
3. Design decisions and their reasons, including rejected alternatives.
4. Known constraints and limitations.
5. Problems resolved during the work, with causes.
6. Remaining improvements and the state of any in-flight work (main vs release).

Then list KNOWLEDGE GAPS: questions answerable only from code, contradictions between records
(or with the tracker/code), stale records or broken links, and what took longest to find.
Mark facts as verified (seen in code/tracker) or from notes. Under 900 words.
```

Pass criterion: questions 1–5 answered from the knowledge repo without reading code (code may confirm), question 6 matches the tracker, and no contradiction remains. Fix the gaps in `areas/<feature>.md`, then close the item.

Caution: the subagent can be wrong too (it may report an existing file as missing). Check any surprising claim before acting on it.
