output "url" {
  description = "Aplicación (esperar unos 10 minutos tras el apply)"
  value       = "https://${replace(aws_eip.app.public_ip, ".", "-")}.sslip.io"
}

output "consola_del_servidor" {
  value = "aws ssm start-session --target ${aws_instance.app.id} --region ${var.region}"
}
