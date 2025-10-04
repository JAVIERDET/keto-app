# infra/k8s (placeholder)

Kubernetes manifests and Helm values for staging/production.
Not used in local dev, but structured so promotion to K8s is straightforward.

**Later**
- Add a shared Helm chart and per-env `values.yaml`.
- Wire secrets via External Secrets / doppler.
