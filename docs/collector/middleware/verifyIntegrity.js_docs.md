# Documentation: collector/middleware/verifyIntegrity.js

## File Metadata

- **Path**: `collector/middleware/verifyIntegrity.js`
- **Size**: 902 characters, 26 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
const { CommunicationKey } = require("../utils/comKey");
const RuntimeSettings = require("../utils/runtimeSettings");
const runtimeSettings = new RuntimeSettings();

function verifyPayloadIntegrity(request, response, next) {
  const comKey = new CommunicationKey();
  if (process.env.NODE_ENV === "development") {
    comKey.log('verifyPayloadIntegrity is skipped in development.');
    runtimeSettings.parseOptionsFromRequest(request);
    next();
    return;
  }

  const signature = request.header("X-Integrity");
  if (!signature) return response.status(400).json({ msg: 'Failed integrity signature check.' })

  const validSignedPayload = comKey.verify(signature, request.body);
  if (!validSignedPayload) return response.status(400).json({ msg: 'Failed integrity signature check.' });

  runtimeSettings.parseOptionsFromRequest(request);
  next();
}

module.exports = {
  verifyPayloadIntegrity
}
```

## High-Level Overview

**Purpose**: CommonJS module

## Detailed Walkthrough

### Function: `verifyPayloadIntegrity`
Defined at character position 166


## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `collector/middleware/verifyIntegrity.js`
- Test file: `collector/middleware/verifyIntegrity.js`
- Test file: `collector/middleware/verifyIntegrity.js`