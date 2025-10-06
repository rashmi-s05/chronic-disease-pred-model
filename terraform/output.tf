output "endpoint_name" { value = aws_sagemaker_endpoint.chronic_endpoint.name }
output "model_bucket_name" { value = aws_s3_bucket.sagemaker_model_bucket.bucket }
output "sagemaker_role_arn" { value = aws_iam_role.sagemaker_execution_role.arn }
