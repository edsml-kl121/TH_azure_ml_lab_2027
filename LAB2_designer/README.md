# LAB 2: Designer

## Part 1: Create Designer Pipeline

### Step 1: Initialize Pipeline

1. Navigate to the `designer` section under `authoring`
2. Click on **Create a new pipeline using classic prebuilt components**

![alt text](images/image.png)

### Step 2: Add Data

1. Go to the **Data** section
2. You should see the data uploaded in LAB1

![alt text](images/image-1.png)

**Note:** If you don't see the data, click `+` to add new data.

### Step 3: Configure Data Transformation

1. Choose `Select_columns in Dataset` from the `Data transformation` component
2. Select the following columns:

![alt text](images/image-2.png)

   - Pclass
   - Sex
   - SibSp
   - Parch
   - Fare
   - Embarked
   - Survived

![alt text](images/image-3.png)

### Step 4: Split Data

1. Add the `Split Data` component
2. Set `fraction of rows in first output dataset` to **0.9**

![alt text](images/image-5.png)

### Step 5: Add Machine Learning Components

1. From `Machine Learning Algorithms`, drag in `Multiclass Logistic Regression` model
2. From `Model Training`, drag in the `Train Model` component

![alt text](images/image-6.png)

3. From `Model Scoring & Evaluation`, drag in:
   - `Score Model`
   - `Evaluate Model`

![alt text](images/image-7.png)

### Step 6: Configure and Submit

1. Connect the components as shown above
2. Select `Survived` as the label column
3. Click **Configure and Submit**
4. Set experiment name: `designer-azureml`

![alt text](images/image-8.png)

5. Select the same `compute cluster` created in the previous lab

![alt text](images/image-9.png)

### Step 7: Monitor Pipeline Execution

1. The pipeline should now be running

![alt text](images/image-10.png)

2. After approximately 30 minutes, the pipeline should complete

![alt text](images/image-11.png)

### Step 8: Preview Results

1. When previewing components, ensure you turn on `use workspace managed identity...`

![alt text](images/image-12.png)

2. Right-click and select `preview data` for each component to see the data flow

![alt text](images/image-13.png)

3. Preview the evaluation results

![alt text](images/image-14.png)

## Part 2: Batch Inference Pipeline

### Step 1: Create Batch Inference Pipeline

1. Create a batch inference pipeline

![alt text](images/image-20.png)

2. Configure and submit the pipeline

![alt text](images/image-21.png)

3. View the scored results

![alt text](images/image-22.png)

## Part 3: Real-time Inference Pipeline

### Step 1: Create Real-time Inference Pipeline

1. Create a real-time inference pipeline

![alt text](images/image-15.png)

2. Create a real-time `designer pipeline`
3. Name the experiment: `real-time-designer-pipeline`

![alt text](images/image-16.png)

### Step 2: Complete Pipeline Setup

1. Follow through to create the pipeline

![alt text](images/image-17.png)

### Step 3: Verify Model Scoring

The model scoring should complete successfully:

![alt text](images/image-18.png)
![alt text](images/image-19.png)
