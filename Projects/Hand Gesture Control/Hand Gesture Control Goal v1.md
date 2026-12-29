# Hand Gesture Control Goal

## Purpose

Develop the ideas for making Hand Gesture Control more useful with AI assistants, OBS and the Triangles presentation. This document records the ideas for discussion; the design and implementation are not yet decided.

## 1. AI access and control

Find a high-quality, widely used standard or reusable module that allows ChatGPT and other AI assistants to connect to, operate and control the application internally. Review existing modules already used in the user's projects as well as external alternatives. Consider how an assistant could run the program, inspect its state and control its features. Investigate what different AI systems actually support before selecting an approach.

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

## 4. Architecture question

Compare these paths before deciding:

1. Extend the existing standalone Hand Gesture Control application with OBS integration.
2. Create an OBS plugin using suitable code, software and design ideas from Hand Gesture Control.
3. Combine a standalone gesture application with an OBS plugin or other bridge.

Investigate whether OBS is open source, licensing and compatibility, ease of use, performance, camera handling, maintainability, and what each option can actually control. The preferred approach is an open decision.

## 5. Camera selection on the home screen

Add a small box or preview for each functioning camera on the Home screen, so the user can see whether each camera works and click one to select it as the active gesture camera. Make switching cameras straightforward without navigating into Settings.

The user currently uses a camera for gesture control that is separate from the camera used with OBS and Zoom. This allows hand movements outside the view of the person on Zoom. Preserve that flexibility and investigate camera access and sharing limitations.

## Starting point and next step

- The supplied Hand Gesture Control README describes custom gestures and keyboard shortcuts; the supplied notices identify the application's code as MIT licensed. Its dependencies have their own licences.
- Candidate source: [HandGestureSoftware](https://github.com/Agni-glitch/HandGestureSoftware).
- [OBS Libre Macros](https://github.com/ogmkp/obs-libre-macros) is one previously identified candidate for source-specific Interact access; compatibility and suitability remain unverified.
- First collect the user's ideas in this document. Next, organise and research the options, then make decisions together. No implementation or specific module is approved by this document.
