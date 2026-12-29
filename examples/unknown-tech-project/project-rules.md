# Project-Specific Rules — beacon-elixir

- Keep notification delivery handlers inside `lib/beacon/notifications/`.
- Consult official Phoenix and HexDocs before adding new GenServer callbacks or Plug middleware.
- Do not introduce external message brokers unless explicitly approved.
