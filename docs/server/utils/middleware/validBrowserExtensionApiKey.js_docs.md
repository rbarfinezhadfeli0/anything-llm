# Documentation: server/utils/middleware/validBrowserExtensionApiKey.js

## File Metadata

- **Path**: `server/utils/middleware/validBrowserExtensionApiKey.js`
- **Size**: 978 characters, 37 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
const {
  BrowserExtensionApiKey,
} = require("../../models/browserExtensionApiKey");
const { SystemSettings } = require("../../models/systemSettings");
const { User } = require("../../models/user");

async function validBrowserExtensionApiKey(request, response, next) {
  const multiUserMode = await SystemSettings.isMultiUserMode();
  response.locals.multiUserMode = multiUserMode;

  const auth = request.header("Authorization");
  const bearerKey = auth ? auth.split(" ")[1] : null;
  if (!bearerKey) {
    response.status(403).json({
      error: "No valid API key found.",
    });
    return;
  }

  const apiKey = await BrowserExtensionApiKey.validate(bearerKey);
  if (!apiKey) {
    response.status(403).json({
      error: "No valid API key found.",
    });
    return;
  }

  if (multiUserMode) {
    response.locals.user = await User.get({ id: apiKey.user_id });
  }

  response.locals.apiKey = apiKey;
  next();
}

module.exports = { validBrowserExtensionApiKey };

```

## High-Level Overview

**Purpose**: CommonJS module

## Detailed Walkthrough

### Function: `validBrowserExtensionApiKey`
Defined at character position 201


## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `server/utils/middleware/validBrowserExtensionApiKey.js`
- Test file: `server/utils/middleware/validBrowserExtensionApiKey.js`
- Test file: `server/utils/middleware/validBrowserExtensionApiKey.js`