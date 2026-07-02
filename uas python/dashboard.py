import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Dashboard Performa Siswa - UAS Python", 
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("📊 Dashboard Analisis Performa Siswa")

@st.cache_data
def load_data():
    df = pd.read_csv("StudentsPerformance_Clean(1).csv")
    return df  

st_df_clean = load_data()

st.subheader("🎓 Insight 1: Pengaruh Pendidikan Orang Tua Terhadap Nilai Siswa")
st.markdown("Analisis ini membandingkan rata-rata nilai matematika, membaca, dan menulis berdasarkan latar belakang pendidikan orang tua.")

edu_order = ["master's degree", "bachelor's degree", "associate's degree", "some college", "high school", "some high school"]

col1, col2, col3 = st.columns(3)

with col1:
    df_mtk = st_df_clean.groupby('parental_education')['math_score'].mean().reindex(edu_order).reset_index()
    
    fig_mtk = px.bar(
        df_mtk, 
        x='math_score', 
        y='parental_education', 
        orientation='h',
        title='Rata-rata Nilai Matematika',
        labels={'math_score': 'Rata-rata Nilai', 'parental_education': 'Pendidikan Orang Tua'},
        color='math_score',
        color_continuous_scale='Reds'
    )
    fig_mtk.update_layout(xaxis_range=[0, 100], coloraxis_showscale=False)
    fig_mtk.update_traces(texttemplate='%{x:.2f}', textposition='inside')
    st.plotly_chart(fig_mtk, use_container_width=True)

with col2:
    df_read = st_df_clean.groupby('parental_education')['reading_score'].mean().reindex(edu_order).reset_index()
    
    fig_read = px.bar(
        df_read, 
        x='reading_score', 
        y='parental_education', 
        orientation='h',
        title='Rata-rata Nilai Membaca',
        labels={'reading_score': 'Rata-rata Nilai', 'parental_education': ''},
        color='reading_score',
        color_continuous_scale='Blues'
    )

    fig_read.update_layout(xaxis_range=[0, 100], coloraxis_showscale=False, yaxis_showticklabels=False)
    fig_read.update_traces(texttemplate='%{x:.2f}', textposition='inside')
    st.plotly_chart(fig_read, use_container_width=True)

with col3:
    df_write = st_df_clean.groupby('parental_education')['writing_score'].mean().reindex(edu_order).reset_index()
    
    fig_write = px.bar(
        df_write, 
        x='writing_score', 
        y='parental_education', 
        orientation='h',
        title='Rata-rata Nilai Menulis',
        labels={'writing_score': 'Rata-rata Nilai', 'parental_education': ''},
        color='writing_score',
        color_continuous_scale='Greens'
    )
    fig_write.update_layout(xaxis_range=[0, 100], coloraxis_showscale=False, yaxis_showticklabels=False)
    fig_write.update_traces(texttemplate='%{x:.2f}', textposition='inside')
    st.plotly_chart(fig_write, use_container_width=True)

    st.markdown("---")
st.subheader("👫 Insight 2: Penguasaan Pembelajaran Berdasarkan Jenis Kelamin")
st.markdown("Analisis ini melihat bagaimana performa nilai akademik siswa jika dikelompokkan berdasarkan gender.")

col_gen1, col_gen2 = st.columns([1, 2])

with col_gen1:
    st.markdown("#### Proporsi Jumlah Siswa")
    df_gender_counts = st_df_clean['gender'].value_counts().reset_index()
    df_gender_counts.columns = ['gender', 'count']
    
    fig_pie_gen = px.pie(
        df_gender_counts, 
        values='count', 
        names='gender', 
        title='Persentase Siswa Berdasarkan Gender',
        color='gender',
        color_discrete_map={'female': '#FF69B4', 'male': '#1E90FF'}
    )
    fig_pie_gen.update_traces(textinfo='percent+label')
    st.plotly_chart(fig_pie_gen, use_container_width=True)

with col_gen2:
    st.markdown("#### Rata-rata Nilai Berdasarkan Gender")
    df_gender_mean = st_df_clean.groupby('gender')[['math_score', 'reading_score', 'writing_score']].mean().reset_index()
    
    df_gender_melted = df_gender_mean.melt(
        id_vars='gender', 
        value_vars=['math_score', 'reading_score', 'writing_score'],
        var_name='Mata Pelajaran', 
        value_name='Rata-rata Nilai'
    )
    
    df_gender_melted['Mata Pelajaran'] = df_gender_melted['Mata Pelajaran'].replace({
        'math_score': 'Matematika',
        'reading_score': 'Membaca',
        'writing_score': 'Menulis'
    })
    
    fig_bar_gen = px.bar(
        df_gender_melted, 
        x='Mata Pelajaran', 
        y='Rata-rata Nilai', 
        color='gender', 
        barmode='group',
        title='Perbandingan Nilai Akademik',
        labels={'Rata-rata Nilai': 'Nilai Rata-rata', 'gender': 'Jenis Kelamin'},
        color_discrete_map={'female': '#FF69B4', 'male': '#1E90FF'}
    )
    
    fig_bar_gen.update_layout(yaxis_range=[0, 100])
    fig_bar_gen.update_traces(texttemplate='%{y:.2f}', textposition='outside')
    st.plotly_chart(fig_bar_gen, use_container_width=True)



st.markdown("---")
st.subheader("🚨 Insight 3: Tingkat Kegagalan Per Mata Pelajaran")
st.markdown("Analisis ini menghitung persentase siswa yang mendapatkan nilai di bawah **KKM (60)** pada masing-masing mata pelajaran.")

kkm_value = 60

fail_math = (st_df_clean['math_score'] < kkm_value).sum()
fail_reading = (st_df_clean['reading_score'] < kkm_value).sum()
fail_writing = (st_df_clean['writing_score'] < kkm_value).sum()

total_students = len(st_df_clean)

if total_students > 0:
    pct_fail_math = (fail_math / total_students) * 100
    pct_fail_reading = (fail_reading / total_students) * 100
    pct_fail_writing = (fail_writing / total_students) * 100
else:
    pct_fail_math = pct_fail_reading = pct_fail_writing = 0

df_fail = pd.DataFrame({
    'Mata Pelajaran': ['Matematika', 'Membaca', 'Menulis'],
    'Jumlah Gagal': [fail_math, fail_reading, fail_writing],
    'Persentase Gagal (%)': [pct_fail_math, pct_fail_reading, pct_fail_writing]
})

col_fail1, col_fail2 = st.columns([1, 2])

with col_fail1:
    st.markdown("#### Jumlah Siswa di Bawah KKM")
    st.error(f"🧮 Matematika: {fail_math} Siswa ({pct_fail_math:.1f}%)")
    st.error(f"📖 Membaca: {fail_reading} Siswa ({pct_fail_reading:.1f}%)")
    st.error(f"✍️ Menulis: {fail_writing} Siswa ({pct_fail_writing:.1f}%)")
    st.caption(f"*Total sampel terfilter: {total_students} siswa")

with col_fail2:
    fig_fail = px.bar(
        df_fail,
        x='Mata Pelajaran',
        y='Persentase Gagal (%)',
        title='Persentase Tingkat Kegagalan Siswa (< 60)',
        text='Persentase Gagal (%)',
        color='Mata Pelajaran',
        color_discrete_sequence=['#E63946', '#F1FAEE', '#A8DADC']
    )
    
    fig_fail.update_layout(yaxis_range=[0, 100], showlegend=False)
    fig_fail.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
    st.plotly_chart(fig_fail, use_container_width=True)

st.markdown("---")
st.subheader("🏆 Insight 4: Siswa Berprestasi (Nilai Sempurna 100)")
st.markdown("Analisis ini mengidentifikasi jumlah siswa yang berhasil meraih nilai **100/100** pada masing-masing mata pelajaran.")

perfect_math = (st_df_clean['math_score'] == 100).sum()
perfect_reading = (st_df_clean['reading_score'] == 100).sum()
perfect_writing = (st_df_clean['writing_score'] == 100).sum()

df_perfect = pd.DataFrame({
    'Mata Pelajaran': ['Matematika', 'Membaca', 'Menulis'],
    'Jumlah Siswa': [perfect_math, perfect_reading, perfect_writing]
})

perf_col1, perf_col2, perf_col3 = st.columns(3)

with perf_col1:
    st.metric(label="💯 Sempurna di Matematika", value=f"{perfect_math} Siswa")
with perf_col2:
    st.metric(label="💯 Sempurna di Membaca", value=f"{perfect_reading} Siswa")
with perf_col3:
    st.metric(label="💯 Sempurna di Menulis", value=f"{perfect_writing} Siswa")

fig_perfect = px.bar(
    df_perfect,
    x='Mata Pelajaran',
    y='Jumlah Siswa',
    title='Distribusi Jumlah Siswa Peraih Nilai 100',
    text='Jumlah Siswa',
    color='Mata Pelajaran',
    color_discrete_sequence=['#4EA8DE', '#56CFE1', '#72EFDD']
)

fig_perfect.update_layout(yaxis_range=[0, max(df_perfect['Jumlah Siswa'].max() + 2, 5)], showlegend=False)
fig_perfect.update_traces(textposition='outside')
st.plotly_chart(fig_perfect, use_container_width=True)
