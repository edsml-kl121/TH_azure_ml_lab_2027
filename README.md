# Azure Machine Learning Lab Setup

## LAB 0: Setup Azure ML

### Step 1: Create Resource Group

Create a resource group with the following naming convention:

`rg-azureml-<yourname>-<date>`

![alt text](images/image.png)
![alt text](images/image1.png)

Select `EAST US` as the region.

### Step 2: Create Azure Machine Learning Resource

1. Navigate inside the resource group
2. Search for "Azure Machine Learning" and select it

![alt text](images/image-1.png)

3. Create a new Azure Machine Learning resource with the name:

   `azure-ml-east-us`

![alt text](images/image-2.png)

4. Skip all optional settings (ensure "Enable public access from all networks" is selected)
5. Review and create

The following resources will be created:

![alt text](images/image-3.png)

### Step 3: Launch Azure ML Studio

1. Navigate to the Azure ML resource
2. Click "Launch Studio"

![alt text](images/image-4.png)

You will be directed to the Azure ML Studio page:

![alt text](images/image-5.png)

### Step 4: Compute Setup

#### Create Compute Cluster

1. Navigate to `Compute` → `Compute Clusters`
2. Create a new compute cluster with the following specifications:
   - **Type:** CPU, Dedicated
   - **Size:** Standard_DS3_v2 (4 Cores, 14 GB RAM, 28 GB Storage)

![alt text](images/image-6.png)

3. Configure the cluster:
   - **Cluster name:** `azuremlworkshopcluster`
   - **Min Node:** 0
   - **Max Node:** 1

![alt text](images/image-7.png)

The node will be successfully provisioned:

![alt text](images/image-8.png)

#### Follow this part if you are denied access to storage account keys:


#### Configure Managed Identity

1. Click inside the created compute cluster
2. Assign yourself the `managed identity role`

![alt text](images/image-9.png)

3. Create a `system-assigned` managed identity

![alt text](images/image-10.png)

#### Configure Storage Permissions

Navigate to blob storage and assign the following permissions as `Storage Blob Data Contributor`:

1. **User:** Yourself
2. **Service Principal:** `azure-ml-<yourname>` and select the `azuremlworkshopcluster`
3. **Azure ML managed identity**

![alt text](images/image-11.png)
![alt text](images/image-12.png)
![alt text](images/image-13.png)

### Step 5: Configure Storage Authentication

1. Navigate to `Connections`
2. Change the `authentication type` to `Entra ID`

![alt text](images/image-6-copy.png)

![alt text](images/image-7-copy.png)

![alt text](images/image-8-copy.png)

---

## Setup Complete

You are now ready to proceed with the Azure ML labs!
