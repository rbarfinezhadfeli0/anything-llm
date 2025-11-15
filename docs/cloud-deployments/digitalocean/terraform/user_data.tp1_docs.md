# Documentation: cloud-deployments/digitalocean/terraform/user_data.tp1

## File Metadata

- **Path**: `cloud-deployments/digitalocean/terraform/user_data.tp1`
- **Size**: 819 characters, 23 lines
- **Extension**: `.tp1`
- **Type**: Text file

## Original Source

```tp1
#!/bin/bash  
# check output of userdata script with sudo tail -f /var/log/cloud-init-output.log 
  
sudo apt-get update  
sudo apt-get install -y docker.io  
sudo usermod -a -G docker ubuntu
  
sudo systemctl enable docker  
sudo systemctl start docker  
  
mkdir -p /home/anythingllm
cat <<EOF >/home/anythingllm/.env
${env_content}
EOF

sudo docker pull mintplexlabs/anythingllm
sudo docker run -d -p 3001:3001 --cap-add SYS_ADMIN -v /home/anythingllm:/app/server/storage -v /home/anythingllm/.env:/app/server/.env -e STORAGE_DIR="/app/server/storage" mintplexlabs/anythingllm
echo "Container ID: $(sudo docker ps --latest --quiet)"  
  
export ONLINE=$(curl -Is http://localhost:3001/api/ping | head -n 1|cut -d$' ' -f2)  
echo "Health check: $ONLINE"  
echo "Setup complete! AnythingLLM instance is now online!"  

```

## High-Level Overview

**Purpose**: TP1 file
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

- Test file: `cloud-deployments/digitalocean/terraform/user_data.tp1`
- Test file: `cloud-deployments/digitalocean/terraform/user_data.tp1`
- Test file: `cloud-deployments/digitalocean/terraform/user_data.tp1`
- Test file: `cloud-deployments/digitalocean/terraform/user_data.tp1`