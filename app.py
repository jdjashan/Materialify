import streamlit as st
from simulation import run_main_sim
import pandas as pd

def main():

    material = st.selectbox(    
        "Choose Your Material (1 = gold, 2 = silver, 3 = iron)", (1,2,3) 
    )
    material = int(material)

    starting_mass = st.slider("Starting Mass", 10, 10000, 100, 1)
    sim_time = st.slider("Simulation Time(days)", 1, 500, 365, 1)

    if st.button("Run Simulation"): 
        results = run_main_sim(material, starting_mass, sim_time)
        df = pd.DataFrame(results)
        st.subheader("Mass Vs Days")
        st.line_chart(df[["mass"]])



if __name__ == "__main__":
    main()