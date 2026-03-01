### LAB 0 Setup Azure ML
Please Create a resource group called

`rg-azureml-<yourname>-<date>`
![alt text](images/image.png)
![alt text](images/image1.png)
select `EAST US`

Locate inside the resource group. Create the Azure ML resource. "Search Azure Machine Learning"
![alt text](images/image-1.png)



Then
Create a Azure Machine Learning resource
`azure-ml-east-us`

![alt text](images/image-2.png)

Skip all (Make sure enable public access from all network)

Then, review and create.

Here are the list of resources you should see being created:

![alt text](images/image-3.png)

Please locate to AzureML and click "Launch Studio"

![alt text](images/image-4.png)

You will be directed to this Azure ML page.

![alt text](images/image-5.png)

**Compute setup**

Please go to `Compute` -> `Compute Clusters` and create a compute cluster.

Please create a compute cluster with
CPU, Dedicated, Standard_DS3_v2 (4 Cores, 14 GB RAM, 28 GB Storage).
![alt text](images/image-6.png)

Create a cluster name: 
- `Cluster name: `azuremlworkshopcluster
- `Min Node`: 0
- `Max Node`: 1
![alt text](images/image-7.png)

Here, the node is successfully provisioned:

![alt text](images/image-8.png)

Please click inside the created compute cluster and assign yourself the `managed identity role`

![alt text](images/image-9.png)

Then create a `system-assigned` managed identity

![alt text](images/image-10.png)

& Locate to blob storage to assign 

1. user: yourself, service principal: azure-ml-<yourname> and select the `azuremlworkshopcluster`
2. azure ML managed identity
sufficient permission of `storage data blob contributor` to your user account & to `azureml` instance. and assign as below

![alt text](images/image-11.png)
![alt text](images/image-12.png)
![alt text](images/image-13.png)

### Storage authentication type:

please locate to `connections` and change the `authentication type` to `entra`
![alt text](images/image-6-copy.png)

![alt text](images/image-7-copy.png)

![alt text](images/image-8-copy.png)

## Done


### Graveyard
**Note** if you encounter `You don't have permissions to perform upload action on this datastore "workspaceblobstore" because its connection is set to use Account key, while key access is disabled in the storage account. You need to migrate your hub/workspace to use identity... `
![alt text](images/<Screenshot 2569-03-01 at 21.25.14.png>)

please locate to `connections` and change the `authentication type` to `entra`
![alt text](images/image-6.png)

![alt text](images/image-7.png)

![alt text](images/image-8.png)

Next, locate back to the portal to give yourself enough privillege of `storage data blob contributor`. First locate the Storage account -> IAM -> add roles

![alt text](images/image-11.png)

![alt text](images/image-12.png)
Add yourself
![alt text](images/image-13.png)

You should successfully be able to upload your dataset.
![alt text](images/image-14.png)

Review the dataset you uploaded and keep clicking next.
![alt text](images/image-15.png)