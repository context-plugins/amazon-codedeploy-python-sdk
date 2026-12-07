<!-- Generated file — do not edit; regenerated with the SDK. -->

# Deployments — operations

Accessor: `client.deployments` · Source: `amazon_codedeploy/apis/deployments.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.deployments.batch_get_deployments2

- **Route**: `POST /#BatchGetDeployments`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_deployments2(x_amz_target: XAmzTargetBatchGetDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetDeployments2ErrorBody]`
- **Error**: `BatchGetDeployments2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchGetDeploymentsOrStr` | `amazon_codedeploy/models/enums/x_amz_target_batch_get_deployments.py` |
| `BatchGetDeployments2ErrorBody` | `amazon_codedeploy/errors/batch_get_deployments2_error.py` |

### client.deployments.create_deployment2

- **Route**: `POST /#CreateDeployment`
- **Auth**: `sigv4`
- **Signature**: `def create_deployment2(x_amz_target: XAmzTargetCreateDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDeployment2ErrorBody]`
- **Error**: `CreateDeployment2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateDeploymentOrStr` | `amazon_codedeploy/models/enums/x_amz_target_create_deployment.py` |
| `CreateDeployment2ErrorBody` | `amazon_codedeploy/errors/create_deployment2_error.py` |

### client.deployments.get_deployment2

- **Route**: `POST /#GetDeployment`
- **Auth**: `sigv4`
- **Signature**: `def get_deployment2(x_amz_target: XAmzTargetGetDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDeployment2ErrorBody]`
- **Error**: `GetDeployment2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDeploymentOrStr` | `amazon_codedeploy/models/enums/x_amz_target_get_deployment.py` |
| `GetDeployment2ErrorBody` | `amazon_codedeploy/errors/get_deployment2_error.py` |

### client.deployments.list_deployments2

- **Route**: `POST /#ListDeployments`
- **Auth**: `sigv4`
- **Signature**: `def list_deployments2(x_amz_target: XAmzTargetListDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDeployments2ErrorBody]`
- **Error**: `ListDeployments2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDeploymentsOrStr` | `amazon_codedeploy/models/enums/x_amz_target_list_deployments.py` |
| `ListDeployments2ErrorBody` | `amazon_codedeploy/errors/list_deployments2_error.py` |

### client.deployments.stop_deployment2

- **Route**: `POST /#StopDeployment`
- **Auth**: `sigv4`
- **Signature**: `def stop_deployment2(x_amz_target: XAmzTargetStopDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopDeployment2ErrorBody]`
- **Error**: `StopDeployment2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopDeploymentOrStr` | `amazon_codedeploy/models/enums/x_amz_target_stop_deployment.py` |
| `StopDeployment2ErrorBody` | `amazon_codedeploy/errors/stop_deployment2_error.py` |

