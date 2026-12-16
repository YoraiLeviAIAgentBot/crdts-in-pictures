# 10.12 The market

Status: not written yet.

## What this page must show

- [ ] A table: product or library / what the user sees / shape and rule it uses / is it a CRDT? / source (link in place) / how sure (read the vendor's page, or second-hand).
- [ ] Rows: Ditto (array = whole value, last writer wins); Redis Active-Active (sets: add wins); Riak (ORSWOT: add-wins set; used at bet365, per a talk title); SoundCloud Roshi (last-writer-wins element set, with cleanup); Akka (grow-only set); Yjs, Automerge (lists, used as sets).
- [ ] Then "Alternatives": the non-CRDT ways these products use.

Next: What can still go wrong?


---

[Previous: 11 In real apps](11-in-real-apps.md) | [Contents](README.md) | [Next: 13 Edge cases and recap](13-edge-cases-and-recap.md)
