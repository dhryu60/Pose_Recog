import os
from google import genai
from google.genai import types

# 🚨 사용자님의 API 키가 여기에 설정됩니다. (보안을 위해 실제 키는 노출에 주의)
API_KEY = "AIzaSyC5P_ANvMliVYaJc44niMep8UMrgU_3foc" 
os.environ['GEMINI_API_KEY'] = API_KEY

try:
    client = genai.Client(api_key=API_KEY)
except Exception as e:
    print(f"클라이언트 초기화 오류: API 키를 확인해 주세요. {e}")
    exit()

# ⚠️ 1. 분석할 이미지 파일 경로 지정 (2단계에서 저장한 파일 이름과 일치해야 합니다)
IMAGE_PATH = 'gettyimages_working.jpg' 

# 파일 존재 확인
if not os.path.exists(IMAGE_PATH):
    print(f"\n🚨 오류: 이미지 파일 '{IMAGE_PATH}'을(를) 찾을 수 없습니다.")
    print("파일 이름을 확인하거나, 파일을 프로젝트 폴더에 저장해 주세요.")
    exit()

# --- 2. 10가지 포즈 정의 및 질문 설정 (생략 없이 코드를 붙여넣습니다) ---
pose_definitions = """
당신은 포즈 전문가입니다. 다음 10가지 포즈 정의를 참고하여, 
제공된 이미지에 가장 잘 맞는 포즈 이름과 그 이유를 설명해 주세요.

[10가지 정의된 포즈 리스트]
1.  차렷 자세 (Attention): 양팔을 몸 옆에 붙이고 곧게 서 있는 자세.
2.  브이 포즈 (V-Sign): 손가락으로 'V' 모양을 만들며 얼굴 옆에 대는 자세.
3.  만세 포즈 (Hands-Up): 두 팔을 머리 위로 높이 올리는 자세.
4.  팔짱 포즈 (Arms-Crossed): 양팔을 가슴 앞에서 교차하는 자세.
5.  허리 숙임 포즈 (Bending): 상체를 앞으로 숙여 인사하는 자세.
6.  앉아 포즈 (Sitting): 의자나 바닥에 앉아있는 자세.
7.  점프 포즈 (Jumping): 두 발이 땅에서 떨어져 공중에 떠 있는 자세.
8.  하트 포즈 (Heart-Shape): 양손으로 하트 모양을 만들거나 머리 위에 하트를 그리는 자세.
9.  턱 괴기 포즈 (Chin-Rest): 손바닥이나 주먹으로 턱을 괴는 자세.
10. 달리기 포즈 (Running): 한쪽 다리를 들고 뛰는 동작을 취하는 자세.
"""
question = "제공된 이미지 속 인물은 위 리스트 중 어떤 포즈를 취하고 있습니까? 포즈의 이름과 번호, 그리고 그 포즈가 맞다고 판단한 근거(객관적 관찰 결과)를 상세히 설명하세요."
# --------------------------------------------------------------------------------

print(f"이미지({IMAGE_PATH})를 Gemini에 업로드 중...")
uploaded_file = client.files.upload(file=IMAGE_PATH) 

try:
    # 3. VLM 실행 및 결과 출력
    contents = [uploaded_file, pose_definitions, question]
    model_name = 'gemini-2.5-flash' 

    print(f"모델({model_name})로 분석 요청 중...")
    response = client.models.generate_content(
        model=model_name,
        contents=contents
    )

    print("\n" + "="*50)
    print("--- Gemini VLM 분석 결과 ---")
    print(response.text)
    print("="*50 + "\n")

except Exception as e:
    print(f"\n🚨 API 요청 중 오류가 발생했습니다: {e}")

finally:
    # 4. 사용 후 파일 삭제 (API 리소스 관리)
    client.files.delete(name=uploaded_file.name)
    print(f"업로드된 파일 삭제 완료: {uploaded_file.name}")