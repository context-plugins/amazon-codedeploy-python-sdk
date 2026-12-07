<!-- Generated file — do not edit; regenerated with the SDK. -->

# AwsCodedeploy — operations

Accessor: `client.aws_codedeploy` · Source: `amazon_codedeploy/apis/aws_codedeploy.py` · 47 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.aws_codedeploy.add_tags_to_on_premises_instances

- **Route**: `POST /#AddTagsToOnPremisesInstances`
- **Auth**: `sigv4`
- **Signature**: `def add_tags_to_on_premises_instances(x_amz_target: XAmzTargetAwsCodeDeployAwsCodedeployApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddTagsToOnPremisesInstancesErrorBody]`
- **Error**: `AddTagsToOnPremisesInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCodeDeployAwsCodedeployApiOrStr` | `amazon_codedeploy/models/enums/x_amz_target_aws_code_deploy_aws_codedeploy_api.py` |
| `AddTagsToOnPremisesInstancesErrorBody` | `amazon_codedeploy/errors/add_tags_to_on_premises_instances_error.py` |

### client.aws_codedeploy.batch_get_application_revisions

- **Route**: `POST /#BatchGetApplicationRevisions`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_application_revisions(x_amz_target: XAmzTargetBatchGetApplicationRevisionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetApplicationRevisionsErrorBody]`
- **Error**: `BatchGetApplicationRevisionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchGetApplicationRevisionsOrStr` | `amazon_codedeploy/models/enums/x_amz_target_batch_get_application_revisions.py` |
| `BatchGetApplicationRevisionsErrorBody` | `amazon_codedeploy/errors/batch_get_application_revisions_error.py` |

### client.aws_codedeploy.batch_get_applications2

- **Route**: `POST /#BatchGetApplications`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_applications2(x_amz_target: XAmzTargetBatchGetApplicationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetApplications2ErrorBody]`
- **Error**: `BatchGetApplications2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchGetApplicationsOrStr` | `amazon_codedeploy/models/enums/x_amz_target_batch_get_applications.py` |
| `BatchGetApplications2ErrorBody` | `amazon_codedeploy/errors/batch_get_applications2_error.py` |

### client.aws_codedeploy.batch_get_deployment_groups

- **Route**: `POST /#BatchGetDeploymentGroups`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_deployment_groups(x_amz_target: XAmzTargetBatchGetDeploymentGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetDeploymentGroupsErrorBody]`
- **Error**: `BatchGetDeploymentGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchGetDeploymentGroupsOrStr` | `amazon_codedeploy/models/enums/x_amz_target_batch_get_deployment_groups.py` |
| `BatchGetDeploymentGroupsErrorBody` | `amazon_codedeploy/errors/batch_get_deployment_groups_error.py` |

### client.aws_codedeploy.batch_get_deployment_instances

- **Route**: `POST /#BatchGetDeploymentInstances`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_deployment_instances(x_amz_target: XAmzTargetBatchGetDeploymentInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetDeploymentInstancesErrorBody]`
- **Error**: `BatchGetDeploymentInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchGetDeploymentInstancesOrStr` | `amazon_codedeploy/models/enums/x_amz_target_batch_get_deployment_instances.py` |
| `BatchGetDeploymentInstancesErrorBody` | `amazon_codedeploy/errors/batch_get_deployment_instances_error.py` |

### client.aws_codedeploy.batch_get_deployment_targets

- **Route**: `POST /#BatchGetDeploymentTargets`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_deployment_targets(x_amz_target: XAmzTargetBatchGetDeploymentTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetDeploymentTargetsErrorBody]`
- **Error**: `BatchGetDeploymentTargetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchGetDeploymentTargetsOrStr` | `amazon_codedeploy/models/enums/x_amz_target_batch_get_deployment_targets.py` |
| `BatchGetDeploymentTargetsErrorBody` | `amazon_codedeploy/errors/batch_get_deployment_targets_error.py` |

### client.aws_codedeploy.batch_get_deployments

- **Route**: `POST /#BatchGetDeployments`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_deployments(x_amz_target: XAmzTargetBatchGetDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetDeploymentsErrorBody]`
- **Error**: `BatchGetDeploymentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchGetDeploymentsOrStr` | `amazon_codedeploy/models/enums/x_amz_target_batch_get_deployments.py` |
| `BatchGetDeploymentsErrorBody` | `amazon_codedeploy/errors/batch_get_deployments_error.py` |

### client.aws_codedeploy.batch_get_on_premises_instances

- **Route**: `POST /#BatchGetOnPremisesInstances`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_on_premises_instances(x_amz_target: XAmzTargetBatchGetOnPremisesInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetOnPremisesInstancesErrorBody]`
- **Error**: `BatchGetOnPremisesInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchGetOnPremisesInstancesOrStr` | `amazon_codedeploy/models/enums/x_amz_target_batch_get_on_premises_instances.py` |
| `BatchGetOnPremisesInstancesErrorBody` | `amazon_codedeploy/errors/batch_get_on_premises_instances_error.py` |

### client.aws_codedeploy.continue_deployment

- **Route**: `POST /#ContinueDeployment`
- **Auth**: `sigv4`
- **Signature**: `def continue_deployment(x_amz_target: XAmzTargetContinueDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ContinueDeploymentErrorBody]`
- **Error**: `ContinueDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetContinueDeploymentOrStr` | `amazon_codedeploy/models/enums/x_amz_target_continue_deployment.py` |
| `ContinueDeploymentErrorBody` | `amazon_codedeploy/errors/continue_deployment_error.py` |

### client.aws_codedeploy.create_application2

- **Route**: `POST /#CreateApplication`
- **Auth**: `sigv4`
- **Signature**: `def create_application2(x_amz_target: XAmzTargetCreateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateApplication2ErrorBody]`
- **Error**: `CreateApplication2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateApplicationOrStr` | `amazon_codedeploy/models/enums/x_amz_target_create_application.py` |
| `CreateApplication2ErrorBody` | `amazon_codedeploy/errors/create_application2_error.py` |

### client.aws_codedeploy.create_deployment

- **Route**: `POST /#CreateDeployment`
- **Auth**: `sigv4`
- **Signature**: `def create_deployment(x_amz_target: XAmzTargetCreateDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDeploymentErrorBody]`
- **Error**: `CreateDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateDeploymentOrStr` | `amazon_codedeploy/models/enums/x_amz_target_create_deployment.py` |
| `CreateDeploymentErrorBody` | `amazon_codedeploy/errors/create_deployment_error.py` |

### client.aws_codedeploy.create_deployment_config

- **Route**: `POST /#CreateDeploymentConfig`
- **Auth**: `sigv4`
- **Signature**: `def create_deployment_config(x_amz_target: XAmzTargetCreateDeploymentConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDeploymentConfigErrorBody]`
- **Error**: `CreateDeploymentConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateDeploymentConfigOrStr` | `amazon_codedeploy/models/enums/x_amz_target_create_deployment_config.py` |
| `CreateDeploymentConfigErrorBody` | `amazon_codedeploy/errors/create_deployment_config_error.py` |

### client.aws_codedeploy.create_deployment_group

- **Route**: `POST /#CreateDeploymentGroup`
- **Auth**: `sigv4`
- **Signature**: `def create_deployment_group(x_amz_target: XAmzTargetCreateDeploymentGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDeploymentGroupErrorBody]`
- **Error**: `CreateDeploymentGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateDeploymentGroupOrStr` | `amazon_codedeploy/models/enums/x_amz_target_create_deployment_group.py` |
| `CreateDeploymentGroupErrorBody` | `amazon_codedeploy/errors/create_deployment_group_error.py` |

### client.aws_codedeploy.delete_application2

- **Route**: `POST /#DeleteApplication`
- **Auth**: `sigv4`
- **Signature**: `def delete_application2(x_amz_target: XAmzTargetDeleteApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteApplication2ErrorBody]`
- **Error**: `DeleteApplication2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteApplicationOrStr` | `amazon_codedeploy/models/enums/x_amz_target_delete_application.py` |
| `DeleteApplication2ErrorBody` | `amazon_codedeploy/errors/delete_application2_error.py` |

### client.aws_codedeploy.delete_deployment_config

- **Route**: `POST /#DeleteDeploymentConfig`
- **Auth**: `sigv4`
- **Signature**: `def delete_deployment_config(x_amz_target: XAmzTargetDeleteDeploymentConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDeploymentConfigErrorBody]`
- **Error**: `DeleteDeploymentConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDeploymentConfigOrStr` | `amazon_codedeploy/models/enums/x_amz_target_delete_deployment_config.py` |
| `DeleteDeploymentConfigErrorBody` | `amazon_codedeploy/errors/delete_deployment_config_error.py` |

### client.aws_codedeploy.delete_deployment_group

- **Route**: `POST /#DeleteDeploymentGroup`
- **Auth**: `sigv4`
- **Signature**: `def delete_deployment_group(x_amz_target: XAmzTargetDeleteDeploymentGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDeploymentGroupErrorBody]`
- **Error**: `DeleteDeploymentGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDeploymentGroupOrStr` | `amazon_codedeploy/models/enums/x_amz_target_delete_deployment_group.py` |
| `DeleteDeploymentGroupErrorBody` | `amazon_codedeploy/errors/delete_deployment_group_error.py` |

### client.aws_codedeploy.delete_git_hub_account_token

- **Route**: `POST /#DeleteGitHubAccountToken`
- **Auth**: `sigv4`
- **Signature**: `def delete_git_hub_account_token(x_amz_target: XAmzTargetDeleteGitHubAccountTokenOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteGitHubAccountTokenErrorBody]`
- **Error**: `DeleteGitHubAccountTokenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteGitHubAccountTokenOrStr` | `amazon_codedeploy/models/enums/x_amz_target_delete_git_hub_account_token.py` |
| `DeleteGitHubAccountTokenErrorBody` | `amazon_codedeploy/errors/delete_git_hub_account_token_error.py` |

### client.aws_codedeploy.delete_resources_by_external_id

- **Route**: `POST /#DeleteResourcesByExternalId`
- **Auth**: `sigv4`
- **Signature**: `def delete_resources_by_external_id(x_amz_target: XAmzTargetDeleteResourcesByExternalIdOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteResourcesByExternalIdOrStr` | `amazon_codedeploy/models/enums/x_amz_target_delete_resources_by_external_id.py` |

### client.aws_codedeploy.deregister_on_premises_instance

- **Route**: `POST /#DeregisterOnPremisesInstance`
- **Auth**: `sigv4`
- **Signature**: `def deregister_on_premises_instance(x_amz_target: XAmzTargetDeregisterOnPremisesInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeregisterOnPremisesInstanceErrorBody]`
- **Error**: `DeregisterOnPremisesInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeregisterOnPremisesInstanceOrStr` | `amazon_codedeploy/models/enums/x_amz_target_deregister_on_premises_instance.py` |
| `DeregisterOnPremisesInstanceErrorBody` | `amazon_codedeploy/errors/deregister_on_premises_instance_error.py` |

### client.aws_codedeploy.get_application2

- **Route**: `POST /#GetApplication`
- **Auth**: `sigv4`
- **Signature**: `def get_application2(x_amz_target: XAmzTargetGetApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetApplication2ErrorBody]`
- **Error**: `GetApplication2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetApplicationOrStr` | `amazon_codedeploy/models/enums/x_amz_target_get_application.py` |
| `GetApplication2ErrorBody` | `amazon_codedeploy/errors/get_application2_error.py` |

### client.aws_codedeploy.get_application_revision

- **Route**: `POST /#GetApplicationRevision`
- **Auth**: `sigv4`
- **Signature**: `def get_application_revision(x_amz_target: XAmzTargetGetApplicationRevisionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetApplicationRevisionErrorBody]`
- **Error**: `GetApplicationRevisionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetApplicationRevisionOrStr` | `amazon_codedeploy/models/enums/x_amz_target_get_application_revision.py` |
| `GetApplicationRevisionErrorBody` | `amazon_codedeploy/errors/get_application_revision_error.py` |

### client.aws_codedeploy.get_deployment

- **Route**: `POST /#GetDeployment`
- **Auth**: `sigv4`
- **Signature**: `def get_deployment(x_amz_target: XAmzTargetGetDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDeploymentErrorBody]`
- **Error**: `GetDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDeploymentOrStr` | `amazon_codedeploy/models/enums/x_amz_target_get_deployment.py` |
| `GetDeploymentErrorBody` | `amazon_codedeploy/errors/get_deployment_error.py` |

### client.aws_codedeploy.get_deployment_config

- **Route**: `POST /#GetDeploymentConfig`
- **Auth**: `sigv4`
- **Signature**: `def get_deployment_config(x_amz_target: XAmzTargetGetDeploymentConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDeploymentConfigErrorBody]`
- **Error**: `GetDeploymentConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDeploymentConfigOrStr` | `amazon_codedeploy/models/enums/x_amz_target_get_deployment_config.py` |
| `GetDeploymentConfigErrorBody` | `amazon_codedeploy/errors/get_deployment_config_error.py` |

### client.aws_codedeploy.get_deployment_group

- **Route**: `POST /#GetDeploymentGroup`
- **Auth**: `sigv4`
- **Signature**: `def get_deployment_group(x_amz_target: XAmzTargetGetDeploymentGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDeploymentGroupErrorBody]`
- **Error**: `GetDeploymentGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDeploymentGroupOrStr` | `amazon_codedeploy/models/enums/x_amz_target_get_deployment_group.py` |
| `GetDeploymentGroupErrorBody` | `amazon_codedeploy/errors/get_deployment_group_error.py` |

### client.aws_codedeploy.get_deployment_instance

- **Route**: `POST /#GetDeploymentInstance`
- **Auth**: `sigv4`
- **Signature**: `def get_deployment_instance(x_amz_target: XAmzTargetGetDeploymentInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDeploymentInstanceErrorBody]`
- **Error**: `GetDeploymentInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDeploymentInstanceOrStr` | `amazon_codedeploy/models/enums/x_amz_target_get_deployment_instance.py` |
| `GetDeploymentInstanceErrorBody` | `amazon_codedeploy/errors/get_deployment_instance_error.py` |

### client.aws_codedeploy.get_deployment_target

- **Route**: `POST /#GetDeploymentTarget`
- **Auth**: `sigv4`
- **Signature**: `def get_deployment_target(x_amz_target: XAmzTargetGetDeploymentTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDeploymentTargetErrorBody]`
- **Error**: `GetDeploymentTargetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDeploymentTargetOrStr` | `amazon_codedeploy/models/enums/x_amz_target_get_deployment_target.py` |
| `GetDeploymentTargetErrorBody` | `amazon_codedeploy/errors/get_deployment_target_error.py` |

### client.aws_codedeploy.get_on_premises_instance

- **Route**: `POST /#GetOnPremisesInstance`
- **Auth**: `sigv4`
- **Signature**: `def get_on_premises_instance(x_amz_target: XAmzTargetGetOnPremisesInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetOnPremisesInstanceErrorBody]`
- **Error**: `GetOnPremisesInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetOnPremisesInstanceOrStr` | `amazon_codedeploy/models/enums/x_amz_target_get_on_premises_instance.py` |
| `GetOnPremisesInstanceErrorBody` | `amazon_codedeploy/errors/get_on_premises_instance_error.py` |

### client.aws_codedeploy.list_application_revisions

- **Route**: `POST /#ListApplicationRevisions`
- **Auth**: `sigv4`
- **Signature**: `def list_application_revisions(x_amz_target: XAmzTargetListApplicationRevisionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListApplicationRevisionsErrorBody]`
- **Error**: `ListApplicationRevisionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListApplicationRevisionsOrStr` | `amazon_codedeploy/models/enums/x_amz_target_list_application_revisions.py` |
| `ListApplicationRevisionsErrorBody` | `amazon_codedeploy/errors/list_application_revisions_error.py` |

### client.aws_codedeploy.list_applications2

- **Route**: `POST /#ListApplications`
- **Auth**: `sigv4`
- **Signature**: `def list_applications2(x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListApplications2ErrorBody]`
- **Error**: `ListApplications2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListApplicationsOrStr` | `amazon_codedeploy/models/enums/x_amz_target_list_applications.py` |
| `ListApplications2ErrorBody` | `amazon_codedeploy/errors/list_applications2_error.py` |

### client.aws_codedeploy.list_deployment_configs

- **Route**: `POST /#ListDeploymentConfigs`
- **Auth**: `sigv4`
- **Signature**: `def list_deployment_configs(x_amz_target: XAmzTargetListDeploymentConfigsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDeploymentConfigsErrorBody]`
- **Error**: `ListDeploymentConfigsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDeploymentConfigsOrStr` | `amazon_codedeploy/models/enums/x_amz_target_list_deployment_configs.py` |
| `ListDeploymentConfigsErrorBody` | `amazon_codedeploy/errors/list_deployment_configs_error.py` |

### client.aws_codedeploy.list_deployment_groups

- **Route**: `POST /#ListDeploymentGroups`
- **Auth**: `sigv4`
- **Signature**: `def list_deployment_groups(x_amz_target: XAmzTargetListDeploymentGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDeploymentGroupsErrorBody]`
- **Error**: `ListDeploymentGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDeploymentGroupsOrStr` | `amazon_codedeploy/models/enums/x_amz_target_list_deployment_groups.py` |
| `ListDeploymentGroupsErrorBody` | `amazon_codedeploy/errors/list_deployment_groups_error.py` |

### client.aws_codedeploy.list_deployment_instances

- **Route**: `POST /#ListDeploymentInstances`
- **Auth**: `sigv4`
- **Signature**: `def list_deployment_instances(x_amz_target: XAmzTargetListDeploymentInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDeploymentInstancesErrorBody]`
- **Error**: `ListDeploymentInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDeploymentInstancesOrStr` | `amazon_codedeploy/models/enums/x_amz_target_list_deployment_instances.py` |
| `ListDeploymentInstancesErrorBody` | `amazon_codedeploy/errors/list_deployment_instances_error.py` |

### client.aws_codedeploy.list_deployment_targets

- **Route**: `POST /#ListDeploymentTargets`
- **Auth**: `sigv4`
- **Signature**: `def list_deployment_targets(x_amz_target: XAmzTargetListDeploymentTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDeploymentTargetsErrorBody]`
- **Error**: `ListDeploymentTargetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDeploymentTargetsOrStr` | `amazon_codedeploy/models/enums/x_amz_target_list_deployment_targets.py` |
| `ListDeploymentTargetsErrorBody` | `amazon_codedeploy/errors/list_deployment_targets_error.py` |

### client.aws_codedeploy.list_deployments

- **Route**: `POST /#ListDeployments`
- **Auth**: `sigv4`
- **Signature**: `def list_deployments(x_amz_target: XAmzTargetListDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDeploymentsErrorBody]`
- **Error**: `ListDeploymentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDeploymentsOrStr` | `amazon_codedeploy/models/enums/x_amz_target_list_deployments.py` |
| `ListDeploymentsErrorBody` | `amazon_codedeploy/errors/list_deployments_error.py` |

### client.aws_codedeploy.list_git_hub_account_token_names

- **Route**: `POST /#ListGitHubAccountTokenNames`
- **Auth**: `sigv4`
- **Signature**: `def list_git_hub_account_token_names(x_amz_target: XAmzTargetListGitHubAccountTokenNamesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListGitHubAccountTokenNamesErrorBody]`
- **Error**: `ListGitHubAccountTokenNamesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListGitHubAccountTokenNamesOrStr` | `amazon_codedeploy/models/enums/x_amz_target_list_git_hub_account_token_names.py` |
| `ListGitHubAccountTokenNamesErrorBody` | `amazon_codedeploy/errors/list_git_hub_account_token_names_error.py` |

### client.aws_codedeploy.list_on_premises_instances

- **Route**: `POST /#ListOnPremisesInstances`
- **Auth**: `sigv4`
- **Signature**: `def list_on_premises_instances(x_amz_target: XAmzTargetListOnPremisesInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListOnPremisesInstancesErrorBody]`
- **Error**: `ListOnPremisesInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListOnPremisesInstancesOrStr` | `amazon_codedeploy/models/enums/x_amz_target_list_on_premises_instances.py` |
| `ListOnPremisesInstancesErrorBody` | `amazon_codedeploy/errors/list_on_premises_instances_error.py` |

### client.aws_codedeploy.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_codedeploy/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_codedeploy/errors/list_tags_for_resource_error.py` |

### client.aws_codedeploy.put_lifecycle_event_hook_execution_status

- **Route**: `POST /#PutLifecycleEventHookExecutionStatus`
- **Auth**: `sigv4`
- **Signature**: `def put_lifecycle_event_hook_execution_status(x_amz_target: XAmzTargetPutLifecycleEventHookExecutionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutLifecycleEventHookExecutionStatusErrorBody]`
- **Error**: `PutLifecycleEventHookExecutionStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutLifecycleEventHookExecutionStatusOrStr` | `amazon_codedeploy/models/enums/x_amz_target_put_lifecycle_event_hook_execution_status.py` |
| `PutLifecycleEventHookExecutionStatusErrorBody` | `amazon_codedeploy/errors/put_lifecycle_event_hook_execution_status_error.py` |

### client.aws_codedeploy.register_application_revision

- **Route**: `POST /#RegisterApplicationRevision`
- **Auth**: `sigv4`
- **Signature**: `def register_application_revision(x_amz_target: XAmzTargetRegisterApplicationRevisionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterApplicationRevisionErrorBody]`
- **Error**: `RegisterApplicationRevisionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRegisterApplicationRevisionOrStr` | `amazon_codedeploy/models/enums/x_amz_target_register_application_revision.py` |
| `RegisterApplicationRevisionErrorBody` | `amazon_codedeploy/errors/register_application_revision_error.py` |

### client.aws_codedeploy.register_on_premises_instance

- **Route**: `POST /#RegisterOnPremisesInstance`
- **Auth**: `sigv4`
- **Signature**: `def register_on_premises_instance(x_amz_target: XAmzTargetRegisterOnPremisesInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterOnPremisesInstanceErrorBody]`
- **Error**: `RegisterOnPremisesInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRegisterOnPremisesInstanceOrStr` | `amazon_codedeploy/models/enums/x_amz_target_register_on_premises_instance.py` |
| `RegisterOnPremisesInstanceErrorBody` | `amazon_codedeploy/errors/register_on_premises_instance_error.py` |

### client.aws_codedeploy.remove_tags_from_on_premises_instances

- **Route**: `POST /#RemoveTagsFromOnPremisesInstances`
- **Auth**: `sigv4`
- **Signature**: `def remove_tags_from_on_premises_instances(x_amz_target: XAmzTargetRemoveTagsFromOnPremisesInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveTagsFromOnPremisesInstancesErrorBody]`
- **Error**: `RemoveTagsFromOnPremisesInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRemoveTagsFromOnPremisesInstancesOrStr` | `amazon_codedeploy/models/enums/x_amz_target_remove_tags_from_on_premises_instances.py` |
| `RemoveTagsFromOnPremisesInstancesErrorBody` | `amazon_codedeploy/errors/remove_tags_from_on_premises_instances_error.py` |

### client.aws_codedeploy.skip_wait_time_for_instance_termination

- **Route**: `POST /#SkipWaitTimeForInstanceTermination`
- **Auth**: `sigv4`
- **Signature**: `def skip_wait_time_for_instance_termination(x_amz_target: XAmzTargetSkipWaitTimeForInstanceTerminationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SkipWaitTimeForInstanceTerminationErrorBody]`
- **Error**: `SkipWaitTimeForInstanceTerminationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSkipWaitTimeForInstanceTerminationOrStr` | `amazon_codedeploy/models/enums/x_amz_target_skip_wait_time_for_instance_termination.py` |
| `SkipWaitTimeForInstanceTerminationErrorBody` | `amazon_codedeploy/errors/skip_wait_time_for_instance_termination_error.py` |

### client.aws_codedeploy.stop_deployment

- **Route**: `POST /#StopDeployment`
- **Auth**: `sigv4`
- **Signature**: `def stop_deployment(x_amz_target: XAmzTargetStopDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopDeploymentErrorBody]`
- **Error**: `StopDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopDeploymentOrStr` | `amazon_codedeploy/models/enums/x_amz_target_stop_deployment.py` |
| `StopDeploymentErrorBody` | `amazon_codedeploy/errors/stop_deployment_error.py` |

### client.aws_codedeploy.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_codedeploy/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_codedeploy/errors/tag_resource_error.py` |

### client.aws_codedeploy.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_codedeploy/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_codedeploy/errors/untag_resource_error.py` |

### client.aws_codedeploy.update_application2

- **Route**: `POST /#UpdateApplication`
- **Auth**: `sigv4`
- **Signature**: `def update_application2(x_amz_target: XAmzTargetUpdateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateApplication2ErrorBody]`
- **Error**: `UpdateApplication2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateApplicationOrStr` | `amazon_codedeploy/models/enums/x_amz_target_update_application.py` |
| `UpdateApplication2ErrorBody` | `amazon_codedeploy/errors/update_application2_error.py` |

### client.aws_codedeploy.update_deployment_group

- **Route**: `POST /#UpdateDeploymentGroup`
- **Auth**: `sigv4`
- **Signature**: `def update_deployment_group(x_amz_target: XAmzTargetUpdateDeploymentGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDeploymentGroupErrorBody]`
- **Error**: `UpdateDeploymentGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDeploymentGroupOrStr` | `amazon_codedeploy/models/enums/x_amz_target_update_deployment_group.py` |
| `UpdateDeploymentGroupErrorBody` | `amazon_codedeploy/errors/update_deployment_group_error.py` |

