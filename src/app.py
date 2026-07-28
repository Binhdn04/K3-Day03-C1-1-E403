"""
🚀 CORE AGENT APP (Dành cho Role 4: Core Agent Developer)
File chính ghép nối tất cả các thành phần: Tools + Prompts + Test Cases + Multi-Provider.
"""

import json
import os
import re
import sys
from dotenv import load_dotenv

# Đảm bảo import các module cùng thư mục src/ hoạt động mượt mà
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Đảm bảo in ra Tiếng Việt và Emojis không bị lỗi trên Windows Console
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

# Import các thành phần từ file của Role 2, Role 3 & Multi-Provider Adapter
from tools import AVAILABLE_TOOLS
from prompts import CHATBOT_BASELINE_PROMPT, REACT_SYSTEM_PROMPT, MAX_ITERATIONS
from providers import get_llm_provider

load_dotenv()

def load_test_cases():
    """Đọc bộ test cases từ config/test_cases.json của Role 1"""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    config_path = os.path.join(base_dir, "config", "test_cases.json")
    
    # Fallback kiểm tra nếu file ở thư mục hiện tại
    if not os.path.exists(config_path):
        config_path = "test_cases.json"
        
    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)


def run_baseline_chatbot(user_query: str, provider):
    """
    Dựng Chatbot gốc (Baseline) không có công cụ.
    """
    print(f"\n💬 [CHATBOT BASELINE] Câu hỏi: {user_query}")
    print(f"⚙️ System Prompt: {CHATBOT_BASELINE_PROMPT.strip()}")
    
    # Gọi LLM Provider thực hiện sinh câu trả lời
    response = provider.generate(user_query, system_prompt=CHATBOT_BASELINE_PROMPT)
    print(f"🤖 Chatbot trả lời:\n{response}")


def execute_tool_call(action_str: str) -> str:
    """
    Hàm bổ trợ: Trích xuất tên tool và các tham số từ cú pháp Action (VD: search_courses("Python")),
    sau đó thực thi hàm tương ứng trong AVAILABLE_TOOLS.
    """
    # Regex tách tên hàm và tham số bên trong ngoặc
    match = re.match(r"^(\w+)\((.*)\)$", action_str.strip())
    if not match:
        return f"Lỗi cú pháp Action: '{action_str}'. Định dạng chuẩn phải là: tool_name(param1, param2)"
    
    func_name, raw_args = match.group(1), match.group(2).strip()
    
    if func_name not in AVAILABLE_TOOLS:
        return f"Lỗi: Không tìm thấy công cụ '{func_name}' trong hệ thống."
    
    # Tách và làm sạch các tham số truyền vào
    args = []
    if raw_args:
        # Tách các tham số phân cách bởi dấu phẩy và xóa bỏ dấu ngoặc đơn/kép thừa
        args = [arg.strip().strip("'\"") for arg in raw_args.split(",")]
    
    try:
        tool_func = AVAILABLE_TOOLS[func_name]
        return tool_func(*args)
    except Exception as e:
        return f"Lỗi khi thực thi công cụ '{func_name}': {str(e)}"


def run_react_agent(user_query: str, provider):
    """
    Dựng vòng lặp ReAct Agent (Thought -> Action -> Observation) có Guardrails.
    """
    print(f"\n🤖 [REACT AGENT] Câu hỏi: {user_query}")
    
    # Khởi tạo prompt ban đầu
    current_prompt = f"{REACT_SYSTEM_PROMPT}\nQuestion: {user_query}\n"
    step = 0
    
    while step < MAX_ITERATIONS:
        step += 1
        print(f"\n--- 🔄 Vòng lặp ReAct (Step {step}/{MAX_ITERATIONS}) ---")
        
        # Sinh chuỗi phản hồi từ LLM
        response = provider.generate(current_prompt)
        print(response)
        
        # 1. Nếu LLM đã đưa ra Final Answer -> Hoàn thành và dừng vòng lặp
        if "Final Answer:" in response:
            break
            
        # 2. Nếu LLM yêu cầu gọi Action -> Trích xuất Action và thực thi Tool
        if "Action:" in response:
            action_lines = [line for line in response.split("\n") if line.startswith("Action:")]
            if action_lines:
                action_call = action_lines[0].replace("Action:", "").strip()
                
                # Thực thi tool
                observation = execute_tool_call(action_call)
                print(f"👁️ Observation: {observation}")
                
                # Cập nhật context lịch sử để bước tiếp theo LLM có thông tin từ Observation
                current_prompt += f"{response}\nObservation: {observation}\n"
            else:
                current_prompt += f"{response}\nObservation: Cú pháp Action không đúng. Vui lòng sử dụng 'Action: tool_name(args)'\n"
        else:
            # Nhắc nhở nếu LLM sinh câu trả lời không đúng định dạng ReAct
            current_prompt += f"{response}\nObservation: Hãy tiếp tục theo đúng định dạng 'Thought:' và 'Action:' hoặc 'Final Answer:'\n"

    # Guardrail: Dừng vòng lặp nếu vượt quá số bước tối đa
    if step >= MAX_ITERATIONS:
        print(f"\n🛡️ GUARDRAIL TRIGGERED: Đã đạt giới hạn tối đa {MAX_ITERATIONS} bước. Ngắt lặp an toàn!")


if __name__ == "__main__":
    print("==================================================")
    print("🏫 ĐẠI HỌC VINUNI - BÀI LAB 3: CHATBOT VS REACT AGENT")
    print("==================================================")
    
    # Khởi tạo Multi-Provider LLM Adapter (Đọc từ biến môi trường LLM_PROVIDER)
    provider = get_llm_provider()
    model_name = getattr(provider, "model_name", "Offline Mock Mode")
    print(f"🔌 LLM Provider đang hoạt động: {provider.__class__.__name__} (Model: {model_name})")
    
    tests = load_test_cases()
    print(f"✅ Đã tải thành công {len(tests)} Test Cases từ config/test_cases.json\n")
    
    # Chạy thử câu test số 4 trong test_cases.json (index = 3)
    sample_query = tests[3]["question"]
    
    print("--- DEMO 1: CHẠY TRÊN CHATBOT BASELINE ---")
    run_baseline_chatbot(sample_query, provider)
    
    print("\n--- DEMO 2: CHẠY TRÊN REACT AGENT ---")
    run_react_agent(sample_query, provider)