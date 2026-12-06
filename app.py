"""UI-only ECG Studio. No private package, file parsing, detector or trainer."""
from html import escape
from pathlib import Path
import streamlit as st
from demo_flow import DEMO_SECONDS
from preview_data import make_patient, make_report
from training_ui import render_chart, render_training_button, show_details

ROOT=Path(__file__).resolve().parent
st.set_page_config(page_title='ECG Studio · UI Preview',page_icon=':material/monitor_heart:',layout='wide')
st.markdown(f"<style>{(ROOT/'ui.css').read_text(encoding='utf-8')}</style>",unsafe_allow_html=True)
st.markdown('<div class="demo-header"><span class="demo-logo">∿</span><span>ECG Studio</span><small>UI Preview</small></div>',unsafe_allow_html=True)
st.caption('Bản xem trước giao diện · ECG, nhãn nhịp và trạng thái đều minh họa. Không đọc dữ liệu tệp, phát hiện R hoặc train thật.')
STAGES={'Nạp tệp':'empty','Đã nạp / có đỉnh R':'loaded','Đang train':'training','Có kết quả':'result','Lỗi minh họa':'error'}
REVERSE={value:key for key,value in STAGES.items()}


def ensure_patient():
    if st.session_state.screen != 'Nạp tệp' and 'record' not in st.session_state:
        record, detection, files = make_patient(seconds=st.session_state.get('demo_seconds_dropdown',60))
        st.session_state.update(record=record,detection=detection,patient_files=files)
    if st.session_state.screen == 'Có kết quả':
        st.session_state.report=make_report(st.session_state.record,st.session_state.detection,st.session_state.get('preview_config'))


def go(stage):
    st.session_state.screen=REVERSE[stage]
    ensure_patient()


def load_patient():
    # Only names are used; even invalid/empty HEA/DAT contents are accepted.
    names=[file.name for file in st.session_state.get('patient_uploads',[])]
    record,detection,files=make_patient(names,st.session_state.demo_seconds_dropdown)
    st.session_state.update(record=record,detection=detection,patient_files=files)
    st.session_state.pop('report',None)
    go('loaded')


if 'screen' not in st.session_state:
    st.session_state.screen='Nạp tệp'
with st.expander('Chuyển nhanh màn hình để sửa UI',expanded=False):
    st.selectbox('Màn hình cần xem',list(STAGES),key='screen',on_change=ensure_patient)
    st.caption('Có thể mở mọi trạng thái mà không cần chọn tệp. Thay đổi màn hình không tạo tác vụ chạy nền.')
ensure_patient()
stage=STAGES[st.session_state.screen]
busy=stage=='training'
files=st.session_state.get('patient_files',[]) if stage!='empty' else []
with st.container(key='upload_panel',border=True):
    if files:
        names=escape(' · '.join(files))
        st.markdown(f'<div class="active-file"><span>Tệp đang dùng</span><strong title="{names}">{names}</strong></div>',unsafe_allow_html=True)
    else:
        st.markdown('<div class="active-file"><span>Chọn tệp của một bệnh nhân</span></div>',unsafe_allow_html=True)
    with st.form('patient_upload',border=False):
        with st.container(key='upload_controls'):
            a,b,c=st.columns([3,1,1],vertical_alignment='bottom')
            a.file_uploader('Tệp bệnh nhân (.hea + .dat)',type=['hea','dat'],accept_multiple_files=True,
                            max_upload_size=25,key='patient_uploads',disabled=busy,
                            help='Chỉ dùng tên tệp để minh họa; không đọc nội dung. Có thể bỏ trống rồi bấm Nạp dữ liệu.')
            b.selectbox('Thời lượng ECG',DEMO_SECONDS,index=1,format_func=lambda s:'30 giây' if s==30 else '1 phút',
                         key='demo_seconds_dropdown',disabled=busy)
            c.form_submit_button('Nạp dữ liệu',type='primary',width='stretch',disabled=busy,on_click=load_patient)

if stage=='empty':
    st.markdown('<div class="demo-empty">Tín hiệu ECG sẽ xuất hiện ở đây sau khi nạp.<br><small>Bấm Nạp dữ liệu để xem bước tiếp theo, kể cả khi chưa chọn tệp.</small></div>',unsafe_allow_html=True)
    st.stop()
record,detection=st.session_state.record,st.session_state.detection
with st.container(key='patient_toolbar'):
    st.markdown(f'<div class="patient-title"><strong>{escape(record.name)}</strong><span>{record.duration:g} giây ECG · Đạo trình II · Minh họa</span></div>',unsafe_allow_html=True)
if stage=='training':
    st.progress(.55,text='Đang train · Trạng thái minh họa')
    a,b=st.columns([1,1])
    a.button('Xem kết quả ngay',type='primary',on_click=go,args=('result',))
    b.button('Dừng train',on_click=go,args=('loaded',))
elif stage=='error':
    st.error('Lỗi minh họa: không thể hoàn tất lượt train. Đây là màn hình để kiểm tra thông báo lỗi.')
    st.button('Thử lại',on_click=go,args=('result',))
elif stage=='result':
    st.caption(f"Đã dự đoán {st.session_state.report['target_beats']} nhịp · Kết quả minh họa")
render_chart(record,detection,st.session_state.get('report') if stage=='result' else None)
with st.container(horizontal=True,horizontal_alignment='right',key='details_actions'):
    if st.button('Xem chi tiết',type='primary',disabled=busy):
        show_details(record,detection,st.session_state.get('report') if stage=='result' else None)
    render_training_button(record,detection,disabled=busy)
