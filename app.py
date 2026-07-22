import streamlit as st
import pandas as pd
import joblib

# 1. عنوان الموقع
st.set_page_config(page_title="توقع أسعار البيوت", layout="centered")
st.title("🏡 برنامج التنبؤ بأسعار العقارات")
st.write("أدخلي مواصفات الشقة لمعرفة السعر التقريبي:")

# 2. تحميل الموديل والبيانات
@st.cache_resource
def load_assets():
    model = joblib.load("house_price_model.pkl")
    columns = joblib.load('model_columns.pkl')
    df = pd.read_csv('cleaned_house_prices.csv')
    return model, columns, df

model, model_columns, df = load_assets()

# استخراج القرى والمدن المتاحة
locations = [col.replace('location_', '') for col in model_columns if col.startswith('location_')]

# 3. مدخلات المستخدم في الموقع
area = st.number_input("المساحة (Carpet Area):", min_value=100, max_value=10000, value=1000, step=50)
bathrooms = st.selectbox("عدد الحمامات:", [1, 2, 3, 4, 5])
balconies = st.selectbox("عدد البلكونات:", [0, 1, 2, 3])
selected_location = st.selectbox("الموقع (Location):", sorted(locations))

# 4. زر التنبؤ
if st.button("توقع السعر ✨"):
    input_data = pd.DataFrame([{
        'Carpet Area': area,
        'Bathroom': bathrooms,
        'Balcony': balconies,
        'location': selected_location
    }])
    
    input_encoded = pd.get_dummies(input_data).reindex(columns=model_columns, fill_value=0)
    prediction = model.predict(input_encoded)[0]
    
    st.success(f"💰 السعر المتوقع للشقة: **{prediction:,.0f} Rupee**")
