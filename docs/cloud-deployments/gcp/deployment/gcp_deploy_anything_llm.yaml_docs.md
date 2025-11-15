# Documentation: cloud-deployments/gcp/deployment/gcp_deploy_anything_llm.yaml

## File Metadata

- **Path**: `cloud-deployments/gcp/deployment/gcp_deploy_anything_llm.yaml`
- **Size**: 1803 characters, 46 lines
- **Extension**: `.yaml`
- **Type**: Text file

## Original Source

```yaml
resources:  
  - name: anything-llm-instance  
    type: compute.v1.instance  
    properties:  
      zone: us-central1-a  
      machineType: zones/us-central1-a/machineTypes/n1-standard-1  
      disks:  
        - deviceName: boot  
          type: PERSISTENT  
          boot: true  
          autoDelete: true  
          initializeParams:  
            sourceImage: projects/ubuntu-os-cloud/global/images/family/ubuntu-2004-lts  
            diskSizeGb: 10  
      networkInterfaces:  
        - network: global/networks/default  
          accessConfigs:  
            - name: External NAT  
              type: ONE_TO_ONE_NAT  
      metadata:  
        items:  
          - key: startup-script  
            value: |  
              #!/bin/bash  
              # check output of userdata script with sudo tail -f /var/log/cloud-init-output.log  

              sudo apt-get update  
              sudo apt-get install -y docker.io  
              sudo usermod -a -G docker ubuntu
              sudo systemctl enable docker  
              sudo systemctl start docker  

              mkdir -p /home/anythingllm
              touch /home/anythingllm/.env
              sudo chown -R ubuntu:ubuntu /home/anythingllm
               
              sudo docker pull mintplexlabs/anythingllm
              sudo docker run -d -p 3001:3001 --cap-add SYS_ADMIN -v /home/anythingllm:/app/server/storage -v /home/anythingllm/.env:/app/server/.env -e STORAGE_DIR="/app/server/storage" mintplexlabs/anythingllm
              echo "Container ID: $(sudo docker ps --latest --quiet)"  

              export ONLINE=$(curl -Is http://localhost:3001/api/ping | head -n 1|cut -d$' ' -f2)  
              echo "Health check: $ONLINE"  

              echo "Setup complete! AnythingLLM instance is now online!"  


```

## High-Level Overview

**Purpose**: Configuration file
**Exports**: 1 export statements

## Detailed Walkthrough

Detailed structural analysis not available for this file type.

## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `cloud-deployments/gcp/deployment/gcp_deploy_anything_llm.yaml`
- Test file: `cloud-deployments/gcp/deployment/gcp_deploy_anything_llm.yaml`
- Test file: `cloud-deployments/gcp/deployment/gcp_deploy_anything_llm.yaml`
- Test file: `cloud-deployments/gcp/deployment/gcp_deploy_anything_llm.yaml`