# 03 — Cloud

Cloud provider fundamentals: the landscape of providers, the core service categories every one of them offers, the serverless model, and how the whole thing is billed and secured. Part of the [[devops/index|DevOps curriculum]].

The AWS-specific deep reference predates this pass; the fundamentals and serverless notes were added to give the section provider-agnostic grounding before the AWS specifics.

## Reading order

1. [[devops/08-cloud/01-cloud-fundamentals|Cloud Fundamentals]] — **[Beginner → Intermediate]** — what "the cloud" is, the AWS/Azure/GCP landscape, the core service categories (compute, storage, network, database), the shared-responsibility model, and how billing works
2. [[devops/08-cloud/02-serverless|Serverless]] — **[Intermediate]** — FaaS (Lambda, Azure/GCP Functions), managed containers, and when serverless is and isn't the right call
3. [[devops/08-cloud/03-object-storage-and-direct-uploads|Object Storage & Direct Uploads]] — **[Intermediate]** — S3-compatible storage, presigned browser uploads, CORS vs public access, and why egress drives the provider choice
4. [[devops/08-cloud/04-cloud-databases|Cloud Databases]]: managed databases in the cloud and choosing one. *Coming soon.*
5. [[devops/08-cloud/05-cloud-migration-management-and-cost|Cloud Migration, Management and Cost]]: moving to the cloud, the management tools, and keeping the bill down. *Coming soon.*
6. [[devops/08-cloud/06-edge-computing-and-multi-cloud|Edge Computing and Multi-Cloud]]: computing near the user, and using more than one cloud. *Coming soon.*
4. [[devops/08-cloud/aws-cloud-reference|AWS Reference]] — **[Intermediate]** — the existing AWS-specific deep reference (EC2, S3, IAM, VPC, and friends)

## Related
- [[devops/10-orchestration/index|Orchestration]] — managed Kubernetes runs on these providers
- [[devops/11-delivery-and-advanced/04-cloud-design-patterns|Cloud Design Patterns]] — architecting *on* the cloud for resilience and scale
- [[devops/index|DevOps curriculum map]]
