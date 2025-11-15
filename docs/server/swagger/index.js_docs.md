# Documentation: server/swagger/index.js

## File Metadata

- **Path**: `server/swagger/index.js`
- **Size**: 896 characters, 28 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
function waitForElm(selector) {
  return new Promise(resolve => {
    if (document.querySelector(selector)) {
      return resolve(document.querySelector(selector));
    }

    const observer = new MutationObserver(mutations => {
      if (document.querySelector(selector)) {
        resolve(document.querySelector(selector));
        observer.disconnect();
      }
    });

    observer.observe(document.body, {
      childList: true,
      subtree: true
    });
  });
}

// Force change the Swagger logo in the header
waitForElm('.topbar-wrapper').then((elm) => {
  if (window.SWAGGER_DOCS_ENV === 'development') {
    elm.innerHTML = `<img href='${window.location.origin}' src='http://localhost:3000/public/anything-llm-light.png' width='200'/>`
  } else {
    elm.innerHTML = `<img href='${window.location.origin}' src='${window.location.origin}/anything-llm-light.png' width='200'/>`
  }
});
```

## High-Level Overview

**Purpose**: JavaScript/TypeScript file

## Detailed Walkthrough

### Function: `waitForElm`
Defined at character position 0


## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

⚠️ **XSS Risk**: Potential security concern detected

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `server/swagger/index.js`
- Test file: `server/swagger/index.js`
- Test file: `server/swagger/index.js`