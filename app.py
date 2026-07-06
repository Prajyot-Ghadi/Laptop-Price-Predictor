import streamlit as st
import pickle
import pandas as pd
import numpy as np

#import model
pipe = pickle.load(open('pipe.pkl', 'rb'))
df = pickle.load(open('df.pkl', 'rb'))


st.title('Laptop Predictor')


# brand
company = st.selectbox("Brand",df['Company'].unique())

# type of Laptop 
type = st.selectbox("Type", df['TypeName'].unique())

# Ram
ram = st.selectbox("RAM (in GB)", [2,4,6,8,12,16,24,32,64])


# weight
weight = st.number_input('Weight of the Laptop')


# TouchScreen
touchscreen = st.selectbox('TouchScreen', ['No', 'Yes'])


# IPS
ips = st.selectbox('IPS', ['No', 'Yes'])


# Screen size
screen_size = st.slider('Scrensize in inches', 10.0, 18.0, 13.0)

# resolution 
resolution = st.selectbox('Screen Resolution' , ['1920x1080','1366x768','1600x900','3840x2160','3200x1800','2880x1800','2560x1600','2560x1440','2304x1440'])


# cpu
cpu = st.selectbox('CPU', df['Cpu Brand'].unique())

hdd = st.selectbox('HDD (in GB)', [0,128,256,512,1024,2048])


ssd = st.selectbox('SSD (in GB)', [0,128,256,512,1024,])

gpu = st.selectbox('GPU', df['Gpu Brand'].unique())


os = st.selectbox('OS', df['OS'].unique())


if st.button('Predict Price'):
    #query
    ppi = None

    if touchscreen == 'Yes':
        touchscreen = 1
    else :
        touchscreen = 0

    
    if ips =='Yes':
        ips =1
    else:
        ips = 0

    X_res = int(resolution.split('x')[0])
    Y_res = int(resolution.split('x')[1])

    ppi = ((X_res**2) + (Y_res**2))**0.5/screen_size

    query = pd.DataFrame({
    'Company': [company],
    'TypeName': [type],
    'Ram': [ram],
    'Weight': [weight],
    'Touchscreen': [touchscreen],
    'Ips': [ips],
    'ppi': [ppi],
    'Cpu Brand': [cpu],
    'HDD': [hdd],
    'SSD': [ssd],
    'Gpu Brand': [gpu],
    'OS': [os]
    })

    prediction = np.exp(pipe.predict(query)[0])

    st.title(f"₹ {prediction:,.0f}")