from src.config import DEEPSEEK_API_KEY

def main():
	print("Hello, Personal AI Workstation!")
	if DEEPSEEK_API_KEY:
		print("DeepSeek API Key 已成功读取！")
	else:
		print("DeepSeek API Key 尚未配置。")

if __name__ == "__main__":
	main()
