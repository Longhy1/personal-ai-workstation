import os
from dotenv import load_dotenv

load_dotenv()

DeepSeek_API_KEY = os.getenv("DeepSeek_API_KEY")

if not DeepSeek_API_KEY:
	print("警告：DeepSeek_API_Key没有配置。")
