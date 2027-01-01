# Study Guide

[Repository task router](../../README.md) · [Architecture plan](../../Documentation/Integration/Visual%20Sites%20Architecture%20Living%20Plan.md)

This folder owns the reviewed assessment, navigation, competency, learning-state logic and presentation modules and UI assets listed in [owned-source.json](owned-source.json). The files retain their established logical `Deployment/src` or `Resources` relative paths. The inventory defines the exact reviewed source group; it is not an instruction to disclose any other source.

The isolated fixtures exercise these modules with invented shape questions, a fictional case and in-memory state. The integrated fixture runs the real bootstrap/data decoder, repository, original/variation selection, cohort and scoring contracts on 20 invented inputs. From this folder run:

```
node test-fixture.mjs
node test-integrated-fixture.mjs
python build-fixture.py
```

Open the generated local fixture.html if desired. It is excluded from tracking and public site staging. This fixture is only a source integration test, not the production Study Guide or an alternate learner application.

The existing [private Study Guide project](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md) retains private data, mixed authored modules, integrated application, host and [publication authority](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md). Its generated compatibility copies must be pinned and qualified before editing this group. Do not copy its private content, real learner records, production configuration, credentials, or full project. No production publication is authorized by the synthetic fixture. The existing site address is unchanged.

The [standalone Triangles source](../Triangles/README.md) and Drawing Library artwork remain their own canonical owners. The remaining application source groupings are subject to a separate disclosure and dependency review under the living plan.

## Reviewed source versus private admission

The public-reviewed inventory contains **36 files** in [owned-source.json](owned-source.json). These are already copied into this public application folder; this is not a list of 36 pending transfers. The [modules.json](modules.json) group contains **36** reviewed files listed for public-source pin admission, including archive model 09 (public PR #72). The staged inventory is empty following the reviewed-source admission proposal. The paired ICC-System pin and private integration qualification must pass before claiming the private admission is complete. The integrated synthetic fixture uses some staged modules for its test only; fixture execution does not constitute private production admission.

A Git blob comparison against ICC-System `main` found all 17 staged files identical at the time of this audit (2026-12-31). Recheck revisions before refreshing a mirror; the comparison is historical evidence, not an automatic synchronization guarantee. The staged group includes bootstrap/host code, combined shell glue, presentation markup and styles, exam/repository/learning modules. Archive model 09 was admitted through ICC-System PR #82. The remaining 16 public-reviewed files are proposed for private pin admission as one exact-byte group, pending paired private qualification. Review their private consumers and release coupling before expanding the pin; never assume a public copy is already the private canonical build input.

`node test-integrated-fixture.mjs` enforces the 36 = 36 + 0 disjoint ownership inventory and checks that every reviewed file exists, in addition to the existing invented-data integration assertions. If a file changes ownership, update the relevant manifests and this contract together with the corresponding private source pin and tests. The private publisher and private datasets remain in ICC-System.
