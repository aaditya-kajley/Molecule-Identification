import streamlit as st
import pandas as pd
import tensorflow as tf
from keras.preprocessing.sequence import pad_sequences
from sklearn.preprocessing import MinMaxScaler
import numpy as np
import matplotlib.pyplot as plt
import json
from scipy.signal import savgol_filter
from scipy import sparse
from scipy.sparse.linalg import spsolve
import saltsDesc532
import saltsDesc785

st.set_page_config(page_title='MIRS')

def baseline_als(y, lam=2, p=0.00001, niter=10):
  L = len(y)
  D = sparse.csc_matrix(np.diff(np.eye(L), 2))
  w = np.ones(L)
  for i in range(niter):
    W = sparse.spdiags(w, 0, L, L)
    Z = W + lam * D.dot(D.transpose())
    z = spsolve(Z, w*y)
    w = p * (y > z) + (1-p) * (y < z)
  return z

def smooth_data(intensity, window_length=11, polyorder=0):
    smoothed_intensity = savgol_filter(intensity, window_length=window_length, polyorder=polyorder)
    return smoothed_intensity

def noise_reduction(intensity, window_size=100):
    return np.convolve(intensity, np.ones(window_size)/window_size, mode='valid')

def mod_int(intensity):
    new_intensity = noise_reduction(intensity)
    new_intensity = smooth_data(new_intensity)
    return new_intensity

st.header("Molecular Identification From Raman Spectra")

col1, col2 = st.columns(2)

modelType = ["532nm", "785nm"]
modelType = col1.selectbox("Ray used in Spectra: ", modelType)
col1.write(f"You selected: {modelType}")

model = None
if modelType == "532nm":
    model = tf.keras.models.load_model('SpectraAnalyzer532.keras')
else:
    model = tf.keras.models.load_model('SpectraAnalyzer785.keras')

# dataType = ["Raw Data", "Processed Data"]
# dataType = col2.selectbox("Data type: ", dataType)
# col2.write(f"You selected: {dataType}")

st.markdown("## Upload CSV or Excel File of Spectra")
st.info("Make sure file contains intensity of spectra with column name 'intensity' ")
uploaded_file = st.file_uploader("",type=["csv", "xlsx"])
data = None

if uploaded_file is not None:
    if uploaded_file.name.endswith(".csv"):
        data = pd.read_csv(uploaded_file)
        st.write("### CSV File Preview")
    elif uploaded_file.name.endswith(".xlsx"):
        data = pd.read_excel(uploaded_file)
        st.write("### Excel File Preview")
    
    st.write(data)

    data1 = data
    data2 = data
    molecules = None
    if modelType == "532nm":
        molecules = ['Alunogen', 'Anhydrite', 'Borax', 'Calcite', 'Chalcanthite', 'Cryolite',
 'Epsomite', 'Halite', 'Kainite', 'Lye', 'Mendozite', 'Niter', 'Nitratine',
 'Nitrocalcite', 'Pollucite', 'Struvite', 'Sylvite', 'Tschermigite']
        from saltsDesc532 import chemical_formulas, salt_occurrence, salt_descriptions, salt_uses
    else:
        molecules = ['Alunogen', 'Anhydrite', 'Borax', 'Calcite', 'Chalcanthite', 'Cryolite',
 'Epsomite', 'Gypsum', 'Halite', 'Kainite', 'Lye', 'Mendozite', 'Nitratine',
 'Nitrocalcite', 'Pollucite', 'Struvite', 'Sylvite', 'Tschermigite']
        from saltsDesc785 import chemical_formulas, salt_occurrence, salt_descriptions, salt_uses
    print(len(molecules))
    
    data = mod_int(data['intensity'])
    data = data.reshape(1,len(data))
    data = pad_sequences(data, maxlen=model.input_shape[1], padding='post', dtype='float32')

    test_spectrum = data.reshape(1, len(data[0]), 1)
    prediction = model.predict(test_spectrum)
    predicted_class = np.argmax(prediction)
    st.write(f"### Predicted Salt: {molecules[predicted_class]} ({chemical_formulas[predicted_class]})")
    
    # data = data['intensity'].values.reshape(1,len(data['intensity']))
    # data = pad_sequences(data, maxlen= model.input_shape[1], padding='post', dtype='float32')
    # test_spectrum = data.reshape(1, len(data[0]), 1)

    # prediction = model.predict(test_spectrum)
    # predicted_class = np.argmax(prediction)
    # st.write(f"####  Predicted Molecule: {molecules[predicted_class]}")
    data1 = baseline_als(data1['intensity'])
    data1 = mod_int(data1)

    st.line_chart(data=data2,  x_label="Raman Shift",
                   y_label="Intensity", color=None, width=None, height=None, use_container_width=True)
    st.write(f" {salt_occurrence[predicted_class]} {salt_descriptions[predicted_class]} {salt_uses[predicted_class]}")
    st.write(" ")
    st.write(" ")
    st.write(" ")
    st.line_chart(data=data1,  x_label="Raman Shift",
                   y_label="Intensity", color=None, width=None, height=None, use_container_width=True)
    
