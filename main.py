from src.config import get_api_key
from src.exceptions import APIKeyError

def main() -> None:
	try:
		api_key = get_api_key()
		print("DeepSeek API Key 已成功读取！")
		print("Hello, Personal AI Workstation!")
	except APIKeyError as error:
		print(f"配置错误：{error}")
	finally:
		print("配置检查结束.")


if __name__ == "__main__":
	main()
