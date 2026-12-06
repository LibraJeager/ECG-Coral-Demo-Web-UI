# ECG CORAL Demo Web UI

Bản **chỉ có giao diện** để phát triển UI/UX mà không cần Backend private.
Tất cả tín hiệu, đỉnh R, nhãn và lịch sử train đều là dữ liệu tổng hợp minh họa.
Không đọc nội dung ECG tải lên, không phát hiện R, không train/inference thật,
không gọi API, không lưu file bệnh nhân hay checkpoint. Các tệp được upload chỉ
được dùng tên để hiển thị và được giữ trong bộ nhớ của phiên Streamlit.

## Chạy trên máy

Cài Python 3.12 rồi:

```powershell
git clone https://github.com/mduy2k5/ECG-Coral-Demo-Web-UI.git
cd ECG-Coral-Demo-Web-UI
python -m venv .venv
./.venv/Scripts/python.exe -m pip install -r requirements.txt
./.venv/Scripts/python.exe -m streamlit run app.py
```

Windows có thể bấm `Run-Demo.cmd` hoặc chạy `./start.ps1`; script dùng port 8503
và tự tạo `.venv` khi có Python/uv. Không cần Torch, CUDA, WFDB, SciPy, checkpoint
hoặc quyền truy cập bất kỳ repo private nào.

## Xem các bước

1. Bấm **Nạp dữ liệu**, có thể bỏ trống tệp: hiện ngay ECG minh họa và đỉnh R.
   Nếu chọn `.hea` / `.dat`, app chỉ hiển thị tên; tệp rỗng vẫn dùng được.
2. **Train và dự đoán** mở hộp cấu hình.
3. **Bắt đầu train** chuyển ngay sang nhịp tô màu, không chờ huấn luyện.
4. **Xem chi tiết** mở bảng nhịp, lịch sử minh họa và tải JSON/CSV mẫu.
5. Mở **Chuyển nhanh màn hình để sửa UI** để chọn riêng trạng thái nạp,
   đã có dữ liệu, đang train, kết quả hoặc lỗi. Trạng thái đang train đứng yên;
   bấm **Xem kết quả ngay** hoặc **Dừng train** để chuyển bước, không có polling.

Kéo trực tiếp trên biểu đồ hoặc thanh trượt để xem ECG. Reload trang tạo phiên mới.
Không có chế độ train thật hay credential trong repo này.

## Sửa ở đâu

| File | Phần giao diện |
| --- | --- |
| `app.py` | Bố cục trang, chọn tệp và chuyển màn hình |
| `training_ui.py` | Biểu đồ, hộp cấu hình, hộp chi tiết |
| `prediction_chart.py` | Cách vẽ ECG, tô màu và nhãn nhịp |
| `ui.css` | Màu, khoảng cách, kích thước, hiệu ứng |
| `demo_flow.py` | Giá trị mặc định của các ô cấu hình |
| `preview_data.py` | Dữ liệu giả cho mọi màn hình |

Đây là repo riêng để dựng giao diện. Sửa repo này **không tự thay đổi web train
thật** `ECG-Coral-Demo`. Sau khi chốt UI cần chuyển các thay đổi giao diện tương
ứng sang repo public chính, kiểm tra tích hợp core rồi cập nhật commit được ghim.
Không chuyển `preview_data.py` hoặc các thao tác mô phỏng sang web train thật.

## Đưa lên Streamlit Community Cloud

Chọn repo này, branch `main`, entrypoint `app.py`, Python 3.12.
Không cần Secrets hoặc kết nối repo private. Host chỉ dùng dependencies trong
`requirements.txt`; có thể dùng để chia sẻ bản UI cho người sửa giao diện.
