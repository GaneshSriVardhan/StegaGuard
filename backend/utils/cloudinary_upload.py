import cloudinary
import cloudinary.uploader

cloudinary.config(
    cloud_name="dytjjhjiy",
    api_key="252863472987511",
    api_secret="4CilbMUf1trnJvI3GOeP-W78Zs4"
)

def upload_image(path):

 result=cloudinary.uploader.upload(
    path,
    resource_type="raw",
    use_filename=True,
    unique_filename=False
)

 return result["secure_url"]