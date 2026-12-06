# Examples

Automations for each [button mode](button-modes.md). Copy one, change the entity names.

Use the **Event received** trigger (Home Assistant 2026.7 and later) on the button entity.
It fires on every event, even twice the same in a row.

Before Home Assistant 2026.7, trigger on the state of the event entity and check its `event_type`
attribute in a condition.

## Example: Simple

Toggle a light with one press.

```yaml
triggers:
  - trigger: event.received
    target: {entity_id: event.living_room_switch_a0}
    options: {event_type: [single_press]}
actions:
  - action: light.toggle
    target: {entity_id: light.living_room}
```

In the two other modes, use `short_press` instead of `single_press` for the same thing.

## Example: Short and long

A short press toggles a light, a long press turns everything off.

```yaml
triggers:
  - trigger: event.received
    target: {entity_id: event.living_room_switch_a0}
    options: {event_type: [short_press]}
actions:
  - action: light.toggle
    target: {entity_id: light.living_room}
```

```yaml
triggers:
  - trigger: event.received
    target: {entity_id: event.living_room_switch_a0}
    options: {event_type: [long_press]}
actions:
  - action: light.turn_off
    target: {entity_id: all}
```

## Example: Short and hold

A short press toggles a light. Holding dims it while the button is held.

The brightness goes up by 10 % every 0.5 s until you release. Adjust the step and the delay to
your lights: some do not like commands sent too close together.
Copy it on `B1` with `brightness_step_pct: -10` to dim down.

```yaml
mode: restart
triggers:
  - trigger: event.received
    target: {entity_id: event.living_room_switch_b0}
    options: {event_type: [hold_press]}
actions:
  - repeat:
      sequence:
        - action: light.turn_on
          target: {entity_id: light.living_room}
          data: {brightness_step_pct: 10}
        - wait_for_trigger:
            - trigger: event.received
              target: {entity_id: event.living_room_switch_b0}
              options: {event_type: [hold_release]}
          timeout: 0.5
      until: "{{ wait.trigger is not none }}"
```
