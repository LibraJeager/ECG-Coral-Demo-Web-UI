"""Shared UI components for a completely simulated ECG workflow."""
from html import escape
import json
import numpy as np
import pandas as pd
import streamlit as st
from demo_flow import TRAIN_CONFIG
from preview_data import make_report
from prediction_chart import CLASS_COLORS, beat_regions, prediction_figure

def timeline(waveform, key, regions):
    with st.container(key="ecg_canvas", border=True):
        with st.container(key="chart_toolbar"):
            a, b = st.columns([3, 2], vertical_alignment="center")
        if regions:
            a.markdown('<div class="beat-legend">' + ''.join(
                f'<span><i style="background:{color}"></i>{label}</span>' for label, color in CLASS_COLORS.items()) + '</div>', unsafe_allow_html=True)
        else:
            a.caption("Đỉnh R đã sẵn sàng · Bấm Train và dự đoán để tô màu nhịp")
        with b.popover("Tùy chọn xem", width="stretch"):
            labels = st.checkbox("Hiện nhãn trên từng nhịp", value=True, key=f"labels_{key}")
            if regions:
                def jump():
                    index = st.session_state[f"beat_{key}"]
                    span = st.session_state.get(f"span_{key}", 10)
                    duration = len(waveform["signal"]) / waveform["fs"]
                    st.session_state[f"start_{key}"] = min(max(0., duration - span), max(0., regions[index]["sample"] / waveform["fs"] - span / 2))
                st.selectbox("Đi đến nhịp", list(range(len(regions))),
                             format_func=lambda i: f"Nhịp {regions[i]['beat']} · {regions[i]['prediction']} · {regions[i]['sample'] / waveform['fs']:.2f} s",
                             key=f"beat_{key}", on_change=jump)
        duration = len(waveform["signal"]) / waveform["fs"]
        with st.container(key="timeline_controls"):
            a, b = st.columns([1, 4], vertical_alignment="bottom")
            span = a.selectbox("Cửa sổ", [5, 10, 20, 30], index=1, format_func=lambda n: f"{n} giây", key=f"span_{key}")
            max_start = max(0., duration - span)
            start_key = f"start_{key}"
            if start_key not in st.session_state:
                st.session_state[start_key] = min(max_start, max(0., regions[0]["sample"] / waveform["fs"] - 1)) if regions else 0.
            st.session_state[start_key] = min(max_start, max(0., st.session_state[start_key]))
            start = b.slider("Di chuyển trên ECG", 0., float(max_start), step=.1, key=start_key, format="%.1f s") if max_start else 0.
        fig = prediction_figure(waveform["signal"], waveform["fs"], regions, float(start), span,
                                waveform["unit"], labels, full_context=True)
        if not regions:
            import plotly.graph_objects as go
            peaks = waveform["peaks"]
            fig.add_trace(go.Scatter(x=peaks / waveform["fs"], y=waveform["signal"][peaks], mode="markers",
                                    marker=dict(color="#087F8C", size=6), name="Đỉnh R",
                                    hovertemplate="Đỉnh R · %{x:.3f} s<extra></extra>"))
        st.plotly_chart(fig, width="stretch", key=f"ecg_{key}",
                        config={"displaylogo": False, "displayModeBar": False, "scrollZoom": False, "doubleClick": "reset"})
        st.caption("Giữ chuột và kéo ngang để xem ECG · Nhấp đúp để về cửa sổ đã chọn")


def render_chart(record, detection, report=None):
    waveform={'signal':record.signal[:,0],'fs':record.fs,'unit':'mV','peaks':detection['peaks']}
    regions=beat_regions(report['predictions'],record.fs,len(record.signal),detection['peaks']) if report else []
    timeline(waveform,f"preview_{record.name}_{record.duration}_{bool(report)}",regions)


def render_training_button(record,detection,disabled=False):
    if st.button('Train và dự đoán',type='primary',width='content',disabled=disabled):
        show_training_config(record,detection)


@st.dialog('Cấu hình huấn luyện',width='large',position='center')
def show_training_config(record,detection):
    st.caption(f'{record.name} · {record.duration:g} giây ECG · {len(detection["peaks"])} đỉnh R minh họa')
    st.markdown('**Huấn luyện mới theo bệnh nhân đích**')
    st.caption('Bản UI Preview: bấm Bắt đầu train sẽ chuyển ngay sang kết quả minh họa, không huấn luyện hoặc gọi Backend.')
    a,b,c=st.columns(3)
    epochs=a.number_input('Số epoch',1,1000,TRAIN_CONFIG['epochs'],key='config_epochs')
    batch=b.selectbox('Batch size',[8,16,32,64],index=2,key='config_batch')
    steps=c.number_input('Lô tối đa mỗi epoch',1,4096,TRAIN_CONFIG['steps_per_epoch'],key='config_steps')
    with st.expander('Thiết lập nâng cao'):
        a,b,c=st.columns(3)
        device=a.selectbox('Thiết bị',['auto','cuda','cpu'],format_func=lambda s:{'auto':'Tự chọn GPU / CPU','cuda':'GPU NVIDIA','cpu':'CPU'}[s],key='config_device')
        lr=b.number_input('Learning rate',.000001,.01,TRAIN_CONFIG['lr'],step=.000001,format='%.6f',key='config_lr')
        coral=c.number_input('Trọng số CORAL tối đa',.001,1.,TRAIN_CONFIG['coral_weight'],step=.005,format='%.3f',key='config_coral')
        a,b=st.columns(2)
        source=a.number_input('Nhịp train / bệnh nhân nguồn',16,512,64,step=16,key='config_source_cap')
        val=b.number_input('Nhịp kiểm định / bệnh nhân nguồn',16,512,32,step=16,key='config_val_cap')
        a,b=st.columns(2)
        warmup=a.number_input('Epoch học nguồn trước CORAL',0,999,5,key='config_warmup')
        ramp=b.number_input('Epoch tăng dần CORAL',0,1000,10,key='config_ramp')
    st.caption(f'Tối đa {epochs*steps} lô cập nhật · Batch {batch} · Chỉ minh họa giao diện')
    if st.button('Bắt đầu train',type='primary',width='stretch'):
        config={**TRAIN_CONFIG,'epochs':int(epochs),'batch_size':int(batch),'steps_per_epoch':int(steps),
                'device':device,'lr':float(lr),'coral_weight':float(coral),'source_per_patient':int(source),
                'validation_per_patient':int(val),'coral_warmup_epochs':int(warmup),'coral_ramp_epochs':int(ramp)}
        st.session_state.preview_config=config
        st.session_state.report=make_report(record,detection,config)
        st.session_state.screen='Có kết quả'
        st.rerun(scope='app')


@st.dialog('Chi tiết bản ghi',width='large',position='center')
def show_details(record,detection,report=None):
    st.caption('Dữ liệu tổng hợp minh họa. Các con số dưới đây không phải kết quả đánh giá mô hình.')
    summary,beats,training=st.tabs(['Tổng quan','Bảng nhịp','Huấn luyện'])
    with summary:
        a,b,c=st.columns(3)
        a.metric('Nhịp minh họa',len(detection['peaks']))
        b.metric('Thời lượng ECG',f'{record.duration} s')
        c.metric('Đạo trình','II')
        if report:
            counts=pd.Series([r['prediction'] for r in report['predictions']]).value_counts().reindex(CLASS_COLORS,fill_value=0)
            st.dataframe(pd.DataFrame({'Nhóm nhịp':counts.index,'Số nhịp minh họa':counts.values}),hide_index=True,width='stretch')
    with beats:
        frame=pd.DataFrame(report['predictions']) if report else detection['table']
        st.dataframe(frame,hide_index=True,width='stretch')
        st.download_button('Tải dự đoán CSV',frame.to_csv(index=False).encode('utf-8-sig'),file_name='preview_beats.csv',mime='text/csv')
    with training:
        if report:
            st.info('Không chạy train. Bảng dưới chỉ giúp sửa giao diện kết quả và lịch sử.')
            st.dataframe(pd.DataFrame(report['history']),hide_index=True,width='stretch')
            st.json(report['config'])
            st.download_button('Tải báo cáo JSON',json.dumps(report,ensure_ascii=False,indent=2),file_name='preview_report.json',mime='application/json')
        else:
            st.caption('Bấm Train và dự đoán để mở cấu hình, rồi Bắt đầu train để xem ngay kết quả.')
