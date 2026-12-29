import boto3
from ec2_utils import ec2Utils

ec2_utils = ec2Utils()

ec2 = boto3.client(
    "ec2",
    endpoint_url="http://localhost:5000",
    aws_access_key_id="test",
    aws_secret_access_key="test1",
    region_name="us-east-1"
)

# 1. Create EC2 instance
# print("Creating EC2 instance...")

# response = ec2.run_instances(
#     ImageId="YOUR_REAL_AMI_ID",
#     InstanceType="t2.micro",
#     MinCount=1,
#     MaxCount=1
# )

# if "Instances" in response:
#     instance_id = response["Instances"][0]["InstanceId"]
#     print(f"Instance created: {instance_id}")
# else:
#     print("Instance was not created")
#     print(response)
#     exit()

# 2. Get instance information
response = ec2.describe_instances(InstanceIds=[instance_id])

instance = response["Reservations"][0]["Instances"][0]
instance_type = instance["InstanceType"]

print("Instance Type:", instance_type)

# 3. Stop instance before changing its type
ec2.stop_instances(InstanceIds=[instance_id])
ec2.get_waiter("instance_stopped").wait(InstanceIds=[instance_id])

# 4. Change instance type
ec2.modify_instance_attribute(
    InstanceId=instance_id,
    InstanceType={"Value": "t2.medium"}
)

# 5. Start instance again
ec2.start_instances(InstanceIds=[instance_id])
ec2.get_waiter("instance_running").wait(InstanceIds=[instance_id])

# 6. Check new instance type
ec2_utils.get_instance_type(instance_id, ec2)

response = ec2.describe_instances(InstanceIds=[instance_id])
instance = response["Reservations"][0]["Instances"][0]

instance_type = instance["InstanceType"]

print("New Instance Type:", instance_type)
response = ec2.describe_instances()

for reservation in response["Reservations"]:
    for instance in reservation["Instances"]:
        print(
            "ID:", instance["InstanceId"],
            "Type:", instance["InstanceType"],
            "State:", instance["State"]["Name"]
        )