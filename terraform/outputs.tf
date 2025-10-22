output "controller_public_ip" {
  value       = aws_eip.controller_eip.public_ip
  description = "Controller Elastic IP"
}

output "swarm_manager_public_ip" {
  value       = aws_eip.swarm_manager_eip.public_ip
  description = "Swarm Manager Elastic IP"
}

output "swarm_worker_a_public_ip" {
  value       = aws_eip.swarm_worker_a_eip.public_ip
  description = "Swarm Worker A Elastic IP"
}

output "swarm_worker_b_public_ip" {
  value       = aws_eip.swarm_worker_b_eip.public_ip
  description = "Swarm Worker B Elastic IP"
}

output "private_key_path" {
  value       = local_file.private_key.filename
  description = "Path to private key"
}

output "security_group_id" {
  value       = aws_security_group.devops_sg.id
  description = "Security Group ID"
}
