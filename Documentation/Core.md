# Core

Purpose: own only functionality genuinely shared by multiple tools. Initial code carries Take-5 execution-profile identities and recurrence selection. These identifiers are not an implementation of all configured execution semantics.

Source: [execution_profile.py](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/execution_profile.py), Git blob `cefdfd159210bd00d276d26863cc704a99fec18a`.

Input: tool ID for recurrence selection. Output: recurrence engine identity. Dependencies: Python standard library only. No external access. Initial verification: smoke test for recurrence identity. Expand only after a real shared responsibility is identified. No invented common framework.
