import os
from dotenv import load_dotenv
from src.exceptions import APIKeyError

load_dotenv()

def get_api_key() -> str:
	api_key = os.getenv("DEEPSEEK_API_KEY")

	if not api_key:
		raise APIKeyError(
			"DEEPSEEK_API_KEY 没有配置，请检查 .env 文件"
		)

	return api_key
