# apps/mobile

The React Native application (TypeScript).

**Responsibilities**
- Render screens and user flows for the Keto app.
- Call backend endpoints using a generated client placed in `src/api/`.
- Manage local state, caching, and offline behavior (e.g., via React Query and a local DB later).

**What it is not**
- No server code, migrations, or DB access. Keep logic device-side only.
