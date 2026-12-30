# ADR 0002 — Host and controller responsibilities

Accepted as a design boundary for future implementation.

A host outage or loss of connectivity must leave each controller able to enforce
its own safety limits. Essential irrigation operation must work without internet access.

- One Raspberry Pi service will own configuration, scheduling, orchestration, status
  aggregation, the web UI and the API.
- ESP32 controllers will own device I/O and enforce local safety limits independently
  of the host. The host must distinguish requests, acknowledgements and observations.

Keep domain decisions independent of hardware, transport, storage and UI code.
Use simulations for development and automated tests. Define safe states and recovery
behavior before live actuation. Hardware integration requires separate approval.

The scaffold implements neither component. Protocol, persistence, web framework,
firmware toolchain and deployment decisions remain open.
