terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}
variable "region" { default = "eu-north-1" }
variable "instance_type" { default = "t3.large" }
variable "key_name" { default = "k8s" }
provider "aws" { region = var.region }
resource "aws_security_group" "ai_excel_sg" {
  name = "ai-excel-sg"
  ingress {
    from_port = 22
    to_port = 22
    protocol = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  ingress {
    from_port = 30081
    to_port = 30081
    protocol = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  egress {
    from_port = 0
    to_port = 0
    protocol = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
# Existing EC2 instance is reused; do not apply without checking cost and AMI.
