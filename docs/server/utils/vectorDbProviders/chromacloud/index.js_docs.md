# Documentation: server/utils/vectorDbProviders/chromacloud/index.js

## File Metadata

- **Path**: `server/utils/vectorDbProviders/chromacloud/index.js`
- **Size**: 863 characters, 30 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
const { CloudClient } = require("chromadb");
const { Chroma } = require("../chroma");

// ChromaCloud works exactly the same as Chroma so we can just extend the
// Chroma class and override the connect method to use CloudClient

const ChromaCloud = {
  ...Chroma,
  name: "ChromaCloud",
  connect: async function () {
    if (process.env.VECTOR_DB !== "chromacloud")
      throw new Error("ChromaCloud::Invalid ENV settings");

    const client = new CloudClient({
      apiKey: process.env.CHROMACLOUD_API_KEY,
      tenant: process.env.CHROMACLOUD_TENANT,
      database: process.env.CHROMACLOUD_DATABASE,
    });

    const isAlive = await client.heartbeat();
    if (!isAlive)
      throw new Error(
        "ChromaCloud::Invalid Heartbeat received - is the instance online?"
      );
    return { client };
  },
};

module.exports.ChromaCloud = ChromaCloud;

```

## High-Level Overview

**Purpose**: CommonJS module
**Classes**: and

## Detailed Walkthrough

Detailed structural analysis not available for this file type.

## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `server/utils/vectorDbProviders/chromacloud/index.js`
- Test file: `server/utils/vectorDbProviders/chromacloud/index.js`
- Test file: `server/utils/vectorDbProviders/chromacloud/index.js`