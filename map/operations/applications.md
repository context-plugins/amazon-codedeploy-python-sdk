<!-- Generated file — do not edit; regenerated with the SDK. -->

# Applications — operations

Accessor: `client.applications` · Source: `amazon_codedeploy/apis/applications.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.applications.batch_get_applications

- **Route**: `POST /#BatchGetApplications`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_applications(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetApplicationsErrorBody]`
- **Error**: `BatchGetApplicationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_codedeploy/models/enums/x_amz_target.py` |
| `BatchGetApplicationsErrorBody` | `amazon_codedeploy/errors/batch_get_applications_error.py` |

### client.applications.create_application

- **Route**: `POST /#CreateApplication`
- **Auth**: `sigv4`
- **Signature**: `def create_application(x_amz_target: XAmzTargetCreateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateApplicationErrorBody]`
- **Error**: `CreateApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateApplicationOrStr` | `amazon_codedeploy/models/enums/x_amz_target_create_application.py` |
| `CreateApplicationErrorBody` | `amazon_codedeploy/errors/create_application_error.py` |

### client.applications.delete_application

- **Route**: `POST /#DeleteApplication`
- **Auth**: `sigv4`
- **Signature**: `def delete_application(x_amz_target: XAmzTargetDeleteApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteApplicationErrorBody]`
- **Error**: `DeleteApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteApplicationOrStr` | `amazon_codedeploy/models/enums/x_amz_target_delete_application.py` |
| `DeleteApplicationErrorBody` | `amazon_codedeploy/errors/delete_application_error.py` |

### client.applications.get_application

- **Route**: `POST /#GetApplication`
- **Auth**: `sigv4`
- **Signature**: `def get_application(x_amz_target: XAmzTargetGetApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetApplicationErrorBody]`
- **Error**: `GetApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetApplicationOrStr` | `amazon_codedeploy/models/enums/x_amz_target_get_application.py` |
| `GetApplicationErrorBody` | `amazon_codedeploy/errors/get_application_error.py` |

### client.applications.list_applications

- **Route**: `POST /#ListApplications`
- **Auth**: `sigv4`
- **Signature**: `def list_applications(x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListApplicationsErrorBody]`
- **Error**: `ListApplicationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListApplicationsOrStr` | `amazon_codedeploy/models/enums/x_amz_target_list_applications.py` |
| `ListApplicationsErrorBody` | `amazon_codedeploy/errors/list_applications_error.py` |

### client.applications.update_application

- **Route**: `POST /#UpdateApplication`
- **Auth**: `sigv4`
- **Signature**: `def update_application(x_amz_target: XAmzTargetUpdateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateApplicationErrorBody]`
- **Error**: `UpdateApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateApplicationOrStr` | `amazon_codedeploy/models/enums/x_amz_target_update_application.py` |
| `UpdateApplicationErrorBody` | `amazon_codedeploy/errors/update_application_error.py` |

