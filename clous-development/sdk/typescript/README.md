# Clous TypeScript SDK

```ts
import { ClousClient } from "@clous/sdk";

const client = new ClousClient({ apiKey: process.env.CLOUS_API_KEY });
const info = await client.info();
```

The client uses `fetch` and works in modern Node runtimes and browser-like agent hosts that provide fetch.
