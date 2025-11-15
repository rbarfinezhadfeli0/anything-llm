# Documentation: server/utils/middleware/validApiKey.js

## File Metadata

- **Path**: `server/utils/middleware/validApiKey.js`
- **Size**: 706 characters, 30 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
const { ApiKey } = require("../../models/apiKeys");
const { SystemSettings } = require("../../models/systemSettings");

async function validApiKey(request, response, next) {
  const multiUserMode = await SystemSettings.isMultiUserMode();
  response.locals.multiUserMode = multiUserMode;

  const auth = request.header("Authorization");
  const bearerKey = auth ? auth.split(" ")[1] : null;
  if (!bearerKey) {
    response.status(403).json({
      error: "No valid api key found.",
    });
    return;
  }

  if (!(await ApiKey.get({ secret: bearerKey }))) {
    response.status(403).json({
      error: "No valid api key found.",
    });
    return;
  }

  next();
}

module.exports = {
  validApiKey,
};

```

## High-Level Overview

**Purpose**: CommonJS module

## Detailed Walkthrough

### Function: `validApiKey`
Defined at character position 120


## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `server/utils/middleware/validApiKey.js`
- Test file: `server/utils/middleware/validApiKey.js`
- Test file: `server/utils/middleware/validApiKey.js`