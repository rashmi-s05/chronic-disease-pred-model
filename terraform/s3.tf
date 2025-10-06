resource "aws_s3_bucket" "sagemaker_model_bucket" {
    bucket = "chronic-disease-model-artifacts-${random_id.bucket_id.hex}"
}

resource "random_id" "bucket_id" { byte_length = 4 }