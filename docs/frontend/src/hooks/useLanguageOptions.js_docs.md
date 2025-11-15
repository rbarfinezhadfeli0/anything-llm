# Documentation: frontend/src/hooks/useLanguageOptions.js

## File Metadata

- **Path**: `frontend/src/hooks/useLanguageOptions.js`
- **Size**: 598 characters, 21 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
import i18n from "@/i18n";
import { resources as languages } from "@/locales/resources";

export function useLanguageOptions() {
  const supportedLanguages = Object.keys(languages);
  const languageNames = new Intl.DisplayNames(supportedLanguages, {
    type: "language",
  });
  const changeLanguage = (newLang = "en") => {
    if (!Object.keys(languages).includes(newLang)) return false;
    i18n.changeLanguage(newLang);
  };

  return {
    currentLanguage: i18n.language || "en",
    supportedLanguages,
    getLanguageName: (lang = "en") => languageNames.of(lang),
    changeLanguage,
  };
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript file
**Dependencies**: 2 import statements
**Exports**: 1 export statements
**Functions**: 1 function(s) defined

## Detailed Walkthrough

### Function: `useLanguageOptions`
Defined at character position 97

### Function: `changeLanguage`
Defined at character position 280


## Examples and Usage

**Exported members**: useLanguageOptions

Example usage:
```javascript
import { useLanguageOptions } from './useLanguageOptions';
// Use useLanguageOptions here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `@/i18n`
- `@/locales/resources`

## Tests and Validation

- Test file: `frontend/src/hooks/useLanguageOptions.js`
- Test file: `frontend/src/hooks/useLanguageOptions.js`
- Test file: `frontend/src/hooks/useLanguageOptions.js`