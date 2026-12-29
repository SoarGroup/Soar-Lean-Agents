# Low cabinets and drawers (v2.71)

An open cabinet, drawer or fridge below the height in thor-soar/elaborations/mobile.soar keeps Thor-Soar from walking. These 42 tasks put one object, or two one after the other, into such a container.

- tasks.soar: source it after the library's thor.soar, and choose a task with ^flags.desired-selection. The handles are those of THOR-Soar's scene configs/aaron-dev/scenes/kitchen2.json in its internal simulator.
- results.txt: v2.69 and v2.71, with the view frustum off and on, at most 500 decisions.

With re-identification on, every task stops in find-object, before and after, because the goals name objects by handle.
