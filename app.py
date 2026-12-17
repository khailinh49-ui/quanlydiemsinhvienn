import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# Tiêu đề chính
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Dữ liệu & xử lý Pandas
data = {
"Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
"Chuyen_can": [9.0, 8.5, 7.0, 9.5, 8.0, 6.5, 9.0, 7.5, 8.0, 9.5],
"Giua_ky": [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 6.5, 7.5, 9.0],
"Cuoi_ky": [7.8, 8.3, 6.3, 9.2, 7.1, 6.0, 8.5, 7.0, 7.4, 9.4]
}

df = pd.DataFrame(data)
df["Tong_ket"] = (
0.20 * df["Chuyen_can"] +
0.30 * df["Giua_ky"] +
0.50 * df["Cuoi_ky"]
).round(2)

def xep_loai(diem):
 if diem >= 8.5:
  return "Giỏi"
 elif diem >= 7.0:
  return "Khá"
 elif diem >= 5.0:
  return "Trung bình"
 else:
  return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Hiển thị bảng điểm
st.subheader("Bảng điểm sinh viên")
df_display = df.rename(columns={
"Ho_ten": "Họ tên",
"Chuyen_can": "Chuyên cần",
"Giua_ky": "Giữa kỳ",
"Cuoi_ky": "Cuối kỳ",
"Tong_ket": "Tổng kết",
"Xep_loai": "Xếp loại"
})
st.dataframe(df_display, use_container_width=True, hide_index=True)

# Thống kê tổng quan
st.subheader("Thống kê lớp")
diem_tb = df["Tong_ket"].mean().round(2)
max_score = df["Tong_ket"].max()
min_score = df["Tong_ket"].min()

sv_max = df[df["Tong_ket"] == max_score]
sv_min = df[df["Tong_ket"] == min_score]
str_max = ", ".join([f"{r['Ho_ten']} ({r['Tong_ket']})" for _, r in sv_max.iterrows()])
str_min = ", ".join([f"{r['Ho_ten']} ({r['Tong_ket']})" for _, r in sv_min.iterrows()])
so_dat = int((df["Tong_ket"] >= 5.0).sum())

col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm trung bình lớp", diem_tb)
col2.metric("Điểm cao nhất", str_max)
col3.metric("Điểm thấp nhất", str_min)
col4.metric("Số sinh viên đạt", f"{so_dat}/{len(df)}")

# Selectbox chọn sinh viên
st.subheader("Tra cứu chi tiết từng sinh viên")
ten_chon = st.selectbox("Chọn sinh viên:", df["Ho_ten"].tolist())
sv_chon = df[df["Ho_ten"] == ten_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", sv_chon["Chuyen_can"])
c2.metric("Giữa kỳ", sv_chon["Giua_ky"])
c3.metric("Cuối kỳ", sv_chon["Cuoi_ky"])
c4.metric("Điểm tổng kết", sv_chon["Tong_ket"])
c5.metric("Xếp loại", sv_chon["Xep_loai"])

# Biểu đồ cột điểm tổng kết
st.subheader("Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(df["Ho_ten"], df["Tong_ket"], color="#4A90E2")
ax.invert_yaxis()
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10)
plt.tight_layout()
st.pyplot(fig)

# Thông tin người tạo ứng dụng ở cuối trang với cỡ chữ nhỏ
st.markdown("---")
st.markdown(
"<p style='font-size: 12px; color: gray;'>Người thực hiện: [Nguyễn Khải Linh] - MSSV: [051308001039]</p>",
unsafe_allow_html=True
)
