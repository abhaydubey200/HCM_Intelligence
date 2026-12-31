output "app_security_group_id" {
  value = aws_security_group.app.id
}

output "alb_dns_name" {
  value = aws_lb.this.dns_name
}

output "alarm_topic_arn" {
  value = aws_sns_topic.alarms.arn
}

output "cluster_name" {
  value = aws_ecs_cluster.this.name
}
