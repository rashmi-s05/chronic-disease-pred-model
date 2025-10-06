# Sagemaker Execution Role
resource "aws_iam_role" "sagemaker_execution_role" {
    name = "sagemaker-excution-role"

    assume_role_policy = jsonencode({
        Version = "2012-10-17"
        Statement = [
            {
                Effect = "Allow",
                Principal = { Service = "sagemaker.amazonaws.com"},
                Action = "sts:AssumeRole"
            }
        ]
    })
}

resource "aws_iam_role_policy_attachment" "sagemaker_policy" {
    role = aws_iam_role.sagemaker_execution_role.name
    policy_arn = "arn:aws:iam::aws:policy/AmazonSageMakerFullAccess"
}


# Terraform Deployment Role
resource "aws_iam_role" "terraform_deploy_role" {
    name = "terraform-deployment-role"
    
    assume_role_policy = jsonencode({
        Version = "2012-10-17"
        Statement = [
            {
                Effect = "Allow",
                Principal = { Service = "ec2.amazonaws.com" },
                Action = "sts:AssumeRole"
            }            
        ]
    })
}

 resource "aws_iam_role_policy_attachment" "terraform_admin" {
    role = aws_iam_role.terraform_deploy_role.name
    policy_arn = "arn:aws:iam::aws:policy/AdministratorAccess"
 }


 # GitHub Actions OIDC Role
resource "aws_iam_openid_connect_provider" "github" {
    url            = "https://token.actions.githubusercontent.com"
    client_id_list = ["sts.amazonaws.com"]
    thumbprint_list = ["6938fd4d98bab03faadb97b34396831e3780aea1"] 
}

resource "aws_iam_role" "github_action_role" {
    name = "github-actions-sagemaker-deployer"

    assume_role_policy = jsonencode({
        Version = "2012-10-17"
        Statement = [
            {
                Effect = "Allow",
                Principal = {
                    Federated = aws_iam_openid_connect_provider.githun.arn
                },
                Action = "sts:AssumeRoleWithWebIdentity",
                Condition = {
                    StringLike = {
                        "token.actions.githubusercontent.com:sub" = "repo:rashmi-s05/chronic-disease-pred-model:*"
                    }
                }
            }
        ]
    })
}

resource "aws_iam_role_policy_attachment" "github_atatch_policy" {
    role = aws.aws_iam_role.github_action_role.name
    policy_arn = "arn:aws:iam::aws:policy/AdministratorAccess"
}
