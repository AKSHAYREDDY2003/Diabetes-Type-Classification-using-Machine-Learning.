import streamlit as st
import pickle
import pandas as pd

st.title('Type of Diabetes Prediction')

st.write('Enter the details below to predict the type of diabetes ')
Genetic_Markers=st.selectbox('Genetic Markers',['Positive','Negative'])

Insulin_Levels=st.number_input('Insulin Levels',step=1)

Age=st.number_input('Age',step=1,min_value=1)

BMI=st.number_input('BMI',step=1)

Physical_Activity=st.selectbox('Physical Activity',['High','Meduim','Low'])

Blood_Pressurest=st.number_input('Blood Pressure',step=1)

Cholesterol_Levels=st.number_input('Cholesterol Levels',step=1)

Waist_Circumference=st.number_input('Waist Circumference',step=1)

Blood_Glucose_Levels=st.number_input('Blood Glucose Levels',step=1)

Socioeconomic_Factors=st.selectbox('Socioeconomic Factors',['High','Meduim','Low'])

Glucose_Tolerance_Test=st.selectbox('Glucose Tolerance Test',['Normal','Abnormal'])

History_of_PCOS=st.selectbox('History of PCOS',['No','Yes'])

Previous_Gestational_Diabetes=st.selectbox('Previous Gestational Diabetes',['Yes','No'])

Weight_Gain_During_Pregnancy=st.number_input('Weight Gain During Pregnancy',step=1)

Pancreatic_Health=st.number_input('Pancreatic Health',step=1)

Pulmonary_Function=st.number_input('Pulmonary Function',step=1)

Steroid_Use_Historyst=st.selectbox('Steroid Use History',['No','Yes'])

Genetic_Testing=st.selectbox('Genetic Testing',['Positive','Negative'])

Neurological_Assessmentsst=st.selectbox('Neurological Assessments',[1,2,3])

Liver_Function_Tests=st.selectbox('Liver Function Tests',['Normal', 'Abnormal'])

Digestive_Enzyme_Levels=st.number_input('Digestive Enzyme Levels',step=1)

Birth_Weight=st.number_input('Birth Weight in grams',step=1,min_value=1000)



if st.button('predict'):
    with open('rf_model.pkl','rb') as f:
        model=pickle.load(f)
    columns=['Genetic Markers', 'Insulin Levels', 'Age', 'BMI', 'Physical Activity',
       'Blood Pressure', 'Cholesterol Levels', 'Waist Circumference',
       'Blood Glucose Levels', 'Socioeconomic Factors',
       'Glucose Tolerance Test', 'History of PCOS',
       'Previous Gestational Diabetes', 'Weight Gain During Pregnancy',
       'Pancreatic Health', 'Pulmonary Function', 'Steroid Use History',
       'Genetic Testing', 'Neurological Assessments', 'Liver Function Tests',
       'Digestive Enzyme Levels', 'Birth Weight']
    sample_input = pd.DataFrame([[
    Genetic_Markers,
    Insulin_Levels,
    Age,
    BMI,
    Physical_Activity,
    Blood_Pressurest,
    Cholesterol_Levels,
    Waist_Circumference,
    Blood_Glucose_Levels,
    Socioeconomic_Factors,
    Glucose_Tolerance_Test,
    History_of_PCOS,
    Previous_Gestational_Diabetes,
    Weight_Gain_During_Pregnancy,
    Pancreatic_Health,
    Pulmonary_Function,
    Steroid_Use_Historyst,
    Genetic_Testing,
    Neurological_Assessmentsst,
    Liver_Function_Tests,
    Digestive_Enzyme_Levels,
    Birth_Weight]],
    columns=columns)
    n=['Cystic Fibrosis-Related Diabetes (CFRD)', 'Gestational Diabetes',
       'LADA', 'MODY', 'Neonatal Diabetes Mellitus (NDM)', 'Prediabetic',
       'Secondary Diabetes', 'Steroid-Induced Diabetes',
       'Type 1 Diabetes', 'Type 2 Diabetes',
       'Type 3c Diabetes (Pancreatogenic Diabetes)',
       'Wolcott-Rallison Syndrome', 'Wolfram Syndrome']
    prediction=model.predict(sample_input)

#show result
    st.write(n[prediction[0]])



