import streamlit as st
import pandas as pd
import numpy as np
st.title('Fenômenos Fisícos ')
aba1, aba2, aba3 = st.tabs(['Teorema de Pitagoras','Lei de Ohm','Bebidas'])
with aba1:
    st.subheader('Seno, Cosseno e Tangente no triangulo de Pitagoras')
    col1, col2  = st.columns(2)
    with col1:
        C1 = st.number_input('Cateto 1', key = '1')
        C2 = st.number_input('Cateto 2', key = '2')
    with col2:
        st.subheader('Hipotenusa: ')
        H = np.sqrt(C1**2 + C2**2)
        st.subheader(f'{H}')
    st.markdown('---')

    st.subheader('Seno, Cosseno e Tangente ')
    col1, col2, col3 = st.columns(3)
    with col1:
        st.subheader('Seno')
        ang = st.slider('''Angulo $ \\ alpha $ ''', 0,90, key = 'sen')
        CO = st.number_input('Cateto Oposto (b)')
        H1 = np.round(CO/np.sin(ang*np.pi/180),2)
        st.subheader(f'Hipotenusa')
        st.subheader(f'{H1}')
    with col2:
        st.subheader('Cosseno')
        ang2 = st.slider('''Angulo $ \\ alpha $''',0,90, key = 'cos')
        CA = st.number_input('Cateto Adjacnete (c)')
        H1 = np.round(CA/np.cos(ang*np.pi/180),2)
        st.subheader('Hipotenusa')
        st.subheader(f'{H1}')
    with col3:
        st.subheader('Tangente')
        ang3 = st.slider('''Angulo $ \\ alpha $''',0,90, key = 'tg')
        CO = st.number_input('Cateto Oposto (c)')
        CA = np.round(CO/np.tan(ang*np.pi/180),2)
        st.subheader('Cateto Adjacente')
        st.subheader(f'{CA}')
        #Lei de Ohm
with aba2:
    #Tensão
    st.subheader('Calculando Tensão')
    col1, col2 = st.columns(2)
    with col1:
        C1 = st.number_input('Valor da Corrente')
        C2 = st.number_input('Valor da Resistência')
    with col2:
        st.subheader('Tensão')
        T = C1*C2
        st.subheader(f'''{T:.2f} $\\ Volt(s)$''')
    st.markdown('---')
    #Corrente
    st.subheader('Calculando Corrente')
    col1, col2 = st.columns(2)
    with col1:
        C1 = st.number_input('Valor da Tensão')
        C2 = st.number_input('Valor da Resistência', key = 'Rs')
    with col2:
        st.subheader('Corrente')
        T = C1 / C2
        st.subheader(f'''{T:.2f} $\\ Ampère(s)$''')
    st.markdown('---')
    #Resistência
    st.subheader('Calculando Resistência')
    col1, col2 = st.columns(2)
    with col1:
        C1 = st.number_input('Valor da Tensão', key = 'Ts')
        C2 = st.number_input('Valor da Corrente', key = 'Cr')
    with col2:
        st.subheader('Resistência')
        T = C1 / C2
        st.subheader(f'''{T:.2f} $\\ Ohm(s)$''')
    st.markdown('---')













