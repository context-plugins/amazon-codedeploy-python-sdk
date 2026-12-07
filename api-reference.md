# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonCodedeployClient](amazon_codedeploy/client.py)

## Applications

> Source: [Applications](amazon_codedeploy/apis/applications.py)

<details>
<summary><code>def batch_get_applications(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about one or more applications. The maximum number of applications that can be returned is 100.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.applications.batch_get_applications(XAmzTarget.CODE_DEPLOY_20141006_BATCH_GET_APPLICATIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetApplicationsErrorBody
```

**Async**

```python
try:
    await async_client.applications.batch_get_applications(XAmzTarget.CODE_DEPLOY_20141006_BATCH_GET_APPLICATIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetApplicationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_codedeploy/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[BatchGetApplicationsErrorBody](amazon_codedeploy/errors/batch_get_applications_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_application(x_amz_target: XAmzTargetCreateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.applications.create_application(XAmzTargetCreateApplication.CODE_DEPLOY_20141006_CREATE_APPLICATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApplicationErrorBody
```

**Async**

```python
try:
    await async_client.applications.create_application(
        XAmzTargetCreateApplication.CODE_DEPLOY_20141006_CREATE_APPLICATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateApplicationOrStr](amazon_codedeploy/models/enums/x_amz_target_create_application.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[CreateApplicationErrorBody](amazon_codedeploy/errors/create_application_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_application(x_amz_target: XAmzTargetDeleteApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.applications.delete_application(XAmzTargetDeleteApplication.CODE_DEPLOY_20141006_DELETE_APPLICATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplicationErrorBody
```

**Async**

```python
try:
    await async_client.applications.delete_application(
        XAmzTargetDeleteApplication.CODE_DEPLOY_20141006_DELETE_APPLICATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteApplicationOrStr](amazon_codedeploy/models/enums/x_amz_target_delete_application.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[DeleteApplicationErrorBody](amazon_codedeploy/errors/delete_application_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_application(x_amz_target: XAmzTargetGetApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.applications.get_application(XAmzTargetGetApplication.CODE_DEPLOY_20141006_GET_APPLICATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplicationErrorBody
```

**Async**

```python
try:
    await async_client.applications.get_application(XAmzTargetGetApplication.CODE_DEPLOY_20141006_GET_APPLICATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetApplicationOrStr](amazon_codedeploy/models/enums/x_amz_target_get_application.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[GetApplicationErrorBody](amazon_codedeploy/errors/get_application_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_applications(x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the applications registered with the user or Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.applications.list_applications(XAmzTargetListApplications.CODE_DEPLOY_20141006_LIST_APPLICATIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationsErrorBody
```

**Async**

```python
try:
    await async_client.applications.list_applications(XAmzTargetListApplications.CODE_DEPLOY_20141006_LIST_APPLICATIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListApplicationsOrStr](amazon_codedeploy/models/enums/x_amz_target_list_applications.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[ListApplicationsErrorBody](amazon_codedeploy/errors/list_applications_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_application(x_amz_target: XAmzTargetUpdateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes the name of an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.applications.update_application(XAmzTargetUpdateApplication.CODE_DEPLOY_20141006_UPDATE_APPLICATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApplicationErrorBody
```

**Async**

```python
try:
    await async_client.applications.update_application(
        XAmzTargetUpdateApplication.CODE_DEPLOY_20141006_UPDATE_APPLICATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateApplicationOrStr](amazon_codedeploy/models/enums/x_amz_target_update_application.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[UpdateApplicationErrorBody](amazon_codedeploy/errors/update_application_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AwsCodedeploy

> Source: [AwsCodedeploy](amazon_codedeploy/apis/aws_codedeploy.py)

<details>
<summary><code>def add_tags_to_on_premises_instances(x_amz_target: XAmzTargetAwsCodeDeployAwsCodedeployApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds tags to on-premises instances.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.add_tags_to_on_premises_instances(
        XAmzTargetAwsCodeDeployAwsCodedeployApi.CODE_DEPLOY_20141006_ADD_TAGS_TO_ON_PREMISES_INSTANCES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddTagsToOnPremisesInstancesErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.add_tags_to_on_premises_instances(
        XAmzTargetAwsCodeDeployAwsCodedeployApi.CODE_DEPLOY_20141006_ADD_TAGS_TO_ON_PREMISES_INSTANCES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddTagsToOnPremisesInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCodeDeployAwsCodedeployApiOrStr](amazon_codedeploy/models/enums/x_amz_target_aws_code_deploy_aws_codedeploy_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[AddTagsToOnPremisesInstancesErrorBody](amazon_codedeploy/errors/add_tags_to_on_premises_instances_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_application_revisions(x_amz_target: XAmzTargetBatchGetApplicationRevisionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about one or more application revisions. The maximum number of application revisions that can be returned is 25.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.batch_get_application_revisions(
        XAmzTargetBatchGetApplicationRevisions.CODE_DEPLOY_20141006_BATCH_GET_APPLICATION_REVISIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetApplicationRevisionsErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.batch_get_application_revisions(
        XAmzTargetBatchGetApplicationRevisions.CODE_DEPLOY_20141006_BATCH_GET_APPLICATION_REVISIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetApplicationRevisionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchGetApplicationRevisionsOrStr](amazon_codedeploy/models/enums/x_amz_target_batch_get_application_revisions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[BatchGetApplicationRevisionsErrorBody](amazon_codedeploy/errors/batch_get_application_revisions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_applications2(x_amz_target: XAmzTargetBatchGetApplicationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about one or more applications. The maximum number of applications that can be returned is 100.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.batch_get_applications2(
        XAmzTargetBatchGetApplications.CODE_DEPLOY_20141006_BATCH_GET_APPLICATIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetApplications2ErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.batch_get_applications2(
        XAmzTargetBatchGetApplications.CODE_DEPLOY_20141006_BATCH_GET_APPLICATIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetApplications2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchGetApplicationsOrStr](amazon_codedeploy/models/enums/x_amz_target_batch_get_applications.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[BatchGetApplications2ErrorBody](amazon_codedeploy/errors/batch_get_applications2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_deployment_groups(x_amz_target: XAmzTargetBatchGetDeploymentGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about one or more deployment groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.batch_get_deployment_groups(
        XAmzTargetBatchGetDeploymentGroups.CODE_DEPLOY_20141006_BATCH_GET_DEPLOYMENT_GROUPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetDeploymentGroupsErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.batch_get_deployment_groups(
        XAmzTargetBatchGetDeploymentGroups.CODE_DEPLOY_20141006_BATCH_GET_DEPLOYMENT_GROUPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetDeploymentGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchGetDeploymentGroupsOrStr](amazon_codedeploy/models/enums/x_amz_target_batch_get_deployment_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[BatchGetDeploymentGroupsErrorBody](amazon_codedeploy/errors/batch_get_deployment_groups_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_deployment_instances(x_amz_target: XAmzTargetBatchGetDeploymentInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This method works, but is deprecated. Use BatchGetDeploymentTargets instead. Returns an array of one or more instances associated with a deployment. This method works with EC2/On-premises and Lambda compute platforms. The newer BatchGetDeploymentTargets works with all compute platforms. The maximum number of instances that can be returned is 25.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.batch_get_deployment_instances(
        XAmzTargetBatchGetDeploymentInstances.CODE_DEPLOY_20141006_BATCH_GET_DEPLOYMENT_INSTANCES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetDeploymentInstancesErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.batch_get_deployment_instances(
        XAmzTargetBatchGetDeploymentInstances.CODE_DEPLOY_20141006_BATCH_GET_DEPLOYMENT_INSTANCES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetDeploymentInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchGetDeploymentInstancesOrStr](amazon_codedeploy/models/enums/x_amz_target_batch_get_deployment_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[BatchGetDeploymentInstancesErrorBody](amazon_codedeploy/errors/batch_get_deployment_instances_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_deployment_targets(x_amz_target: XAmzTargetBatchGetDeploymentTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an array of one or more targets associated with a deployment. This method works with all compute types and should be used instead of the deprecated BatchGetDeploymentInstances. The maximum number of targets that can be returned is 25. The type of targets returned depends on the deployment's compute platform or deployment method: EC2/On-premises: Information about Amazon EC2 instance targets. Lambda: Information about Lambda functions targets. Amazon ECS: Information about Amazon ECS service targets. CloudFormation: Information about targets of blue/green deployments initiated by a CloudFormation stack update.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.batch_get_deployment_targets(
        XAmzTargetBatchGetDeploymentTargets.CODE_DEPLOY_20141006_BATCH_GET_DEPLOYMENT_TARGETS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetDeploymentTargetsErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.batch_get_deployment_targets(
        XAmzTargetBatchGetDeploymentTargets.CODE_DEPLOY_20141006_BATCH_GET_DEPLOYMENT_TARGETS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetDeploymentTargetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchGetDeploymentTargetsOrStr](amazon_codedeploy/models/enums/x_amz_target_batch_get_deployment_targets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[BatchGetDeploymentTargetsErrorBody](amazon_codedeploy/errors/batch_get_deployment_targets_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_deployments(x_amz_target: XAmzTargetBatchGetDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about one or more deployments. The maximum number of deployments that can be returned is 25.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.batch_get_deployments(
        XAmzTargetBatchGetDeployments.CODE_DEPLOY_20141006_BATCH_GET_DEPLOYMENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetDeploymentsErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.batch_get_deployments(
        XAmzTargetBatchGetDeployments.CODE_DEPLOY_20141006_BATCH_GET_DEPLOYMENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetDeploymentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchGetDeploymentsOrStr](amazon_codedeploy/models/enums/x_amz_target_batch_get_deployments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[BatchGetDeploymentsErrorBody](amazon_codedeploy/errors/batch_get_deployments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_on_premises_instances(x_amz_target: XAmzTargetBatchGetOnPremisesInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about one or more on-premises instances. The maximum number of on-premises instances that can be returned is 25.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.batch_get_on_premises_instances(
        XAmzTargetBatchGetOnPremisesInstances.CODE_DEPLOY_20141006_BATCH_GET_ON_PREMISES_INSTANCES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetOnPremisesInstancesErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.batch_get_on_premises_instances(
        XAmzTargetBatchGetOnPremisesInstances.CODE_DEPLOY_20141006_BATCH_GET_ON_PREMISES_INSTANCES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetOnPremisesInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchGetOnPremisesInstancesOrStr](amazon_codedeploy/models/enums/x_amz_target_batch_get_on_premises_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[BatchGetOnPremisesInstancesErrorBody](amazon_codedeploy/errors/batch_get_on_premises_instances_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def continue_deployment(x_amz_target: XAmzTargetContinueDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

For a blue/green deployment, starts the process of rerouting traffic from instances in the original environment to instances in the replacement environment without waiting for a specified wait time to elapse. (Traffic rerouting, which is achieved by registering instances in the replacement environment with the load balancer, can start as soon as all instances have a status of Ready.)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.continue_deployment(XAmzTargetContinueDeployment.CODE_DEPLOY_20141006_CONTINUE_DEPLOYMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ContinueDeploymentErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.continue_deployment(
        XAmzTargetContinueDeployment.CODE_DEPLOY_20141006_CONTINUE_DEPLOYMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ContinueDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetContinueDeploymentOrStr](amazon_codedeploy/models/enums/x_amz_target_continue_deployment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[ContinueDeploymentErrorBody](amazon_codedeploy/errors/continue_deployment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_application2(x_amz_target: XAmzTargetCreateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.create_application2(XAmzTargetCreateApplication.CODE_DEPLOY_20141006_CREATE_APPLICATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApplication2ErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.create_application2(
        XAmzTargetCreateApplication.CODE_DEPLOY_20141006_CREATE_APPLICATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApplication2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateApplicationOrStr](amazon_codedeploy/models/enums/x_amz_target_create_application.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[CreateApplication2ErrorBody](amazon_codedeploy/errors/create_application2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_deployment(x_amz_target: XAmzTargetCreateDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deploys an application revision through the specified deployment group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.create_deployment(XAmzTargetCreateDeployment.CODE_DEPLOY_20141006_CREATE_DEPLOYMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDeploymentErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.create_deployment(
        XAmzTargetCreateDeployment.CODE_DEPLOY_20141006_CREATE_DEPLOYMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateDeploymentOrStr](amazon_codedeploy/models/enums/x_amz_target_create_deployment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[CreateDeploymentErrorBody](amazon_codedeploy/errors/create_deployment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_deployment_config(x_amz_target: XAmzTargetCreateDeploymentConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a deployment configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.create_deployment_config(
        XAmzTargetCreateDeploymentConfig.CODE_DEPLOY_20141006_CREATE_DEPLOYMENT_CONFIG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDeploymentConfigErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.create_deployment_config(
        XAmzTargetCreateDeploymentConfig.CODE_DEPLOY_20141006_CREATE_DEPLOYMENT_CONFIG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDeploymentConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateDeploymentConfigOrStr](amazon_codedeploy/models/enums/x_amz_target_create_deployment_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[CreateDeploymentConfigErrorBody](amazon_codedeploy/errors/create_deployment_config_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_deployment_group(x_amz_target: XAmzTargetCreateDeploymentGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a deployment group to which application revisions are deployed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.create_deployment_group(
        XAmzTargetCreateDeploymentGroup.CODE_DEPLOY_20141006_CREATE_DEPLOYMENT_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDeploymentGroupErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.create_deployment_group(
        XAmzTargetCreateDeploymentGroup.CODE_DEPLOY_20141006_CREATE_DEPLOYMENT_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDeploymentGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateDeploymentGroupOrStr](amazon_codedeploy/models/enums/x_amz_target_create_deployment_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[CreateDeploymentGroupErrorBody](amazon_codedeploy/errors/create_deployment_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_application2(x_amz_target: XAmzTargetDeleteApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.delete_application2(XAmzTargetDeleteApplication.CODE_DEPLOY_20141006_DELETE_APPLICATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplication2ErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.delete_application2(
        XAmzTargetDeleteApplication.CODE_DEPLOY_20141006_DELETE_APPLICATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplication2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteApplicationOrStr](amazon_codedeploy/models/enums/x_amz_target_delete_application.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[DeleteApplication2ErrorBody](amazon_codedeploy/errors/delete_application2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_deployment_config(x_amz_target: XAmzTargetDeleteDeploymentConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a deployment configuration. A deployment configuration cannot be deleted if it is currently in use. Predefined configurations cannot be deleted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.delete_deployment_config(
        XAmzTargetDeleteDeploymentConfig.CODE_DEPLOY_20141006_DELETE_DEPLOYMENT_CONFIG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDeploymentConfigErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.delete_deployment_config(
        XAmzTargetDeleteDeploymentConfig.CODE_DEPLOY_20141006_DELETE_DEPLOYMENT_CONFIG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDeploymentConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDeploymentConfigOrStr](amazon_codedeploy/models/enums/x_amz_target_delete_deployment_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[DeleteDeploymentConfigErrorBody](amazon_codedeploy/errors/delete_deployment_config_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_deployment_group(x_amz_target: XAmzTargetDeleteDeploymentGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a deployment group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.delete_deployment_group(
        XAmzTargetDeleteDeploymentGroup.CODE_DEPLOY_20141006_DELETE_DEPLOYMENT_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDeploymentGroupErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.delete_deployment_group(
        XAmzTargetDeleteDeploymentGroup.CODE_DEPLOY_20141006_DELETE_DEPLOYMENT_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDeploymentGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDeploymentGroupOrStr](amazon_codedeploy/models/enums/x_amz_target_delete_deployment_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[DeleteDeploymentGroupErrorBody](amazon_codedeploy/errors/delete_deployment_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_git_hub_account_token(x_amz_target: XAmzTargetDeleteGitHubAccountTokenOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a GitHub account connection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.delete_git_hub_account_token(
        XAmzTargetDeleteGitHubAccountToken.CODE_DEPLOY_20141006_DELETE_GIT_HUB_ACCOUNT_TOKEN
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteGitHubAccountTokenErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.delete_git_hub_account_token(
        XAmzTargetDeleteGitHubAccountToken.CODE_DEPLOY_20141006_DELETE_GIT_HUB_ACCOUNT_TOKEN
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteGitHubAccountTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteGitHubAccountTokenOrStr](amazon_codedeploy/models/enums/x_amz_target_delete_git_hub_account_token.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[DeleteGitHubAccountTokenErrorBody](amazon_codedeploy/errors/delete_git_hub_account_token_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_resources_by_external_id(x_amz_target: XAmzTargetDeleteResourcesByExternalIdOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes resources linked to an external ID. This action only applies if you have configured blue/green deployments through CloudFormation. It is not necessary to call this action directly. CloudFormation calls it on your behalf when it needs to delete stack resources. This action is offered publicly in case you need to delete resources to comply with General Data Protection Regulation (GDPR) requirements.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.delete_resources_by_external_id(
        XAmzTargetDeleteResourcesByExternalId.CODE_DEPLOY_20141006_DELETE_RESOURCES_BY_EXTERNAL_ID
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.aws_codedeploy.delete_resources_by_external_id(
        XAmzTargetDeleteResourcesByExternalId.CODE_DEPLOY_20141006_DELETE_RESOURCES_BY_EXTERNAL_ID
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteResourcesByExternalIdOrStr](amazon_codedeploy/models/enums/x_amz_target_delete_resources_by_external_id.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[RawError](amazon_codedeploy/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deregister_on_premises_instance(x_amz_target: XAmzTargetDeregisterOnPremisesInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deregisters an on-premises instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.deregister_on_premises_instance(
        XAmzTargetDeregisterOnPremisesInstance.CODE_DEPLOY_20141006_DEREGISTER_ON_PREMISES_INSTANCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeregisterOnPremisesInstanceErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.deregister_on_premises_instance(
        XAmzTargetDeregisterOnPremisesInstance.CODE_DEPLOY_20141006_DEREGISTER_ON_PREMISES_INSTANCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeregisterOnPremisesInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeregisterOnPremisesInstanceOrStr](amazon_codedeploy/models/enums/x_amz_target_deregister_on_premises_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[DeregisterOnPremisesInstanceErrorBody](amazon_codedeploy/errors/deregister_on_premises_instance_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_application2(x_amz_target: XAmzTargetGetApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.get_application2(XAmzTargetGetApplication.CODE_DEPLOY_20141006_GET_APPLICATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplication2ErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.get_application2(XAmzTargetGetApplication.CODE_DEPLOY_20141006_GET_APPLICATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplication2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetApplicationOrStr](amazon_codedeploy/models/enums/x_amz_target_get_application.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[GetApplication2ErrorBody](amazon_codedeploy/errors/get_application2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_application_revision(x_amz_target: XAmzTargetGetApplicationRevisionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about an application revision.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.get_application_revision(
        XAmzTargetGetApplicationRevision.CODE_DEPLOY_20141006_GET_APPLICATION_REVISION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplicationRevisionErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.get_application_revision(
        XAmzTargetGetApplicationRevision.CODE_DEPLOY_20141006_GET_APPLICATION_REVISION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplicationRevisionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetApplicationRevisionOrStr](amazon_codedeploy/models/enums/x_amz_target_get_application_revision.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[GetApplicationRevisionErrorBody](amazon_codedeploy/errors/get_application_revision_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_deployment(x_amz_target: XAmzTargetGetDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a deployment. The content property of the appSpecContent object in the returned revision is always null. Use GetApplicationRevision and the sha256 property of the returned appSpecContent object to get the content of the deployment’s AppSpec file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.get_deployment(XAmzTargetGetDeployment.CODE_DEPLOY_20141006_GET_DEPLOYMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeploymentErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.get_deployment(XAmzTargetGetDeployment.CODE_DEPLOY_20141006_GET_DEPLOYMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDeploymentOrStr](amazon_codedeploy/models/enums/x_amz_target_get_deployment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[GetDeploymentErrorBody](amazon_codedeploy/errors/get_deployment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_deployment_config(x_amz_target: XAmzTargetGetDeploymentConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a deployment configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.get_deployment_config(
        XAmzTargetGetDeploymentConfig.CODE_DEPLOY_20141006_GET_DEPLOYMENT_CONFIG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeploymentConfigErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.get_deployment_config(
        XAmzTargetGetDeploymentConfig.CODE_DEPLOY_20141006_GET_DEPLOYMENT_CONFIG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeploymentConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDeploymentConfigOrStr](amazon_codedeploy/models/enums/x_amz_target_get_deployment_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[GetDeploymentConfigErrorBody](amazon_codedeploy/errors/get_deployment_config_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_deployment_group(x_amz_target: XAmzTargetGetDeploymentGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a deployment group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.get_deployment_group(XAmzTargetGetDeploymentGroup.CODE_DEPLOY_20141006_GET_DEPLOYMENT_GROUP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeploymentGroupErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.get_deployment_group(
        XAmzTargetGetDeploymentGroup.CODE_DEPLOY_20141006_GET_DEPLOYMENT_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeploymentGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDeploymentGroupOrStr](amazon_codedeploy/models/enums/x_amz_target_get_deployment_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[GetDeploymentGroupErrorBody](amazon_codedeploy/errors/get_deployment_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_deployment_instance(x_amz_target: XAmzTargetGetDeploymentInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about an instance as part of a deployment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.get_deployment_instance(
        XAmzTargetGetDeploymentInstance.CODE_DEPLOY_20141006_GET_DEPLOYMENT_INSTANCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeploymentInstanceErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.get_deployment_instance(
        XAmzTargetGetDeploymentInstance.CODE_DEPLOY_20141006_GET_DEPLOYMENT_INSTANCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeploymentInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDeploymentInstanceOrStr](amazon_codedeploy/models/enums/x_amz_target_get_deployment_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[GetDeploymentInstanceErrorBody](amazon_codedeploy/errors/get_deployment_instance_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_deployment_target(x_amz_target: XAmzTargetGetDeploymentTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a deployment target.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.get_deployment_target(
        XAmzTargetGetDeploymentTarget.CODE_DEPLOY_20141006_GET_DEPLOYMENT_TARGET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeploymentTargetErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.get_deployment_target(
        XAmzTargetGetDeploymentTarget.CODE_DEPLOY_20141006_GET_DEPLOYMENT_TARGET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeploymentTargetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDeploymentTargetOrStr](amazon_codedeploy/models/enums/x_amz_target_get_deployment_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[GetDeploymentTargetErrorBody](amazon_codedeploy/errors/get_deployment_target_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_on_premises_instance(x_amz_target: XAmzTargetGetOnPremisesInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about an on-premises instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.get_on_premises_instance(
        XAmzTargetGetOnPremisesInstance.CODE_DEPLOY_20141006_GET_ON_PREMISES_INSTANCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOnPremisesInstanceErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.get_on_premises_instance(
        XAmzTargetGetOnPremisesInstance.CODE_DEPLOY_20141006_GET_ON_PREMISES_INSTANCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOnPremisesInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetOnPremisesInstanceOrStr](amazon_codedeploy/models/enums/x_amz_target_get_on_premises_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[GetOnPremisesInstanceErrorBody](amazon_codedeploy/errors/get_on_premises_instance_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_application_revisions(x_amz_target: XAmzTargetListApplicationRevisionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists information about revisions for an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.list_application_revisions(
        XAmzTargetListApplicationRevisions.CODE_DEPLOY_20141006_LIST_APPLICATION_REVISIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationRevisionsErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.list_application_revisions(
        XAmzTargetListApplicationRevisions.CODE_DEPLOY_20141006_LIST_APPLICATION_REVISIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationRevisionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListApplicationRevisionsOrStr](amazon_codedeploy/models/enums/x_amz_target_list_application_revisions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[ListApplicationRevisionsErrorBody](amazon_codedeploy/errors/list_application_revisions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_applications2(x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the applications registered with the user or Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.list_applications2(XAmzTargetListApplications.CODE_DEPLOY_20141006_LIST_APPLICATIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplications2ErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.list_applications2(
        XAmzTargetListApplications.CODE_DEPLOY_20141006_LIST_APPLICATIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplications2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListApplicationsOrStr](amazon_codedeploy/models/enums/x_amz_target_list_applications.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[ListApplications2ErrorBody](amazon_codedeploy/errors/list_applications2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_deployment_configs(x_amz_target: XAmzTargetListDeploymentConfigsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the deployment configurations with the user or Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.list_deployment_configs(
        XAmzTargetListDeploymentConfigs.CODE_DEPLOY_20141006_LIST_DEPLOYMENT_CONFIGS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDeploymentConfigsErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.list_deployment_configs(
        XAmzTargetListDeploymentConfigs.CODE_DEPLOY_20141006_LIST_DEPLOYMENT_CONFIGS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDeploymentConfigsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDeploymentConfigsOrStr](amazon_codedeploy/models/enums/x_amz_target_list_deployment_configs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[ListDeploymentConfigsErrorBody](amazon_codedeploy/errors/list_deployment_configs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_deployment_groups(x_amz_target: XAmzTargetListDeploymentGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the deployment groups for an application registered with the Amazon Web Services user or Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.list_deployment_groups(
        XAmzTargetListDeploymentGroups.CODE_DEPLOY_20141006_LIST_DEPLOYMENT_GROUPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDeploymentGroupsErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.list_deployment_groups(
        XAmzTargetListDeploymentGroups.CODE_DEPLOY_20141006_LIST_DEPLOYMENT_GROUPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDeploymentGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDeploymentGroupsOrStr](amazon_codedeploy/models/enums/x_amz_target_list_deployment_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[ListDeploymentGroupsErrorBody](amazon_codedeploy/errors/list_deployment_groups_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_deployment_instances(x_amz_target: XAmzTargetListDeploymentInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The newer BatchGetDeploymentTargets should be used instead because it works with all compute types. ListDeploymentInstances throws an exception if it is used with a compute platform other than EC2/On-premises or Lambda. Lists the instance for a deployment associated with the user or Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.list_deployment_instances(
        XAmzTargetListDeploymentInstances.CODE_DEPLOY_20141006_LIST_DEPLOYMENT_INSTANCES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDeploymentInstancesErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.list_deployment_instances(
        XAmzTargetListDeploymentInstances.CODE_DEPLOY_20141006_LIST_DEPLOYMENT_INSTANCES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDeploymentInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDeploymentInstancesOrStr](amazon_codedeploy/models/enums/x_amz_target_list_deployment_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[ListDeploymentInstancesErrorBody](amazon_codedeploy/errors/list_deployment_instances_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_deployment_targets(x_amz_target: XAmzTargetListDeploymentTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an array of target IDs that are associated a deployment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.list_deployment_targets(
        XAmzTargetListDeploymentTargets.CODE_DEPLOY_20141006_LIST_DEPLOYMENT_TARGETS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDeploymentTargetsErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.list_deployment_targets(
        XAmzTargetListDeploymentTargets.CODE_DEPLOY_20141006_LIST_DEPLOYMENT_TARGETS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDeploymentTargetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDeploymentTargetsOrStr](amazon_codedeploy/models/enums/x_amz_target_list_deployment_targets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[ListDeploymentTargetsErrorBody](amazon_codedeploy/errors/list_deployment_targets_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_deployments(x_amz_target: XAmzTargetListDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the deployments in a deployment group for an application registered with the user or Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.list_deployments(XAmzTargetListDeployments.CODE_DEPLOY_20141006_LIST_DEPLOYMENTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDeploymentsErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.list_deployments(XAmzTargetListDeployments.CODE_DEPLOY_20141006_LIST_DEPLOYMENTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDeploymentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDeploymentsOrStr](amazon_codedeploy/models/enums/x_amz_target_list_deployments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[ListDeploymentsErrorBody](amazon_codedeploy/errors/list_deployments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_git_hub_account_token_names(x_amz_target: XAmzTargetListGitHubAccountTokenNamesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the names of stored connections to GitHub accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.list_git_hub_account_token_names(
        XAmzTargetListGitHubAccountTokenNames.CODE_DEPLOY_20141006_LIST_GIT_HUB_ACCOUNT_TOKEN_NAMES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListGitHubAccountTokenNamesErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.list_git_hub_account_token_names(
        XAmzTargetListGitHubAccountTokenNames.CODE_DEPLOY_20141006_LIST_GIT_HUB_ACCOUNT_TOKEN_NAMES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListGitHubAccountTokenNamesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListGitHubAccountTokenNamesOrStr](amazon_codedeploy/models/enums/x_amz_target_list_git_hub_account_token_names.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[ListGitHubAccountTokenNamesErrorBody](amazon_codedeploy/errors/list_git_hub_account_token_names_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_on_premises_instances(x_amz_target: XAmzTargetListOnPremisesInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of names for one or more on-premises instances. Unless otherwise specified, both registered and deregistered on-premises instance names are listed. To list only registered or deregistered on-premises instance names, use the registration status parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.list_on_premises_instances(
        XAmzTargetListOnPremisesInstances.CODE_DEPLOY_20141006_LIST_ON_PREMISES_INSTANCES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListOnPremisesInstancesErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.list_on_premises_instances(
        XAmzTargetListOnPremisesInstances.CODE_DEPLOY_20141006_LIST_ON_PREMISES_INSTANCES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListOnPremisesInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListOnPremisesInstancesOrStr](amazon_codedeploy/models/enums/x_amz_target_list_on_premises_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[ListOnPremisesInstancesErrorBody](amazon_codedeploy/errors/list_on_premises_instances_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of tags for the resource identified by a specified Amazon Resource Name (ARN). Tags are used to organize and categorize your CodeDeploy resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.list_tags_for_resource(
        XAmzTargetListTagsForResource.CODE_DEPLOY_20141006_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.list_tags_for_resource(
        XAmzTargetListTagsForResource.CODE_DEPLOY_20141006_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_codedeploy/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_codedeploy/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_lifecycle_event_hook_execution_status(x_amz_target: XAmzTargetPutLifecycleEventHookExecutionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the result of a Lambda validation function. The function validates lifecycle hooks during a deployment that uses the Lambda or Amazon ECS compute platform. For Lambda deployments, the available lifecycle hooks are BeforeAllowTraffic and AfterAllowTraffic. For Amazon ECS deployments, the available lifecycle hooks are BeforeInstall, AfterInstall, AfterAllowTestTraffic, BeforeAllowTraffic, and AfterAllowTraffic. Lambda validation functions return Succeeded or Failed. For more information, see AppSpec 'hooks' Section for an Lambda Deployment and AppSpec 'hooks' Section for an Amazon ECS Deployment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.put_lifecycle_event_hook_execution_status(
        XAmzTargetPutLifecycleEventHookExecutionStatus.CODE_DEPLOY_20141006_PUT_LIFECYCLE_EVENT_HOOK_EXECUTION_STATUS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutLifecycleEventHookExecutionStatusErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.put_lifecycle_event_hook_execution_status(
        XAmzTargetPutLifecycleEventHookExecutionStatus.CODE_DEPLOY_20141006_PUT_LIFECYCLE_EVENT_HOOK_EXECUTION_STATUS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutLifecycleEventHookExecutionStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutLifecycleEventHookExecutionStatusOrStr](amazon_codedeploy/models/enums/x_amz_target_put_lifecycle_event_hook_execution_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[PutLifecycleEventHookExecutionStatusErrorBody](amazon_codedeploy/errors/put_lifecycle_event_hook_execution_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_application_revision(x_amz_target: XAmzTargetRegisterApplicationRevisionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers with CodeDeploy a revision for the specified application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.register_application_revision(
        XAmzTargetRegisterApplicationRevision.CODE_DEPLOY_20141006_REGISTER_APPLICATION_REVISION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterApplicationRevisionErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.register_application_revision(
        XAmzTargetRegisterApplicationRevision.CODE_DEPLOY_20141006_REGISTER_APPLICATION_REVISION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterApplicationRevisionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRegisterApplicationRevisionOrStr](amazon_codedeploy/models/enums/x_amz_target_register_application_revision.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[RegisterApplicationRevisionErrorBody](amazon_codedeploy/errors/register_application_revision_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_on_premises_instance(x_amz_target: XAmzTargetRegisterOnPremisesInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers an on-premises instance. Only one IAM ARN (an IAM session ARN or IAM user ARN) is supported in the request. You cannot use both.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.register_on_premises_instance(
        XAmzTargetRegisterOnPremisesInstance.CODE_DEPLOY_20141006_REGISTER_ON_PREMISES_INSTANCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterOnPremisesInstanceErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.register_on_premises_instance(
        XAmzTargetRegisterOnPremisesInstance.CODE_DEPLOY_20141006_REGISTER_ON_PREMISES_INSTANCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterOnPremisesInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRegisterOnPremisesInstanceOrStr](amazon_codedeploy/models/enums/x_amz_target_register_on_premises_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[RegisterOnPremisesInstanceErrorBody](amazon_codedeploy/errors/register_on_premises_instance_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_tags_from_on_premises_instances(x_amz_target: XAmzTargetRemoveTagsFromOnPremisesInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from one or more on-premises instances.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.remove_tags_from_on_premises_instances(
        XAmzTargetRemoveTagsFromOnPremisesInstances.CODE_DEPLOY_20141006_REMOVE_TAGS_FROM_ON_PREMISES_INSTANCES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveTagsFromOnPremisesInstancesErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.remove_tags_from_on_premises_instances(
        XAmzTargetRemoveTagsFromOnPremisesInstances.CODE_DEPLOY_20141006_REMOVE_TAGS_FROM_ON_PREMISES_INSTANCES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveTagsFromOnPremisesInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRemoveTagsFromOnPremisesInstancesOrStr](amazon_codedeploy/models/enums/x_amz_target_remove_tags_from_on_premises_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[RemoveTagsFromOnPremisesInstancesErrorBody](amazon_codedeploy/errors/remove_tags_from_on_premises_instances_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def skip_wait_time_for_instance_termination(x_amz_target: XAmzTargetSkipWaitTimeForInstanceTerminationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

In a blue/green deployment, overrides any specified wait time and starts terminating instances immediately after the traffic routing is complete.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.skip_wait_time_for_instance_termination(
        XAmzTargetSkipWaitTimeForInstanceTermination.CODE_DEPLOY_20141006_SKIP_WAIT_TIME_FOR_INSTANCE_TERMINATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SkipWaitTimeForInstanceTerminationErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.skip_wait_time_for_instance_termination(
        XAmzTargetSkipWaitTimeForInstanceTermination.CODE_DEPLOY_20141006_SKIP_WAIT_TIME_FOR_INSTANCE_TERMINATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SkipWaitTimeForInstanceTerminationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSkipWaitTimeForInstanceTerminationOrStr](amazon_codedeploy/models/enums/x_amz_target_skip_wait_time_for_instance_termination.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[SkipWaitTimeForInstanceTerminationErrorBody](amazon_codedeploy/errors/skip_wait_time_for_instance_termination_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_deployment(x_amz_target: XAmzTargetStopDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attempts to stop an ongoing deployment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.stop_deployment(XAmzTargetStopDeployment.CODE_DEPLOY_20141006_STOP_DEPLOYMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopDeploymentErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.stop_deployment(XAmzTargetStopDeployment.CODE_DEPLOY_20141006_STOP_DEPLOYMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopDeploymentOrStr](amazon_codedeploy/models/enums/x_amz_target_stop_deployment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[StopDeploymentErrorBody](amazon_codedeploy/errors/stop_deployment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates the list of tags in the input Tags parameter with the resource identified by the ResourceArn input parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.tag_resource(XAmzTargetTagResource.CODE_DEPLOY_20141006_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.tag_resource(XAmzTargetTagResource.CODE_DEPLOY_20141006_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_codedeploy/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_codedeploy/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates a resource from a list of tags. The resource is identified by the ResourceArn input parameter. The tags are identified by the list of keys in the TagKeys input parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.untag_resource(XAmzTargetUntagResource.CODE_DEPLOY_20141006_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.untag_resource(XAmzTargetUntagResource.CODE_DEPLOY_20141006_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_codedeploy/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_codedeploy/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_application2(x_amz_target: XAmzTargetUpdateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes the name of an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.update_application2(XAmzTargetUpdateApplication.CODE_DEPLOY_20141006_UPDATE_APPLICATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApplication2ErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.update_application2(
        XAmzTargetUpdateApplication.CODE_DEPLOY_20141006_UPDATE_APPLICATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApplication2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateApplicationOrStr](amazon_codedeploy/models/enums/x_amz_target_update_application.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[UpdateApplication2ErrorBody](amazon_codedeploy/errors/update_application2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_deployment_group(x_amz_target: XAmzTargetUpdateDeploymentGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes information about a deployment group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codedeploy.update_deployment_group(
        XAmzTargetUpdateDeploymentGroup.CODE_DEPLOY_20141006_UPDATE_DEPLOYMENT_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDeploymentGroupErrorBody
```

**Async**

```python
try:
    await async_client.aws_codedeploy.update_deployment_group(
        XAmzTargetUpdateDeploymentGroup.CODE_DEPLOY_20141006_UPDATE_DEPLOYMENT_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDeploymentGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDeploymentGroupOrStr](amazon_codedeploy/models/enums/x_amz_target_update_deployment_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[UpdateDeploymentGroupErrorBody](amazon_codedeploy/errors/update_deployment_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Deployments

> Source: [Deployments](amazon_codedeploy/apis/deployments.py)

<details>
<summary><code>def batch_get_deployments2(x_amz_target: XAmzTargetBatchGetDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about one or more deployments. The maximum number of deployments that can be returned is 25.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.deployments.batch_get_deployments2(XAmzTargetBatchGetDeployments.CODE_DEPLOY_20141006_BATCH_GET_DEPLOYMENTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetDeployments2ErrorBody
```

**Async**

```python
try:
    await async_client.deployments.batch_get_deployments2(
        XAmzTargetBatchGetDeployments.CODE_DEPLOY_20141006_BATCH_GET_DEPLOYMENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetDeployments2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchGetDeploymentsOrStr](amazon_codedeploy/models/enums/x_amz_target_batch_get_deployments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[BatchGetDeployments2ErrorBody](amazon_codedeploy/errors/batch_get_deployments2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_deployment2(x_amz_target: XAmzTargetCreateDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deploys an application revision through the specified deployment group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.deployments.create_deployment2(XAmzTargetCreateDeployment.CODE_DEPLOY_20141006_CREATE_DEPLOYMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDeployment2ErrorBody
```

**Async**

```python
try:
    await async_client.deployments.create_deployment2(XAmzTargetCreateDeployment.CODE_DEPLOY_20141006_CREATE_DEPLOYMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDeployment2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateDeploymentOrStr](amazon_codedeploy/models/enums/x_amz_target_create_deployment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[CreateDeployment2ErrorBody](amazon_codedeploy/errors/create_deployment2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_deployment2(x_amz_target: XAmzTargetGetDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a deployment. The content property of the appSpecContent object in the returned revision is always null. Use GetApplicationRevision and the sha256 property of the returned appSpecContent object to get the content of the deployment’s AppSpec file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.deployments.get_deployment2(XAmzTargetGetDeployment.CODE_DEPLOY_20141006_GET_DEPLOYMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeployment2ErrorBody
```

**Async**

```python
try:
    await async_client.deployments.get_deployment2(XAmzTargetGetDeployment.CODE_DEPLOY_20141006_GET_DEPLOYMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeployment2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDeploymentOrStr](amazon_codedeploy/models/enums/x_amz_target_get_deployment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[GetDeployment2ErrorBody](amazon_codedeploy/errors/get_deployment2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_deployments2(x_amz_target: XAmzTargetListDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the deployments in a deployment group for an application registered with the user or Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.deployments.list_deployments2(XAmzTargetListDeployments.CODE_DEPLOY_20141006_LIST_DEPLOYMENTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDeployments2ErrorBody
```

**Async**

```python
try:
    await async_client.deployments.list_deployments2(XAmzTargetListDeployments.CODE_DEPLOY_20141006_LIST_DEPLOYMENTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDeployments2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDeploymentsOrStr](amazon_codedeploy/models/enums/x_amz_target_list_deployments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[ListDeployments2ErrorBody](amazon_codedeploy/errors/list_deployments2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_deployment2(x_amz_target: XAmzTargetStopDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attempts to stop an ongoing deployment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.deployments.stop_deployment2(XAmzTargetStopDeployment.CODE_DEPLOY_20141006_STOP_DEPLOYMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopDeployment2ErrorBody
```

**Async**

```python
try:
    await async_client.deployments.stop_deployment2(XAmzTargetStopDeployment.CODE_DEPLOY_20141006_STOP_DEPLOYMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopDeployment2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopDeploymentOrStr](amazon_codedeploy/models/enums/x_amz_target_stop_deployment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codedeploy/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codedeploy/core/exceptions.py)&#91;[StopDeployment2ErrorBody](amazon_codedeploy/errors/stop_deployment2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codedeploy/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codedeploy/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

