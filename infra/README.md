# Despliegue en AWS con Terraform

## Qué necesita quien despliega
1. Una cuenta de AWS (el registro pide una tarjeta).
2. Una clave de API de OpenAI con saldo. Se cobra aparte de AWS.

## Pasos (sin instalar nada en el computador)
1. Iniciar sesión en la consola de AWS. La plantilla usa la región activa de la consola.
2. Abrir **CloudShell** (icono `>_` en la barra superior).
3. Clonar el proyecto y desplegar:

       git clone https://github.com/r0bins0nurreg07/KnowledgeHub-AI-Plataforma-Multimodal-RAG.git
       cd KnowledgeHub-AI-Plataforma-Multimodal-RAG
       bash infra/desplegar.sh

4. Pegar la clave de OpenAI, revisar el plan y escribir `yes`.
5. Esperar unos 10 minutos y abrir la URL que muestra `url`.

## Al terminar
    bash infra/desplegar.sh destroy

Elimina todo y detiene el consumo. Borra también los datos.

## Qué se crea
VPC con subred pública, grupo de seguridad (solo 80 y 443), IP fija, una instancia EC2 con Docker
(React + Caddy, FastAPI, PostgreSQL y Qdrant), bucket privado con el código, secretos cifrados en
Parameter Store y un rol IAM de solo lectura para esos recursos (más administración por SSM).

## Costo
Las cuentas nuevas reciben créditos (USD 100, ampliables a 200) válidos en el plan gratuito por
hasta 6 meses. La instancia, el disco y la IP pública consumen esos créditos; no es gratis sin límite.

## Si algo falla
Conectarse con el comando `consola_del_servidor` (o EC2 > Connect > Session Manager) y revisar
`sudo cat /var/log/knowledgehub-setup.log`.

El archivo `terraform.tfstate` contiene secretos: no compartirlo ni subirlo a Git.
