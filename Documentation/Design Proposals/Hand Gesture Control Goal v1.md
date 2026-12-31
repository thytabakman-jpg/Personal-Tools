# Hand Gesture Control Goal

## Purpose

Develop the ideas for making Hand Gesture Control more useful with AI assistants, OBS and the Triangles presentation. This document records the ideas for discussion; the design and implementation are not yet decided.

## 1. AI access and control

Find a high-quality, widely used standard or reusable module that allows ChatGPT and other AI assistants to connect to, operate and control the application internally. Review existing modules already used in the user's projects as well as external alternatives. Consider how an assistant could run the program, inspect its state and control its features. Investigate what different AI systems actually support before selecting an approach.

The goal is broad AI access to the program and its functions, while keeping the complete interface usable independently without AI. Avoid arbitrary limits tied to today's use; keep controls and configurations flexible for future needs.

## 2. Direct OBS connection

Find a reusable module or integration that connects the gesture controls directly to OBS.

- Provide an on/off toggle for OBS-specific controls.
- When enabled, an OBS-designated gesture or shortcut is intended to operate OBS even when another application has focus.
- The OBS-designated action is intended to affect OBS only, without also activating the same shortcut in the foreground application.
- Make the overall experience easier to use with OBS and its browser sources.
- Include the previously discussed goal of opening Interact for a specific Triangles browser source, subject to investigation.

Investigate whether direct OBS commands can meet these behaviours and how they interact with Windows, application focus and existing keyboard shortcuts. No solution has been selected.

## 3. More OBS command and hotkey options

Find an existing module or plugin that expands the commands and hotkeys available in OBS. Determine whether this belongs in the direct connection, an existing OBS extension or a separate component. Explore better access to OBS features, including interaction with the Triangles browser source.

## Flexible presentation controls

Triangles and other presentations are the main initial use, but gesture actions and mappings need to remain configurable for other uses. Triangles already has keyboard controls; investigate expanding its available commands so gestures can access more functions. Complex shortcuts are acceptable because gestures can trigger them. Specific hand poses and their mappings are decisions for later and can change.

## 4. Architecture question

Compare these paths before deciding:

1. Extend the existing standalone Hand Gesture Control application with OBS integration.
2. Create an OBS plugin using suitable code, software and design ideas from Hand Gesture Control.
3. Combine a standalone gesture application with an OBS plugin or other bridge.

Investigate whether OBS is open source, licensing and compatibility, ease of use, performance, camera handling, maintainability, and what each option can actually control. The current preferred direction is an OBS-only plugin, integrated into OBS, unless investigation identifies a compelling reason for another architecture. Retain the full hand control interface, potentially opened as a separate window from an OBS Tools menu item. Make detailed settings available to both the user and an AI, with advanced complexity hidden when not needed. Investigate an open-source release, including the existing application's MIT licence, third-party licences and OBS plugin compatibility before deciding how to distribute it.

## OBS sources and Triangle integration

The goal is flexible gesture actions across OBS sources, with actual capabilities dependent on the type of source and available OBS interfaces. Investigate whether OBS can provide the required Triangle controls directly or whether the Triangle site also needs an integration module. Preserve flexibility for presentations and future uses.

## Tracking and feedback

Automatic tracking on OBS startup is acceptable, with an on/off setting to consider. Offer a toggle for gesture feedback. The user can view the feedback on another screen or hide or close it when not wanted; investigate a separate window or dock.

## 5. Camera selection on the home screen

Add a small box or preview for each functioning camera on the Home screen, so the user can see whether each camera works and click one to select it as the active gesture camera. Make switching cameras straightforward without navigating into Settings. Cycling through cameras with a preview on the Home screen is acceptable; an optional Show All / Hide control could display multiple previews temporarily. Avoid keeping all cameras and previews running continuously, to reduce computation and GPU load. Verify device availability and actual resource costs.

The user currently uses a camera for gesture control that is separate from the camera used with OBS and Zoom. This allows hand movements outside the view of the person on Zoom. Preserve that flexibility and investigate camera access and sharing limitations.

## Starting point and next step

- The supplied Hand Gesture Control README describes custom gestures and keyboard shortcuts; the supplied notices identify the application's code as MIT licensed. Its dependencies have their own licences.
- Candidate source: [HandGestureSoftware](https://github.com/Agni-glitch/HandGestureSoftware).
- [OBS Libre Macros](https://github.com/ogmkp/obs-libre-macros) is one previously identified candidate for source-specific Interact access; compatibility and suitability remain unverified.
- First collect the user's ideas in this document. Next, organise and research the options, then make decisions together. The OBS plugin is the current preferred direction, with technical feasibility and licensing still to be verified; no implementation or specific module is approved by this document.

## 6. Research findings and integration-first strategy

The user explicitly prioritizes assembling existing, proven components over building replacements. Reuse existing libraries, interfaces, recognition algorithms, UI patterns and build infrastructure wherever practical. Custom code is for adapters, orchestration, missing functionality and integration. Compare maturity, maintenance, compatibility and licensing before adopting any candidate. Do not rewrite a working component merely to make it native to OBS.

### Candidate components and answers to research questions

| Area | Candidate / finding | Remaining verification |
| --- | --- | --- |
| OBS plugin and installation | [Official OBS plugin template](https://github.com/obsproject/obs-plugintemplate), [frontend API](https://docs.obsproject.com/reference-frontend-api); native Tools menu, Qt windows and docks; independently installed plugin | Installed OBS version, Windows 10 compatibility, packaging and update route |
| Gesture engine | [HandGestureSoftware](https://github.com/Agni-glitch/HandGestureSoftware): reuse capture, MediaPipe detection, recognition, stability, custom poses, calibration, profiles and action mapping; retain existing UI where practical | Inspect actual source and interfaces, determine minimal adapter and reuse boundary |
| Open-source release | Original app MIT; OBS GPL; supplied notices list MediaPipe/model and OpenCV Apache-2.0, Qt/PySide6 and other dependencies under their own terms | Audit actual versions, redistribution obligations, GPL compatibility and process boundaries before release |
| AI access | [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk); expose the same application operations used by the manual UI | Secure authorized local connection and compatibility with target AI clients; MCP is not automatic full application control |
| OBS actions | [OBS WebSocket](https://github.com/obsproject/obs-websocket) and native OBS APIs; prefer direct commands over global simulated keys | Inventory available actions, source types and missing capabilities |
| Browser sources / Triangles | [OBS Browser HID](https://github.com/phedders/obs-browser-hid) is a candidate for source-targeted keyboard events; retain OBS Libre Macros as another candidate | Inspect candidate code, licence, maintenance and OBS compatibility; test focus-independent input, no leakage to foreground apps, and all relevant Triangles shortcuts; add a Triangles adapter only if needed |
| Cameras | Windows camera enumeration and existing capture engine; select one active camera, optional temporary previews | Stable device identification, camera sharing with OBS/Zoom, unplug/reconnect and failure handling |
| Performance | Existing README documents 640x480 default, frame skipping, FPS cap and no-preview CLI options; developer measured 11–20 ms typical detection on their machine | Benchmark on user's Windows 10 i7-6700 / Intel HD 530 with OBS and Zoom; do not assume equivalent performance |
| Startup and feedback | OBS Tools menu, optional auto-start, pause/stop, detachable feedback window or dock | Verify lifecycle, hidden preview resource savings, and clean shutdown |

### Recommended architecture (provisional)

Deliver one OBS plugin experience, with the existing Python gesture engine running as a managed background process if feasible. The plugin manages its lifecycle, settings and direct OBS command routing. Keep the manual interface accessible from OBS Tools and provide optional detachable feedback. AI and manual controls share the same underlying operations. Use authenticated local IPC between components; keep camera processing local. A separate process is preferred initially to preserve Python reuse and isolate engine failures, not to create a second user-facing application. Compare this with an in-process implementation only if evidence warrants it.

### Incremental implementation plan

Each phase must deliver a usable benefit and pass relevant validation before proceeding.

1. Reuse and compatibility audit: inventory existing source, APIs, licences and installed OBS version; select components and document exact versions. Deliver a reproducible integration recipe and component decision record.
2. Direct source control: test existing OBS commands and browser-source input with Triangles, without gestures or foreground keyboard leakage. Deliver working source-targeted control.
3. Gesture integration: connect the existing recognition and mapping engine to those commands, preserving custom gestures and practice mode. Deliver usable gesture-driven presentations.
4. OBS packaging and interface: integrate lifecycle and Tools menu entry, retain manual settings, add camera switching, optional previews and feedback. Deliver a single installable OBS plugin experience.
5. AI integration: expose shared operations through MCP, verify authorized access and manual parity. Deliver optional AI configuration and control.
6. Release validation: measure resource use alongside OBS/Zoom, verify failure recovery, installation/uninstallation, licensing notices and open-source distribution readiness.

No implementation or hardware testing has occurred yet. The candidate integrations are not final selections; verify them before adopting. Do not choose specific hand poses now.

For assigned work, freely use my computer or GitHub Actions on public repositories when execution is free. Never use paid computing or consume limited computing allowances without my explicit permission for that specific task.

Technical references:
- https://docs.github.com/en/billing/concepts/product-billing/github-actions
- https://docs.github.com/en/actions/concepts/runners/github-hosted-runners
- https://docs.github.com/en/actions/concepts/runners/self-hosted-runners
