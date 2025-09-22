import streamlit as st
import pndas as pd
import joblib

model = joblib.load("model_klasifikasi_kopi.joblib")

st.title("Klasifikasi Kualitas Kopi")
st.markdown("Klasifikasi kualitas kopi berdasarkan fitur Kadar Kafein,Tingkat Keasaman dan Jenis Proses")
kadar_kafein = st.slider
