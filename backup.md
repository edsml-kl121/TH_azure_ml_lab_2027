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