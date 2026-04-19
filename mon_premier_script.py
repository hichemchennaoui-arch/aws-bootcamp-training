import boto3
from botocore.exceptions import NoCredentialsError

def list_my_buckets():
    s3 = boto3.client('s3')

    try:
        response = s3.list_buckets()
        print("Connection ok")

        buckets = response.get('Buckets',[])

        if not buckets:
            print("No bucket found in this accnt")
        else:
            for bucket in buckets:
                print(f"Found bucket:{bucket['Name']}")

    except NoCredentialsError:
        print("Error: AWS key not found")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    list_my_buckets()