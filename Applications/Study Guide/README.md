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
