# Documentation: collector/utils/http/index.js

## File Metadata

- **Path**: `collector/utils/http/index.js`
- **Size**: 781 characters, 36 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
process.env.NODE_ENV === "development"
  ? require("dotenv").config({ path: `.env.${process.env.NODE_ENV}` })
  : require("dotenv").config();

function reqBody(request) {
  return typeof request.body === "string"
    ? JSON.parse(request.body)
    : request.body;
}

function queryParams(request) {
  return request.query;
}

/**
 * Validates if the provided baseUrl is a valid URL at all.
 * - Does not validate if the URL is reachable or accessible.
 * - Does not do any further validation of the URL like `validURL` in `utils/url/index.js`
 * @param {string} baseUrl
 * @returns {boolean}
 */
function validBaseUrl(baseUrl) {
  try {
    new URL(baseUrl);
    return true;
  } catch (e) {
    return false;
  }
}

module.exports = {
  reqBody,
  queryParams,
  validBaseUrl,
};

```

## High-Level Overview

**Purpose**: CommonJS module

## Detailed Walkthrough

### Function: `reqBody`
Defined at character position 143

### Function: `queryParams`
Defined at character position 267

### Function: `validBaseUrl`
Defined at character position 596
```
/**
 * Validates if the provided baseUrl is a valid URL at all.
 * - Does not validate if the URL is reachable or accessible.
 * - Does not do any further validation of the URL like `validURL` in `utils/url/index.js`
 * @param {string} baseUrl
 * @returns {boolean}
 */
```


## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `collector/utils/http/index.js`
- Test file: `collector/utils/http/index.js`
- Test file: `collector/utils/http/index.js`