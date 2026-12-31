#!/bin/bash
# Pensado para AWS CloudShell: instala Terraform en /tmp y despliega.
set -euo pipefail
cd "$(dirname "$0")"

VERSION=1.9.8
if ! command -v terraform >/dev/null; then
  curl -fsSLo /tmp/tf.zip "https://releases.hashicorp.com/terraform/$VERSION/terraform_${VERSION}_linux_amd64.zip"
  unzip -o /tmp/tf.zip terraform -d /tmp/bin
  export PATH="/tmp/bin:$PATH"
fi

# Los proveedores pesan demasiado para la carpeta personal de CloudShell
export TF_DATA_DIR=/tmp/tfdata

# Usa la región de CloudShell (las cuentas nuevas tienen una sola región asignada)
export TF_VAR_region="${TF_VAR_region:-${AWS_REGION:-us-east-1}}"
echo "Región de despliegue: $TF_VAR_region"

if [ -z "${TF_VAR_openai_api_key:-}" ]; then
  read -rsp "Clave de OpenAI: " TF_VAR_openai_api_key; echo
  export TF_VAR_openai_api_key
fi

terraform init
terraform "${1:-apply}"
