# 📊 BÁO CÁO GIÁM SÁT & ĐÁNH GIÁ (OBSERVABILITY TRACE LOGS)
*Dành cho Role 5: Observability & Reviewer*

---

## 🎯 1. BẢNG CHẤM ĐIỂM AGENTIC FIT (SCORING MATRIX)

| Tiêu chí | Điểm (1-5) | Lý do đánh giá |
| :--- | :---: | :--- |
| 🧠 **Multi-step Reasoning** | `4/5` | Cần suy luận: xem học phần đã học → kiểm tra tiên quyết (prerequisite) chưa đạt → đối chiếu chương trình đào tạo/CTĐT còn thiếu tín chỉ gì → xếp lịch không trùng → đề xuất môn phù hợp. Nhiều bước phụ thuộc lẫn nhau, không chỉ là hỏi đáp một lần. |
| 🛠️ **Tool Interaction** | `5/5` | Cần tra dữ liệu thực: hệ thống quản lý học vụ (bảng điểm, số tín chỉ), catalog môn học (lịch, sĩ số còn trống), CTĐT của ngành, và có thể cả hệ thống đăng ký học phần để thực thi hành động (đăng ký/hủy môn). Không thể trả lời chỉ từ tri thức tĩnh của model. |
| 🔀 **Dynamic Decision** | `4/5` | Kết quả bước trước quyết định nhánh xử lý tiếp theo — ví dụ: nếu môn A hết chỗ → agent phải tự tìm môn thay thế hoặc lớp khác cùng môn; nếu thiếu tiên quyết → phải loại môn đó và tìm phương án khác trong CTĐT. |
| ⏳ **Long Horizon** | `3/5` | Quy trình tư vấn đăng ký thường gồm 3-5 bước xử lý (tra CTĐT → tra tiên quyết → tra lịch trống → đề xuất → xác nhận) |
| **TỔNG ĐIỂM FIT** | **16/20** | **KẾT LUẬN: BÀI TOÁN RẤT NÊN DÙNG REACT AGENT!** |

---

## 🔍 2. SO SÁNH PHẢN HỒI (TEST CASE #3)

**Câu hỏi**: *"Cho tôi biết thông tin chi tiết về môn học Trí Tuệ Nhân Tạo (mã AI101) và môn này có yêu cầu môn tiên quyết nào không?"*

### 🤖 Chatbot Baseline:
* **Phản hồi**: *"Môn học Trí Tuệ Nhân Tạo (AI101) thường là một môn học rất thú vị và quan trọng trong chương trình đào tạo ngành Công nghệ Thông tin hoặc Khoa học Dữ liệu. Môn học này thường tập trung vào việc cung cấp kiến thức cơ bản về các khái niệm và thuật toán trong trí tuệ nhân tạo, bao gồm học máy, học sâu, xử lý ngôn ngữ tự nhiên, và các ứng dụng phổ biến của trí tuệ nhân tạo. Về yêu cầu tiên quyết, thường thì môn này có thể yêu cầu sinh viên đã hoàn thành các môn học cơ bản như Toán rời rạc, Lập trình cơ bản, hoặc Cơ sở dữ liệu. Tuy nhiên, yêu cầu cụ thể có thể khác nhau giữa các trường, vì vậy tôi khuyên bạn nên kiểm tra thông tin chi tiết hoặc liên hệ với Phòng Đào Tạo của trường để xác minh thông tin chính xác nhé!"*
* **Nhận xét**: An toàn nhưng không giải quyết được nhu cầu thực tế của người dùng.

**Câu hỏi**: *"Sinh viên năm nhất ngành Công nghệ Thông tin thường sẽ học những môn cơ sở nào?"*

* **Phản hồi**: *"Sinh viên năm nhất ngành Công nghệ Thông tin thường sẽ học những môn cơ sở như sau:

1. **Nhập Môn Công Nghệ Thông Tin**: Giới thiệu về các khái niệm cơ bản, lịch sử phát triển và ứng dụng của CNTT.

2. **Toán rời**: Cung cấp kiến thức về các cấu trúc toán học, giúp phát triển tư duy giải quyết vấn đề.

3. **Lập trình C hoặc Python**: Học về lập trình cơ bản, cú pháp ngôn ngữ và các khái niệm lập trình.

4. **Cấu trúc dữ liệu và giải thuật**: Giới thiệu về các kiểu dữ liệu và thuật toán cơ bản, từ đó nâng cao kỹ năng lập trình.

5. **Hệ điều hành**: Kiến thức về các hệ điều hành phổ biến, nguyên lý hoạt động và quản lý tài nguyên hệ thống.

6. **Cơ sở dữ liệu**: Giới thiệu về các hệ quản trị cơ sở dữ liệu, mô hình dữ liệu và SQL.

Ngoài ra, sinh viên có thể tham gia các môn học tự chọn hoặc môn học giải trí để mở rộng kiến thức và kỹ năng mềm. Bạn có thể kiểm tra thêm thông tin chi tiết về chương trình học của trường mình để có cái nhìn tổng quan hơn!
"*
* **Nhận xét**: Trả lời chung chung, chưa tập trung vào nhu cầu thật của người dùng.

**Câu hỏi**: *"Tra cứu lịch học của mã môn KHONGTONTAI999 vào học kỳ mùa đông năm 2099"*

* **Phản hồi**: *"Xin lỗi, nhưng tôi không thể tra cứu lịch học cụ thể của mã môn đó. Tuy nhiên, bạn có thể liên hệ với Phòng Đào Tạo của trường để biết thông tin chi tiết về lịch học của môn KHONGTONTAI999 trong học kỳ mùa đông năm 2099. Họ sẽ cung cấp cho bạn những thông tin chính xác và đầy đủ nhất.
"*
* **Nhận xét**: Chat bot không bị ảo giác, tự bịa thông tin không có thật.


### 🧠 ReAct Agent:
* **Thought 1**: Cần tra cứu thời tiết Hà Nội.
* **Action 1**: `get_weather['Hà Nội']`
* **Observation 1**: `Thời tiết Hà Nội: 28°C, Nắng nhẹ, Độ ẩm 65%.`
* **Thought 2**: Đã có thông tin 28°C nắng nhẹ, đưa ra lời khuyên trang phục.
* **Final Answer**: *"Thời tiết Hà Nội hôm nay 28°C, nắng nhẹ. Bạn nên mặc quần áo thoáng mát!"*
* **Nhận xét**: Hoàn thành xuất sắc nhiệm vụ nhờ sự kết hợp giữa suy luận và công cụ.
