# Documentation: cloud-deployments/helm/charts/anythingllm/templates/pvc.yaml

## File Metadata

- **Path**: `cloud-deployments/helm/charts/anythingllm/templates/pvc.yaml`
- **Size**: 1028 characters, 33 lines
- **Extension**: `.yaml`
- **Type**: Text file

## Original Source

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  {{- if .Values.persistentVolume.annotations }}
  annotations:
{{ toYaml .Values.persistentVolume.annotations | indent 4 }}
  {{- end }}
  labels:
    {{- include "anythingllm.labels" . | nindent 4 }}
    {{- with .Values.persistentVolume.labels }}
       {{- toYaml . | nindent 4 }}
    {{- end }}
  name: {{ include "anythingllm.fullname" . }}-storage-claim
spec:
  accessModes:
    {{- toYaml .Values.persistentVolume.accessModes | nindent 4 }}
{{- if .Values.persistentVolume.storageClass }}
{{- if (eq "-" .Values.persistentVolume.storageClass) }}
  storageClassName: ""
{{- else }}
  storageClassName: "{{ .Values.persistentVolume.storageClass }}"
{{- end }}
{{- end }}
  resources:
    requests:
      storage: {{ .Values.persistentVolume.size }}
{{- if .Values.persistentVolume.volumeName }}
  volumeName: "{{ .Values.persistentVolume.volumeName }}"
{{- end -}}
  {{- with .Values.persistentVolume.selector }}
  selector:
    {{- toYaml . | nindent 4 }}
  {{- end }}
```

## High-Level Overview

**Purpose**: Configuration file

## Detailed Walkthrough

Detailed structural analysis not available for this file type.

## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `cloud-deployments/helm/charts/anythingllm/templates/pvc.yaml`
- Test file: `cloud-deployments/helm/charts/anythingllm/templates/pvc.yaml`
- Test file: `cloud-deployments/helm/charts/anythingllm/templates/pvc.yaml`
- Test file: `cloud-deployments/helm/charts/anythingllm/templates/pvc.yaml`