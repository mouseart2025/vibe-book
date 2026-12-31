# Prompt: Revise Book From Proof Feedback

Use this prompt with your AI assistant after reviewing a rendered contact sheet or PDF proof.

```markdown
Read `craft/AGENTS.md` first.

I have reviewed the latest PDF proof and want to apply the following revisions:
1. [Page X / Figure ID]: <describe visual or caption adjustment>
2. [Page Y / Section]: <describe text or pacing adjustment>

Before editing:
- Map each request to its exact `figure_id` or section ID in `content/`.
- Show me a concise before/after edit plan (old value -> new value).
- Never modify anything in `raw/` or `data/`.

After I approve (or immediately if changes are unambiguous):
- Apply the edits cleanly and recompile with Typst.
- Run automated checks (overflow, links, PPI, and unintended reflow on untouched pages).
- Render a before/after comparison proof of the modified pages so I can sign off visually.
```
