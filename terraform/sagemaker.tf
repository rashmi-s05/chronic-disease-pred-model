variable "model_data_url" { type = string }
variable "image_uri" { type = string }
variable "model_name" { default = "chronic-disease-model" }


resource "aws_sagemaker_model" "chronic_model" {
    name = var.model_name
    execution_role_arn = aws_iam_role.sagemaker_execution_role.arn

    primary_container = {
        image = var.image_uri
        model_data_url = var.model_data_url
    }
}

resource "aws_sagemaker_endpoint_configuration" "chronic_endpoint_config" {
    name = "${var.model_name}-endpoint-config"
    
    production_variants {
        variant_name = "AllTraffic"
        model_name = aws_sagemaker_model.chronic_disease.name
        initial_instance_count = 1
        instance_type = "ml.t2.medium"
    }
}

resource "aws_sagemaker_endpoint" "chronic_endpoint" {
    name = "${var.model_name}-endpoint"
    endpoint_config_name = aws_sagemaker_endpoint_configuration.chronic_endpoint_config.name
}
