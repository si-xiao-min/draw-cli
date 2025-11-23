import os
# Install SDK:  pip install 'volcengine-python-sdk[ark]' .
from volcenginesdkarkruntime import Ark 

client = Ark(
    # The base URL for model invocation .
    base_url="https://ark.cn-beijing.volces.com/api/v3", 
    # Get API Key：https://console.volcengine.com/ark/region:ark+cn-beijing/apikey
    api_key="138bd8a4-82e2-498c-bcb3-4afda81960fc", 
)
 
imagesResponse = client.images.generate( 
    # Replace with Model ID .
    model="doubao-seedream-4-0-250828", 
    prompt="生成狗狗趴在草地上的近景画面",
    image="https://ark-project.tos-cn-beijing.volces.com/doc_image/seedream4_imageToimage.png",
    # 这里可以调整这个参数。
    size="2K",
    response_format="url",
    watermark=False
) 
 
print(imagesResponse.data[0].url)