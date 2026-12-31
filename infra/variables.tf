variable "openai_api_key" {
  description = "Clave de OpenAI con saldo (no es parte de AWS)"
  type        = string
  sensitive   = true
}

variable "region" {
  type    = string
  default = "us-east-1"
}

variable "name" {
  type    = string
  default = "knowledgehub"
}

variable "instance_type" {
  description = "Tipo elegible en la capa gratuita para cuentas nuevas"
  type        = string
  default     = "t3.small"
}

variable "allow_registration" {
  type    = bool
  default = true
}
