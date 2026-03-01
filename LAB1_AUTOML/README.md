## LAB 1 AutoML

Please locate to the Automated ML section and click on Automated Job.
![alt text](images/image.png)

Call the experiment `automltitanic`

![alt text](images/image-1.png)

Here we will select `classification` as task type. Then, please click on create dataset. & call your dataset `titantic_dataset`.

![alt text](images/image-2.png)
![alt text](images/image-3.png)

Please choose `From local files` here & Proceed with the `workspaceblobstore` that has been automatically created.

![alt text](images/image-4.png)
![alt text](images/image-5.png)

Review the dataset you uploaded and keep clicking next.
![alt text](images/image-15.png)

Continue with your titantic_dataset:

![alt text](images/image-17.png).

Next navigate to `compute` and select the compute type as `compute cluster` & select our created compute

Finally, submit the training job:

![alt text](images/image-18.png)


Wait around 5-10 minutes for your model to be trained.
![alt text](images/image-19.png)