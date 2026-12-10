# Creative Programming — classroom example learning index

Received 2026-12-10. Seven original archives were checked for ZIP integrity and inspected statically: 13 C# files (including two versions of ScreenManager), 3 Unity scenes and 1 prefab. Original instructor code and assets are private, not redistributed here. No Unity execution or compilation has been verified.

| Class | Example focus | Original study exercise |
|---|---|---|
| 00 | Editor, scenes, components (slides) | Explain relationships between GameObject and components. |
| 01 | Movement, collision, coin and timer UI, scene reload | Trace velocity, grounding, contacts, triggers, formatted numbers and lifecycle; identify reference and collision edge cases. |
| 02 | Tab selection, button highlight and arrays | Trace a selected index; compare the two separate tab-controller versions; identify redundant activation and array mismatch. |
| 03 | Panel switching, idle timer and scene events | Trace Start, OnEnable, Update and timed return to the first panel; inspect event binding. |
| 04 | Serializable information, prefab-based UI and event listeners | Trace instantiation, assignment, listener setup, click and display; identify missing references. |
| 05 | Mixer volume and slider | Calculate logarithmic volume mapping and explain zero-input and parameter-name issues. |
| 06 | Fade coroutine, curve evaluation and alpha | Trace interruption, frame-by-frame interpolation and final alpha. The sine-wave movement is explicitly optional in the original instructor comments. |
| 07 | Build profiles and player settings (slides) | Explain build configuration and runtime testing. |

The tab-controller archives contain different versions of the same class name: keep them in separate exercises/projects or use one version at a time. The supplied scene/prefab files are not complete Unity projects; Inspector references and dependencies may need to be restored. Do not silently fix teacher examples or call inferred improvements official material.

Study order: D16 Classes 00–01; D17 Classes 02–03; D18 Classes 04–05; D19 Classes 06–07. D20/D24 original mocks, D21 joint diagnostic, D27 independent corrections and verification. Each session includes multiple choice, written engine explanations and code analysis/error identification. All public practice is newly authored, not copied from the original archives.

**Learner priority (2026-12-10): Class 04 — Prefabs and Creating UI from Data, especially data-driven instantiation.** Read pp. 13–22 and the original InfoButton/InfoClass, InfoSpawner and InfoWindow scripts; trace InfoClass[] → foreach → Instantiate with Canvas parent → component lookup → assign data/window references → Start registers click and sets label → Clicked → ShowInfo updates shared panel. Practice independently creating at least three data-driven buttons under Scroll View Content, explaining serializable data, references, layout and Destroy vs SetActive. Include targeted MCQ, written explanation and code tracing/error identification in D20/D24; retest implementation in D27. Keep all other classes, courses and scheduled sessions unchanged. This priority reflects learner preference, not confirmed exam weighting.
