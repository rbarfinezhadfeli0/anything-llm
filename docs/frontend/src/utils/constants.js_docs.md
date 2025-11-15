# Documentation: frontend/src/utils/constants.js

## File Metadata

- **Path**: `frontend/src/utils/constants.js`
- **Size**: 1925 characters, 61 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
export const API_BASE = import.meta.env.VITE_API_BASE || "/api";
export const ONBOARDING_SURVEY_URL = "https://onboarding.anythingllm.com";

export const AUTH_USER = "anythingllm_user";
export const AUTH_TOKEN = "anythingllm_authToken";
export const AUTH_TIMESTAMP = "anythingllm_authTimestamp";
export const COMPLETE_QUESTIONNAIRE = "anythingllm_completed_questionnaire";
export const SEEN_DOC_PIN_ALERT = "anythingllm_pinned_document_alert";
export const SEEN_WATCH_ALERT = "anythingllm_watched_document_alert";
export const LAST_VISITED_WORKSPACE = "anythingllm_last_visited_workspace";

export const APPEARANCE_SETTINGS = "anythingllm_appearance_settings";

export const OLLAMA_COMMON_URLS = [
  "http://127.0.0.1:11434",
  "http://host.docker.internal:11434",
  "http://172.17.0.1:11434",
];

export const LMSTUDIO_COMMON_URLS = [
  "http://localhost:1234/v1",
  "http://127.0.0.1:1234/v1",
  "http://host.docker.internal:1234/v1",
  "http://172.17.0.1:1234/v1",
];

export const KOBOLDCPP_COMMON_URLS = [
  "http://127.0.0.1:5000/v1",
  "http://localhost:5000/v1",
  "http://host.docker.internal:5000/v1",
  "http://172.17.0.1:5000/v1",
];

export const LOCALAI_COMMON_URLS = [
  "http://127.0.0.1:8080/v1",
  "http://localhost:8080/v1",
  "http://host.docker.internal:8080/v1",
  "http://172.17.0.1:8080/v1",
];

export const DPAIS_COMMON_URLS = [
  "http://127.0.0.1:8553/v1/openai",
  "http://0.0.0.0:8553/v1/openai",
  "http://localhost:8553/v1/openai",
  "http://host.docker.internal:8553/v1/openai",
];

export const NVIDIA_NIM_COMMON_URLS = [
  "http://127.0.0.1:8000/v1/version",
  "http://localhost:8000/v1/version",
  "http://host.docker.internal:8000/v1/version",
  "http://172.17.0.1:8000/v1/version",
];

export function fullApiUrl() {
  if (API_BASE !== "/api") return API_BASE;
  return `${window.location.origin}/api`;
}

export const POPUP_BROWSER_EXTENSION_EVENT = "NEW_BROWSER_EXTENSION_CONNECTION";

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript file
**Exports**: 18 export statements

## Detailed Walkthrough

### Function: `fullApiUrl`
Defined at character position 1731


## Examples and Usage

**Exported members**: API_BASE, ONBOARDING_SURVEY_URL, AUTH_USER, AUTH_TOKEN, AUTH_TIMESTAMP, COMPLETE_QUESTIONNAIRE, SEEN_DOC_PIN_ALERT, SEEN_WATCH_ALERT, LAST_VISITED_WORKSPACE, APPEARANCE_SETTINGS, OLLAMA_COMMON_URLS, LMSTUDIO_COMMON_URLS, KOBOLDCPP_COMMON_URLS, LOCALAI_COMMON_URLS, DPAIS_COMMON_URLS, NVIDIA_NIM_COMMON_URLS, fullApiUrl, POPUP_BROWSER_EXTENSION_EVENT

Example usage:
```javascript
import { API_BASE } from './constants';
// Use API_BASE here
```


## Performance and Security Notes

⚠️ **Hardcoded Secrets**: Potential security concern detected

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `frontend/src/utils/constants.js`
- Test file: `frontend/src/utils/constants.js`
- Test file: `frontend/src/utils/constants.js`