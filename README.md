# ECG CORAL Demo Web UI

Bản **demo giao diện độc lập** của ECG Studio, dùng để sửa UI/UX và xem toàn bộ luồng thao tác mà không cần chạy mô hình.

- **Xem trực tiếp:** [ecg-coral-web-ui.streamlit.app](https://ecg-coral-web-ui.streamlit.app/)
- **Mã nguồn:** [mduy2k5/ECG-Coral-Demo-Web-UI](https://github.com/mduy2k5/ECG-Coral-Demo-Web-UI)
- **Điểm khởi chạy:** `app.py`

Bạn có thể clone repo, chạy trên máy, sửa giao diện rồi commit/push lại. Không cần quyền vào repo Backend private.

## Mục lục

- [1. Mục đích và phạm vi](#1-mục-đích-và-phạm-vi)
- [2. Chuẩn bị trước khi chạy](#2-chuẩn-bị-trước-khi-chạy)
- [3. Chạy nhanh trên Windows](#3-chạy-nhanh-trên-windows)
- [4. Cài và chạy thủ công](#4-cài-và-chạy-thủ-công)
- [5. Hướng dẫn các màn hình](#5-hướng-dẫn-các-màn-hình)
- [6. Cấu trúc repo và vị trí sửa UI](#6-cấu-trúc-repo-và-vị-trí-sửa-ui)
- [7. Quy trình sửa và gửi thay đổi](#7-quy-trình-sửa-và-gửi-thay-đổi)
- [8. Triển khai Streamlit Community Cloud](#8-triển-khai-streamlit-community-cloud)
- [9. Xử lý lỗi thường gặp](#9-xử-lý-lỗi-thường-gặp)
- [10. Chuyển UI sang sản phẩm chạy thật](#10-chuyển-ui-sang-sản-phẩm-chạy-thật)

## 1. Mục đích và phạm vi

Repo giúp xem và sửa giao diện từ màn hình chưa có dữ liệu đến biểu đồ kết quả. Các nút chuyển trạng thái ngay, không chờ phát hiện R hoặc huấn luyện.

| Thao tác | Hành vi trong bản preview |
| --- | --- |
| Chọn `.hea` / `.dat` | Lấy tên tệp để hiển thị, không giải mã ECG |
| Bấm **Nạp dữ liệu** | Tạo tín hiệu tổng hợp và vị trí đỉnh R minh họa |
| Không chọn tệp nhưng vẫn nạp | Vẫn đi tiếp với tên `patient-preview` |
| Chọn 30 giây / 1 phút | Đổi độ dài tín hiệu minh họa sau lần nạp tiếp theo |
| Bấm **Train và dự đoán** | Mở hộp cấu hình |
| Bấm **Bắt đầu train** | Chuyển ngay sang nhịp tô màu và kết quả mẫu |
| Chọn màn hình **Đang train** | Hiện thanh tiến độ đứng yên để sửa trạng thái này |
| Bấm **Xem chi tiết** | Mở tổng quan, bảng nhịp, lịch sử và cấu hình mẫu |
| Tải CSV / JSON | Tải dữ liệu minh họa, không phải kết quả của mô hình |

**Không có model, checkpoint, dữ liệu nguồn huấn luyện, bộ phát hiện R thật, tác vụ train nền hoặc API gọi sang Backend trong repo này.**

Nhãn `N/S/V/F/Q`, xác suất và loss được tạo sẵn để kiểm tra cách trình bày. Chúng không dùng để đánh giá độ chính xác hoặc hiệu năng huấn luyện.

Tệp được chọn qua trình duyệt vẫn được upload đến tiến trình Streamlit và giữ trong bộ nhớ phiên. Mã ứng dụng chỉ dùng tên, không đọc nội dung để xử lý ECG và không ghi tệp bệnh nhân xuống đĩa. Không cần dùng dữ liệu bệnh nhân thật để thử giao diện.

## 2. Chuẩn bị trước khi chạy

| Thành phần | Yêu cầu |
| --- | --- |
| Python | Khuyến nghị **Python 3.12**, phiên bản dùng để kiểm tra repo |
| Git | Cần để clone/pull/push bằng dòng lệnh; có thể tải ZIP để chỉ xem local |
| Trình duyệt | Dùng để mở trang Streamlit trên máy |
| Internet | Cần khi tải repo và cài thư viện lần đầu |
| GPU / CUDA | Không cần, không được sử dụng |
| Backend private | Không cần |

Các thư viện trực tiếp trong `requirements.txt`:

- `streamlit`: trang web, biểu mẫu, hộp thoại và trạng thái phiên.
- `numpy`: tạo tín hiệu tổng hợp.
- `pandas`: bảng dữ liệu và xuất CSV.
- `plotly`: biểu đồ ECG, đỉnh R và vùng màu quanh nhịp.

Không cần cài Torch, WFDB, SciPy hoặc tải checkpoint. Khi đã cài đủ thư viện, luồng demo local không cần kết nối Backend hay dịch vụ bên ngoài.

## 3. Chạy nhanh trên Windows

### Bước 1 — Tải repo

Mở PowerShell tại thư mục muốn lưu dự án:

```powershell
git clone https://github.com/mduy2k5/ECG-Coral-Demo-Web-UI.git
cd ECG-Coral-Demo-Web-UI
```

Nếu chưa có Git, mở trang repo trên GitHub, chọn **Code → Download ZIP**, rồi giải nén. Không chạy script trực tiếp bên trong file ZIP.

### Bước 2 — Khởi chạy

Mở thư mục dự án và bấm đúp **`Run-Demo.cmd`**.

Script sẽ:

1. Kiểm tra môi trường `.venv` của repo.
2. Nếu chưa có, tạo môi trường và cài thư viện. Script ưu tiên `uv`; nếu không có thì dùng Python trên máy.
3. Chạy `app.py` bằng Streamlit tại port **8503**.

Lần đầu cần chờ cài thư viện. Những lần sau dùng lại môi trường đã tạo.

Nếu máy có Python Launcher, script yêu cầu Python 3.12 qua lệnh `py`. Nếu chỉ có lệnh `python`, kiểm tra `python --version` để biết phiên bản đang dùng.

### Bước 3 — Mở trang local

Truy cập [http://localhost:8503](http://localhost:8503).

Nếu trình duyệt không tự mở, nhập địa chỉ trên thủ công. Giữ terminal đang chạy; đóng terminal sẽ dừng server. Nhấn **Ctrl+C** trong terminal để dừng, rồi chạy lại `Run-Demo.cmd` khi cần.

### Dùng port khác

Tại thư mục repo, chạy:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\start.ps1 -Port 8504
```

Sau đó mở `http://localhost:8504`.

> Script chỉ cài dependencies khi tạo `.venv` lần đầu. Nếu pull bản mới có thay đổi `requirements.txt`, hãy cài cập nhật bằng lệnh trong mục 4.

## 4. Cài và chạy thủ công

Chạy các lệnh từ thư mục chứa `app.py` và `requirements.txt`.

### Windows / PowerShell

Tạo môi trường bằng Python 3.12:

```powershell
py -3.12 -m venv .venv
```

Nếu không có lệnh `py` nhưng đã có Python 3.12, dùng `python -m venv .venv` thay cho lệnh trên.

Cài thư viện và khởi chạy:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8503
```

Không cần activate môi trường vì các lệnh gọi trực tiếp Python bên trong `.venv`.

### macOS / Linux

Với Python 3.12 đã được cài:

```bash
python3.12 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8503
```

Nếu máy chỉ có `python3`, kiểm tra `python3 --version` và dùng lệnh đó thay `python3.12` khi phù hợp.

### Cập nhật code và thư viện

Kiểm tra thay đổi local trước khi pull:

```powershell
git status
git pull --ff-only
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Nếu Git báo thay đổi local hoặc nhánh đã phân kỳ, giải quyết phần đó trước khi tiếp tục. Không cần xóa các sửa đổi UI để cập nhật. Trên macOS/Linux, thay đường dẫn Python bằng `./.venv/bin/python`.

## 5. Hướng dẫn các màn hình

### 5.1. Nạp dữ liệu

1. Chọn **30 giây** hoặc **1 phút**; mặc định 1 phút.
2. Có thể chọn `.hea` / `.dat` để thử phần hiển thị tên tệp, hoặc để trống.
3. Bấm **Nạp dữ liệu**.

Không kiểm tra nội dung WFDB: tệp rỗng cũng dùng được. Ô chọn tệp giới hạn **25 MB mỗi tệp**. Đổi thời lượng rồi bấm nạp lại để tạo đoạn minh họa theo độ dài mới.

### 5.2. ECG và đỉnh R

Sau khi nạp, trang hiện tên bản ghi, thời lượng, tín hiệu đạo trình II và đỉnh R minh họa. Hai nút **Xem chi tiết** và **Train và dự đoán** nằm dưới bên phải.

- Chọn cửa sổ **5 / 10 / 20 / 30 giây**.
- Kéo thanh **Di chuyển trên ECG** hoặc kéo ngang trực tiếp trên biểu đồ.
- Nhấp đúp biểu đồ để về cửa sổ đang chọn.

### 5.3. Cấu hình huấn luyện

Bấm **Train và dự đoán** để mở hộp thoại giữa màn hình. Có thể sửa epoch, batch size, số lô/epoch và các thiết lập nâng cao: thiết bị, learning rate, trọng số CORAL, giới hạn nhịp nguồn, warm-up và ramp.

Các giá trị chỉ dùng để kiểm tra biểu mẫu và hiển thị cấu hình trong báo cáo mẫu. Chọn `GPU NVIDIA` không yêu cầu GPU và không khởi tạo CUDA.

**Bắt đầu train** chuyển thẳng sang kết quả. Không có mô hình nào được huấn luyện.

### 5.4. Kết quả

Các nhịp được tô màu và ghi nhãn `N/S/V/F/Q`. Trong **Tùy chọn xem**, có thể bật/tắt nhãn và dùng **Đi đến nhịp**. Bộ chọn cửa sổ và thao tác kéo ECG vẫn hoạt động.

Tín hiệu và nhãn được tạo cố định để dễ so sánh UI trước/sau khi sửa. Thay đổi epoch hoặc learning rate không biến chúng thành kết quả train thật.

### 5.5. Chi tiết và tải dữ liệu mẫu

**Xem chi tiết** mở ba tab:

| Tab | Nội dung |
| --- | --- |
| **Tổng quan** | Số nhịp, thời lượng, đạo trình và phân bố nhãn mẫu khi có kết quả |
| **Bảng nhịp** | Bảng đỉnh R hoặc nhịp đã gán nhãn, nút tải CSV |
| **Huấn luyện** | Lịch sử loss, cấu hình đã chọn và nút tải JSON khi có kết quả |

File tải xuống là `preview_beats.csv` và `preview_report.json`. JSON ghi `preview: true`, `training_executed: false` và `weights_persisted: false`.

Lịch sử chỉ tạo tối đa 6 hàng minh họa, kể cả khi biểu mẫu chọn nhiều epoch hơn. Loss và xác suất không phải số liệu đo từ mô hình.

### 5.6. Chuyển nhanh sang màn hình cần sửa

Mở **Chuyển nhanh màn hình để sửa UI** ở phía trên trang:

| Màn hình | Mục đích kiểm tra |
| --- | --- |
| **Nạp tệp** | Biểu mẫu và vùng trống ban đầu |
| **Đã nạp / có đỉnh R** | Biểu đồ trước khi có nhãn phân loại |
| **Đang train** | Thanh tiến độ và các nút bị khóa |
| **Có kết quả** | Nhịp tô màu, tùy chọn xem và hộp chi tiết |
| **Lỗi minh họa** | Thông báo lỗi và nút thử lại |

Trong **Đang train**, tiến độ đứng yên tại **55%** để người sửa có thời gian xem UI. **Xem kết quả ngay** chuyển sang kết quả; **Dừng train** trở lại màn hình đã nạp.

Trong **Lỗi minh họa**, **Thử lại** chuyển sang kết quả mẫu.

Các màn hình này được chọn chủ động để phát triển UI. Luồng bấm **Bắt đầu train** thông thường đi thẳng đến kết quả, không cần chờ.

### 5.7. Trạng thái phiên

Màn hình, bản ghi và cấu hình nằm trong `st.session_state`. Chọn **Nạp tệp** ở bộ chuyển nhanh chỉ đổi màn hình, không xóa dữ liệu phiên.

Tải lại trang đầy đủ để bắt đầu phiên mới. Sau khi sửa code, Streamlit có thể giữ giá trị widget; muốn xem giá trị mặc định mới thì tải lại trang.

## 6. Cấu trúc repo và vị trí sửa UI

```text
ECG-Coral-Demo-Web-UI/
├── app.py                   # Trang chính, biểu mẫu và chuyển trạng thái
├── training_ui.py           # Timeline, hộp cấu hình và hộp chi tiết
├── prediction_chart.py      # Plotly: ECG, vùng màu và nhãn nhịp
├── ui.css                   # Màu, khoảng cách, kích thước và hiệu ứng
├── demo_flow.py             # Thời lượng và cấu hình mặc định
├── preview_data.py          # ECG, đỉnh R và báo cáo tổng hợp
├── requirements.txt         # Dependencies của bản UI
├── start.ps1                # Khởi chạy trên Windows
├── Run-Demo.cmd             # Chạy bằng cách bấm đúp trên Windows
├── .streamlit/
│   └── config.toml          # Theme, server và trình duyệt
├── .gitignore
└── README.md
```

| Muốn thay đổi | Bắt đầu ở |
| --- | --- |
| Header, ô nạp tệp, bố cục và vị trí nút | `app.py` |
| Hộp cấu hình, nút bắt đầu và hộp chi tiết | `training_ui.py` |
| Thanh trượt, chọn nhịp, cửa sổ ECG | Hàm `timeline()` trong `training_ui.py` |
| Màu nhóm nhịp, nhãn, vùng tô và hover | `prediction_chart.py` |
| Bo góc, khoảng cách, chiều cao, hiệu ứng hộp thoại | `ui.css` |
| Theme Streamlit | `.streamlit/config.toml` và phần CSS ghi đè trong `ui.css` |
| Mặc định các ô cấu hình | `demo_flow.py`; kiểm tra thêm giá trị khai báo trực tiếp trong `training_ui.py` |
| Tên bản ghi mẫu, hình dạng tín hiệu, nhãn và bảng loss | `preview_data.py` |

Khi viết HTML tùy chỉnh, dùng `escape()` cho tên tệp/bản ghi do người dùng cung cấp, giống phần hiển thị tên hiện tại. Giữ widget key duy nhất khi thêm ô nhập hoặc nút.

Với nút đổi màn hình ở trang chính, ưu tiên callback trước khi Streamlit dựng widget; tham khảo `go()` và `load_patient()` trong `app.py`.

## 7. Quy trình sửa và gửi thay đổi

### Tạo nhánh làm việc

```powershell
git switch main
git pull --ff-only
git switch -c ui/ten-thay-doi
```

Chạy local, sửa file rồi lưu. Khi Streamlit hiện tùy chọn chạy lại, chọn **Rerun** hoặc **Always rerun**. Nếu thay đổi CSS/theme chưa xuất hiện, tải lại trang. Đổi cấu hình server có thể cần dừng rồi chạy lại Streamlit.

### Kiểm tra UI trước khi gửi

- Nạp được màn hình minh họa khi không chọn tệp.
- Tên tệp dài không phá bố cục.
- Cả 30 giây và 1 phút đều hiển thị được.
- Kéo ECG, thanh trượt và bộ chọn cửa sổ còn hoạt động.
- Hộp cấu hình mở/đóng được, không mất nội dung ở màn hình thấp.
- Bấm bắt đầu chuyển ngay sang kết quả.
- Cả 5 màn hình xem nhanh đều truy cập được.
- Các tab chi tiết và nút tải file mẫu còn dùng được.
- Không chồng nút hoặc tràn ngang ở cửa sổ hẹp.
- Nội dung vẫn thể hiện đây là bản minh họa, không phải kết quả train thật.

### Commit và push

Ví dụ khi sửa các file giao diện chính:

```powershell
git status
git diff
git add app.py training_ui.py prediction_chart.py ui.css
git commit -m "Improve ECG preview layout"
git push -u origin ui/ten-thay-doi
```

Chỉ stage các file muốn gửi. Sau đó tạo pull request vào `main` trên GitHub, mô tả thay đổi và đính kèm ảnh trước/sau nếu có.

Nếu chưa có quyền push, fork repo rồi gửi pull request từ fork. Không cần quyền đọc Backend private.

Không commit `.venv`, log, ECG thật, credential hoặc kết quả train. `.gitignore` đã loại các loại file/thư mục thông dụng đó.

## 8. Triển khai Streamlit Community Cloud

Bản đang chia sẻ: [ecg-coral-web-ui.streamlit.app](https://ecg-coral-web-ui.streamlit.app/).

Cấu hình để tạo bản deploy riêng:

| Trường | Giá trị |
| --- | --- |
| Repository | `mduy2k5/ECG-Coral-Demo-Web-UI` hoặc fork của bạn |
| Branch | `main` hoặc nhánh muốn thử |
| Main file path | `app.py` |
| Python | `3.12` |
| Secrets | Không cần |

Cloud cài thư viện từ `requirements.txt`. Không cần kết nối Backend private hoặc cung cấp token, dữ liệu nguồn hay checkpoint.

Push vào nhánh app đang theo dõi sẽ được Streamlit nhận để cập nhật. Push lên nhánh khác chưa thay đổi app đang theo dõi `main`. Sau khi merge pull request, mở web kiểm tra bản mới.

Nếu web chưa nhận code, xem **Manage app** và log cập nhật. Có thể dùng **Reboot app** để nạp lại toàn bộ module; thao tác này làm các phiên đang mở bị gián đoạn.

## 9. Xử lý lỗi thường gặp

### Không có lệnh `git`

Cài Git để clone/push bằng dòng lệnh, hoặc tải ZIP từ GitHub rồi giải nén để chạy local. Tải ZIP không tự tạo bản clone có cấu hình Git để push lại.

### Không có lệnh `python` hoặc `py`

Kiểm tra Python 3.12 đã cài và terminal nhận lệnh hay chưa:

```powershell
py -3.12 --version
python --version
```

Chỉ cần một cách gọi phù hợp. Nếu Windows mở Microsoft Store, kiểm tra bản Python đang cài và cách cấu hình lệnh trên máy. Mở terminal mới sau khi cài đặt.

### `ModuleNotFoundError: No module named 'streamlit'`

Cài dependencies bằng đúng Python sẽ chạy app:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py --server.port 8503
```

Không trộn `pip` của môi trường này với `python` của môi trường khác.

### `Port 8503 is already in use`

Nếu đã có terminal chạy demo, mở lại trang đó hoặc dừng server bằng **Ctrl+C**. Có thể chọn port khác:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py --server.port 8504
```

Mở địa chỉ đúng với port mới.

### PowerShell chặn `start.ps1`

Dùng `Run-Demo.cmd` hoặc lệnh khởi chạy trực tiếp bằng Python ở mục 4. Không cần thay chính sách thực thi PowerShell toàn máy. File CMD chỉ truyền tùy chọn thực thi cho tiến trình PowerShell chạy script này.

### Không tìm thấy `app.py` hoặc `requirements.txt`

Kiểm tra terminal đang ở thư mục repo:

```powershell
Get-Location
Get-ChildItem
```

Nếu tải ZIP, có thể cần vào thêm thư mục con sau khi giải nén.

### Đổi cấu hình nhưng đồ thị hoặc số nhịp không đổi

Đây là hành vi của preview: nhãn và tín hiệu tổng hợp cố định. Muốn đổi độ dài, chọn thời lượng rồi **Nạp dữ liệu** lại. Muốn đổi dữ liệu minh họa, sửa `preview_data.py`.

### Tiến độ đứng yên hoặc nút bị khóa

Nếu đang chọn **Đang train**, đây là trạng thái cố định để sửa UI. Bấm **Xem kết quả ngay**, **Dừng train**, hoặc chọn màn hình khác ở bộ chuyển nhanh. Không có tác vụ thật cần chờ.

### Báo thiếu `ecg_coral_core`, checkpoint hoặc nguồn dữ liệu

Kiểm tra có đang chạy đúng repo **ECG-Coral-Demo-Web-UI** và đúng `app.py` hay không. Repo này không import core private và không cần các tài nguyên đó; không cần xin quyền Backend để chạy preview.

### Sửa code rồi nhưng vẫn thấy giá trị cũ

Lưu file, cho Streamlit chạy lại và tải lại trang để tạo phiên mới. Giá trị trong `st.session_state` có thể được giữ giữa các lần chạy lại. Nếu vừa đổi `requirements.txt`, cài lại dependencies và khởi động lại server.

## 10. Chuyển UI sang sản phẩm chạy thật

| Repo | Vai trò |
| --- | --- |
| `ECG-Coral-Demo-Web-UI` | Repo này: dựng UI với dữ liệu minh họa |
| `ECG-Coral-Demo` | Giao diện public tích hợp core thật |
| `ECG-Coral-Demo-Backend` | Core private và cấu hình deploy của bản train thật |

Sửa repo này chỉ cập nhật bản preview theo nhánh được deploy. Nó **không tự thay đổi web train thật**.

Sau khi chốt UI:

1. Rà soát commit hoặc pull request của bản preview.
2. Chuyển thay đổi giao diện cần thiết sang `ECG-Coral-Demo`.
3. Giữ lại việc gọi core, kiểm tra đầu vào và luồng train thật của sản phẩm chính.
4. Kiểm tra tích hợp, push UI public chính, rồi cập nhật commit được ghim trong Backend private để deploy.

Không copy nguyên `app.py` hoặc `training_ui.py` của preview lên sản phẩm chính: chúng có logic mô phỏng. Không chuyển `preview_data.py`, bộ chuyển nhanh màn hình hoặc thao tác bỏ qua train sang bản chạy thật.

Thay đổi CSS và cách trình bày biểu đồ thường dễ chuyển hơn, nhưng vẫn cần rà soát trên giao diện thật sau khi tích hợp.
