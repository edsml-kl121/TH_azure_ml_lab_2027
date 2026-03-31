# LAB 1: AutoML

## Part 1: Create AutoML Experiment

### Step 1: Create Automated Job

1. Navigate to the **Automated ML** section
2. Click on **Automated Job**

![alt text](images/image.png)

3. Name the experiment: `automltitanic`

![alt text](images/image-1.png)

### Step 2: Create Dataset

1. Select `classification` as the task type
2. Click on **Create dataset**
3. Name your dataset: `titantic_dataset_cleaned`

![alt text](images/image-2.png)
![alt text](images/name_dataset.png)

4. Choose `From local files`
5. Proceed with the `workspaceblobstore` that has been automatically created

![alt text](images/image-4.png)
![alt text](images/image-5.png)

6. Review the dataset you uploaded and continue clicking **Next**

![alt text](images/cleaned_data.png)

7. Continue with your `titantic_dataset_cleaned`

![alt text](images/updated_cleaned.png)

8. please go to limits and choose `max_trials` to be 3.
![alt text](image.png)

### Step 3: Configure Compute and Submit

1. Navigate to `compute` section
2. Select the compute type as `compute cluster`
3. Select the compute cluster we created earlier
4. Submit the training job

![alt text](images/image-18.png)

### Step 4: Monitor Training

Wait approximately 5-10 minutes for your model to be trained.

![alt text](images/image-19.png)

**Note:** You do not need to wait for all models to be trained. Navigate to the `Models + child jobs` section and select one of the top performing pipelines.

![alt text](images/2-image.png)

## Part 2: Real-time Deployment

### Step 1: Deploy the Model

1. Deploy the model via `online-deployment` (also known as `real-time deployments`)

![alt text](images/2-image-1.png)

2. Configure deployment settings:
   - **Instance count:** 1 is sufficient
   - **Virtual machine:** Select the default `Standard_DS3_v2`
3. Click **Deploy**

![alt text](images/2-image-2.png)

### Step 2: Verify Model Registration

Check that the model appears as version 1 on the Models page.

![alt text](images/2-image-3.png)

### Step 3: Monitor Endpoint Deployment

1. Navigate to **Endpoints** → Select the deployed model

![alt text](images/2-image-4.png)

2. Wait for the model to successfully provision

![alt text](images/2-image-5.png)

3. Once provisioned, additional tabs will appear → Go to **Consume**

![alt text](images/2-image-6.png)

### Step 4: Test the Model

1. Populate the `.env` file by following the structure from `env-template`
2. Run the following commands:

```bash
pip install -r requirements.txt
cd LAB1_AUTOML
python inference.py
```

### Step 5: Clean Up

**Important:** Delete the online endpoint to avoid extra charges.

![alt text](images/2-image-7.png)

## Part 3: Batch Deployment

### Step 1: Create Batch Endpoint

1. Navigate to **Endpoints** → **Batch Deployment** → **Add a model deployment**

![alt text](images/2-image-8.png)

2. Click **Next** and select the model we registered previously

![alt text](images/2-image-9.png)

![alt text](images/2-image-10.png)

### Step 2: Upload Input Data

1. Go to **Data** → **Create**
2. Configure the dataset:
   - **Name:** `input_data`
   - **Source:** `local files`
   - **Datastore:** `workspaceblobstore`

![alt text](images/2-image-16.png)

![alt text](images/2-image-15.png)

### Step 3: Create and Run Batch Job

1. Navigate to **Jobs** and create a new job

![alt text](images/2-image-11.png)

2. Select:
   - **Datastore:** `Dataset`
   - **Dataset:** `input_data`
3. Click **Create**

![alt text](images/2-image-17.png)

4. The new job should now be running

![alt text](images/2-image-13.png)

### Step 4: View Results

1. View the job details

![alt text](images/2-image-18.png)

2. View the log and copy the result ID

![alt text](images/2-image-19.png)

3. Locate and download your prediction results

![alt text](images/2-image-20.png)